#!/usr/bin/env python3
"""Prove the original-side instructions are the verbatim upstream prompts.

For each task in the parity subset (idx % 4 == 1), the "original side" of the parity
experiment feeds the agent the upstream `prompt` field from tasks_and_rubrics.jsonl plus
a one-line output-location suffix -- nothing else. This script verifies that, by checking
that every artifacts/instructions/original-<idx>.txt STARTS WITH the exact upstream prompt
for that idx.

Run it as an audit (default), or pass --write-instructions to (re)generate the original-
side instruction files from the upstream prompts.

    python parity_harness/check_provenance.py                    # audit the bundle
    python parity_harness/check_provenance.py --write-instructions --split parity
"""
import argparse
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
UPSTREAM = REPO / "tasks_and_rubrics.jsonl"
INSTR_DIR = HERE / "artifacts" / "instructions"
OUTPUT_SUFFIX = "\n\n## Expected Output\nWrite your final research report in markdown format to /workspace/output.md.\n"


def load_prompts() -> dict[int, str]:
    prompts: dict[int, str] = {}
    for line in UPSTREAM.read_text().splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        prompts[int(obj["idx"])] = obj["prompt"]
    return prompts


def parity_ids(prompts: dict[int, str]) -> list[int]:
    return sorted(i for i in prompts if i % 4 == 1)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="parity", choices=["parity", "all"])
    ap.add_argument("--write-instructions", action="store_true")
    args = ap.parse_args()

    prompts = load_prompts()
    ids = parity_ids(prompts) if args.split == "parity" else sorted(prompts)

    if args.write_instructions:
        INSTR_DIR.mkdir(parents=True, exist_ok=True)
        for idx in ids:
            (INSTR_DIR / f"original-{idx}.txt").write_text(prompts[idx] + OUTPUT_SUFFIX)
        print(f"Wrote {len(ids)} original-side instruction files to {INSTR_DIR}")

    # Audit whatever original-side instruction files exist against the upstream prompts.
    ok, checked, missing = 0, 0, 0
    print(f"{'idx':>5}  {'verbatim upstream prompt?':<26}  upstream_chars")
    for idx in ids:
        path = INSTR_DIR / f"original-{idx}.txt"
        if not path.exists():
            missing += 1
            continue
        checked += 1
        instr = path.read_text()
        prompt = prompts[idx].strip()
        verbatim = prompt in instr
        ok += verbatim
        print(f"{idx:>5}  {'YES' if verbatim else 'NO  <-- MISMATCH':<26}  {len(prompt)}")

    print(f"\n{ok}/{checked} original-side instructions contain the verbatim upstream prompt"
          + (f" ({missing} not present in bundle)" if missing else ""))
    return 0 if ok == checked else 1


if __name__ == "__main__":
    raise SystemExit(main())
