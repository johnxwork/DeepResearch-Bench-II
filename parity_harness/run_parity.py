#!/usr/bin/env python3
"""Sequential parity driver — claude-code + deepseek-v4-pro.

This is the exact driver that produced the proof bundle in ./artifacts/. For each case
(order 9,13,17,5,1) it runs the ORIGINAL side 3 times, then the HARBOR side 3 times,
scoring each report immediately, then records per-case parity (range overlap). One run
at a time (no concurrency) to bound gateway-token spend. Reuses any existing report on
disk. Saves results incrementally and STOPS gracefully on a 403/quota error so completed
cases are preserved. Resumable: re-running skips (side,run) pairs already scored.

Both sides invoke the same `claude` CLI with ANTHROPIC_BASE_URL -> the parity gateway and
ANTHROPIC_MODEL=deepseek-v4-pro. The ONLY difference between sides is the instruction text
fed on stdin: the original side gets the raw upstream prompt (instr/original-<idx>.txt);
the Harbor side gets the adapter's instruction.md (instr/harbor-<idx>.txt). Scoring uses
the adapter's tests/run_test.py (gemini-2.5-pro), identical on both sides.

Setup notes (so the constants below read clearly):
  CONTAINER  a long-lived container with the `claude` CLI on PATH and the parity
             instruction/config files staged under /tmp/parity/ (instr/ and cfg/).
             Named "aiq-smoke" here only because it was reused from an earlier smoke
             test; nothing AI-Q-specific remains. Point it at any claude-CLI container.
  RESULTS    host JSON written incrementally; mirrored into ARTIFACTS/results.json.
  ARTIFACTS  where reports + judge logs are copied out of the volatile container.
"""
import json
import os
import pathlib
import subprocess

CONTAINER = "aiq-smoke"  # long-lived container with the `claude` CLI (see module docstring)
GW_ANT = "http://pp-api-ec82a10d0c5d226c.elb.us-west-2.amazonaws.com:3000"  # parity gateway (Anthropic-compat)
GW_OAI = GW_ANT + "/v1"  # same gateway, OpenAI-compatible endpoint (for the judge)
ORDER = [9, 13, 17, 5, 1]
RUNS = [1, 2, 3]
AGENT_TIMEOUT = 1800  # 30 min/run cap
RESULTS = "/home/johnx/parity_seq_results.json"
ARTIFACTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artifacts")


def archive(side, run, idx):
    """Copy this run's report + judge log out of the volatile container to the host bundle."""
    rep = f"/workspace/p-{side}-r{run}-{idx}.md"
    subprocess.run(["podman", "cp", f"{CONTAINER}:{rep}", f"{ARTIFACTS}/reports/"],
                   capture_output=True)
    subprocess.run(["podman", "cp", f"{CONTAINER}:/tmp/score-{side}-{run}-{idx}.log",
                    f"{ARTIFACTS}/judge_logs/"], capture_output=True)
    subprocess.run(["cp", RESULTS, f"{ARTIFACTS}/results.json"], capture_output=True)

results = {}
if os.path.exists(RESULTS):
    try:
        results = json.loads(pathlib.Path(RESULTS).read_text())
    except Exception:
        results = {}


def save():
    pathlib.Path(RESULTS).write_text(json.dumps(results, indent=2, default=str))


def pexec(env, cmd, timeout=None):
    full = ["podman", "exec"]
    for k, v in (env or {}).items():
        full += ["-e", f"{k}={v}"]
    full += [CONTAINER, "bash", "-lc", cmd]
    return subprocess.run(full, capture_output=True, text=True, timeout=timeout)


def is_quota(text):
    t = (text or "").lower()
    return (
        "token quota" in t
        or "quota is not enough" in t
        or ("insufficient" in t and "balance" in t)
    )


def size(report):
    chk = pexec({}, f"wc -c < {report} 2>/dev/null || echo 0")
    try:
        return int((chk.stdout or "0").strip() or 0)
    except ValueError:
        return 0


def gen(side, run, idx):
    """Generate one report. Returns 'reused' | 'ok' | 'empty' | 'quota'."""
    report = f"/workspace/p-{side}-r{run}-{idx}.md"
    if size(report) > 500:
        print(f"[reuse] {side} r{run} idx{idx} bytes={size(report)}", flush=True)
        return "reused"
    base = f"/tmp/parity/instr/{side}-{idx}.txt"
    instr = f"/tmp/parity/instr/{side}-r{run}-{idx}.txt"
    cfg = f"/tmp/cc-{side}-{run}-{idx}"
    log = f"/tmp/cc-{side}-r{run}-{idx}.log"
    env = {
        "ANTHROPIC_BASE_URL": GW_ANT,
        "ANTHROPIC_MODEL": "deepseek-v4-pro",
        "CLAUDE_CONFIG_DIR": cfg,
        "IS_SANDBOX": "1",
        "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
    }
    cmd = (
        "export PATH=/root/.local/bin:$PATH; "
        'export ANTHROPIC_AUTH_TOKEN="$ANTHROPIC_API_KEY"; '
        f"mkdir -p {cfg} /workspace; rm -f {report}; "
        f"sed 's#/workspace/output.md#{report}#g' {base} > {instr}; "
        f"timeout {AGENT_TIMEOUT} claude --output-format=stream-json --verbose "
        f"--permission-mode=bypassPermissions --print < {instr} > {log} 2>&1; echo EXIT=$?"
    )
    try:
        pexec(env, cmd, timeout=AGENT_TIMEOUT + 180)
    except subprocess.TimeoutExpired:
        print(f"[timeout] {side} r{run} idx{idx}", flush=True)
    q = pexec(
        {},
        f"grep -aoiE 'token quota|quota is not enough|insufficient balance' {log} 2>/dev/null | head -1",
    )
    if is_quota(q.stdout):
        return "quota"
    sz = size(report)
    print(f"[gen] {side} r{run} idx{idx} bytes={sz}", flush=True)
    return "ok" if sz > 500 else "empty"


def score(side, run, idx):
    """Score one report. Returns (score|None, quota_hit)."""
    report = f"/workspace/p-{side}-r{run}-{idx}.md"
    slog = f"/tmp/score-{side}-{run}-{idx}.log"
    env = {"MODEL_NAME": "openai/gemini-2.5-pro", "OPENAI_API_BASE": GW_OAI, "OPENAI_BASE_URL": GW_OAI}
    cmd = (
        'export OPENAI_API_KEY="$ANTHROPIC_API_KEY"; '
        f"cp /tmp/parity/cfg/{idx}.json /tests/config.json; "
        f"if [ -s {report} ]; then cp {report} /workspace/output.md; rm -f /logs/verifier/reward.txt; "
        f"python3 /tests/run_test.py > {slog} 2>&1; "
        f"cat /logs/verifier/reward.txt 2>/dev/null || echo NA; else echo MISSING; fi"
    )
    r = pexec(env, cmd, timeout=900)
    lines = (r.stdout or "").strip().splitlines()
    last = lines[-1] if lines else "ERR"
    q = pexec(
        {},
        f"grep -aoiE 'token quota|quota is not enough|insufficient balance' {slog} 2>/dev/null | head -1",
    )
    if is_quota(q.stdout):
        return None, True
    try:
        return float(last), False
    except ValueError:
        return None, False


def overlap(a, b):
    a = [x for x in a if x is not None]
    b = [x for x in b if x is not None]
    if not a or not b:
        return None
    return (max(a) >= min(b)) and (max(b) >= min(a))


stop = False
for idx in ORDER:
    if stop:
        break
    rec = results.setdefault(str(idx), {"original": {}, "harbor": {}})
    for side in ["original", "harbor"]:
        if stop:
            break
        for run in RUNS:
            key = str(run)
            if rec.get(side, {}).get(key) is not None:
                print(f"[have] {side} r{run} idx{idx} = {rec[side][key]}", flush=True)
                archive(side, run, idx)
                continue
            st = gen(side, run, idx)
            if st == "quota":
                print(f"[QUOTA] generation stop at {side} r{run} idx{idx}", flush=True)
                stop = True
                break
            sc, q = score(side, run, idx)
            if q:
                print(f"[QUOTA] scoring stop at {side} r{run} idx{idx}", flush=True)
                stop = True
                break
            rec[side][key] = sc
            print(f"[score] {side} r{run} idx{idx} = {sc}", flush=True)
            save()
    o = [rec["original"].get(str(r)) for r in RUNS]
    h = [rec["harbor"].get(str(r)) for r in RUNS]
    rec["parity"] = {"original": o, "harbor": h, "range_overlap": overlap(o, h)}
    save()
    print(f"=== idx{idx} parity: original={o} harbor={h} overlap={rec['parity']['range_overlap']} ===", flush=True)

print(f"DRIVER_DONE stop={stop}", flush=True)
save()
