"""Generate DeepResearch-Bench-II reports with a Harbor-compatible claude-code agent.

This is the original-benchmark side of the Harbor parity experiment for the
deepresearch-bench adapter. For each selected case it runs claude-code inside
a container that replicates the Harbor task environment (see ./Dockerfile),
with the same instruction text, launch flags, environment variables, resource
limits, and timeout that Harbor's claude-code agent uses
(src/harbor/agents/installed/claude_code.py in harbor-framework/harbor).

Reports land in report/<label>/idx-N.md, ready for the official scoring
pipeline:  python run_evaluation.py --pdf_dir report  →  python aggregate_scores.py
"""

import argparse
import json
import os
import shlex
import subprocess
import sys
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TASKS_FILE = REPO_ROOT / "tasks_and_rubrics.jsonl"

# Must match the Harbor adapter's instruction.md template byte-for-byte
# (task-template/instruction.md: "{QUESTION_MD}\n\n---\n\n## Expected Output...")
INSTRUCTION_SUFFIX = (
    "\n\n---\n\n## Expected Output\n"
    "Write your final research report in markdown format to `/workspace/output.md`.\n"
)

# Parity split definition shared with the Harbor adapter (--split parity):
# the deterministic subset of cases with idx % 4 == 1 (33 of 132 cases).
PARITY_IDX_MODULUS = 4
PARITY_IDX_REMAINDER = 1

# Matches [agent].timeout_sec / [environment] in the Harbor task.toml
AGENT_TIMEOUT_SEC = 3600
DOCKER_CPUS = "1"
DOCKER_MEMORY = "2g"

# Environment Harbor's claude-code agent sets at launch. IS_SANDBOX=1 allows
# --permission-mode=bypassPermissions when running as root in the container.
AGENT_ENV_STATIC = {
    "FORCE_AUTO_BACKGROUND_TASKS": "1",
    "ENABLE_BACKGROUND_TASKS": "1",
    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
    "IS_SANDBOX": "1",
    "CLAUDE_CONFIG_DIR": "/logs/agent/sessions",
}

# Harbor's pre-launch setup command (claude_code.py setup_command)
SETUP_COMMAND = (
    "mkdir -p $CLAUDE_CONFIG_DIR/debug $CLAUDE_CONFIG_DIR/projects/-app "
    "$CLAUDE_CONFIG_DIR/shell-snapshots $CLAUDE_CONFIG_DIR/statsig "
    "$CLAUDE_CONFIG_DIR/todos $CLAUDE_CONFIG_DIR/skills"
)


def load_cases(split: str, task_ids: list[str] | None) -> list[dict]:
    cases = []
    for line in TASKS_FILE.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        idx = int(obj["idx"])
        if split == "parity" and idx % PARITY_IDX_MODULUS != PARITY_IDX_REMAINDER:
            continue
        if task_ids and f"idx-{idx}" not in task_ids:
            continue
        cases.append({"idx": idx, "prompt": obj["prompt"]})
    cases.sort(key=lambda c: c["idx"])
    return cases


def run_case(case: dict, args, report_dir: Path, work_root: Path) -> tuple[int, bool, str]:
    idx = case["idx"]
    work_dir = work_root / f"idx-{idx}"
    workspace = work_dir / "workspace"
    logs = work_dir / "logs" / "agent"
    workspace.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)

    instruction = case["prompt"] + INSTRUCTION_SUFFIX
    (work_dir / "instruction.md").write_text(instruction, encoding="utf-8")

    # Same launch command as Harbor's claude-code agent, instruction inlined
    # via shell quoting just like Harbor does (shlex.quote).
    agent_command = (
        f"{SETUP_COMMAND} && "
        f"claude --verbose --output-format=stream-json "
        f"--permission-mode=bypassPermissions "
        f"--print -- {shlex.quote(instruction)} 2>&1 </dev/null | tee "
        f"/logs/agent/claude-code.txt"
    )

    container_name = f"drb2-parity-idx-{idx}-{uuid.uuid4().hex[:8]}"
    docker_cmd = [
        "docker", "run", "--rm",
        "--name", container_name,
        "--cpus", DOCKER_CPUS,
        "--memory", DOCKER_MEMORY,
        "-v", f"{workspace}:/workspace",
        "-v", f"{work_dir / 'logs'}:/logs",
        "-w", "/workspace",
        "-e", f"ANTHROPIC_API_KEY={os.environ['ANTHROPIC_API_KEY']}",
        "-e", f"ANTHROPIC_MODEL={args.model}",
    ]
    for key, value in AGENT_ENV_STATIC.items():
        docker_cmd += ["-e", f"{key}={value}"]
    docker_cmd += [args.image, "bash", "-c", agent_command]

    if args.dry_run:
        printable = [c if not c.startswith("ANTHROPIC_API_KEY=") else "ANTHROPIC_API_KEY=***" for c in docker_cmd]
        print(f"[dry-run] idx-{idx}: {' '.join(shlex.quote(c) for c in printable)}")
        return idx, True, "dry-run"

    print(f"[run] idx-{idx}: starting agent (timeout {AGENT_TIMEOUT_SEC}s)")
    try:
        subprocess.run(
            docker_cmd,
            timeout=AGENT_TIMEOUT_SEC,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "rm", "-f", container_name], capture_output=True)
        print(f"[err] idx-{idx}: agent timed out after {AGENT_TIMEOUT_SEC}s")
        return idx, False, "timeout"

    output_md = workspace / "output.md"
    if not output_md.exists():
        print(f"[err] idx-{idx}: agent did not produce /workspace/output.md")
        return idx, False, "no output.md"

    dest = report_dir / f"idx-{idx}.md"
    dest.write_text(output_md.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"[ok] idx-{idx}: report saved to {dest}")
    return idx, True, "ok"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model",
        default="claude-haiku-4-5-20251001",
        help="Exact dated model ID; must match the Harbor-side model_name",
    )
    parser.add_argument(
        "--image",
        default="drb2-claude-code",
        help="Docker image built from parity_harness/Dockerfile",
    )
    parser.add_argument(
        "--label",
        default="claude-code-run1",
        help="Report subdirectory name (run_evaluation.py treats it as the model name); "
        "use a distinct label per parity run, e.g. claude-code-run1/2/3",
    )
    parser.add_argument(
        "--split",
        choices=["full", "parity"],
        default="parity",
        help="Case selection: 'parity' (33 cases, idx %% 4 == 1) or 'full' (132 cases)",
    )
    parser.add_argument("--task-ids", nargs="+", default=None, help="Only run these cases, e.g. idx-1 idx-5")
    parser.add_argument("--jobs", type=int, default=4, help="Concurrent containers")
    parser.add_argument("--dry-run", action="store_true", help="Print docker commands without running")
    parser.add_argument(
        "--work-dir",
        type=Path,
        default=REPO_ROOT / "parity_work",
        help="Scratch directory for per-case workspaces and agent logs",
    )
    args = parser.parse_args()

    if not args.dry_run and not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY must be set")
    os.environ.setdefault("ANTHROPIC_API_KEY", "")

    cases = load_cases(args.split, args.task_ids)
    if not cases:
        sys.exit("No cases selected")
    print(f"Selected {len(cases)} cases (split={args.split})")

    report_dir = REPO_ROOT / "report" / args.label
    report_dir.mkdir(parents=True, exist_ok=True)
    work_root = args.work_dir / args.label
    work_root.mkdir(parents=True, exist_ok=True)

    results = []
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = [pool.submit(run_case, c, args, report_dir, work_root) for c in cases]
        for fut in as_completed(futures):
            results.append(fut.result())

    failed = sorted(idx for idx, ok, _ in results if not ok)
    print(f"\nDone: {len(results) - len(failed)}/{len(results)} reports generated")
    if failed:
        print(f"Failed cases (rerun with --task-ids): {' '.join(f'idx-{i}' for i in failed)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
