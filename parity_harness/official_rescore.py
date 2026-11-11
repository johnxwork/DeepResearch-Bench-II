#!/usr/bin/env python3
"""Re-score the saved parity reports with the official DeepResearch-Bench-II evaluator.

Reuses the 27 non-empty reports in ./artifacts/reports/ (no new research runs) and grades
them with the UNMODIFIED upstream run_evaluation.py + aggregate_scores.py at the pinned
commit, then compares each report's official score with the score the adapter's
tests/run_test.py recorded in ./artifacts/results.json. The 3 empty outputs are not
scored; they are listed separately.

Steps (each is safe to re-run):
  1. stage    copy reports into upstream's layout: report/<side>-r<run>/idx-<idx>.md
  2. verify   upstream is at the pinned commit; saved rubrics match upstream's;
              planned judge request count
  3. prompts  rebuild every judge prompt with upstream's code and with run_test.py's code
              and compare them byte for byte (no API calls)
  4. run      run upstream run_evaluation.py through a local relay (see below)
  5. compare  run upstream aggregate_scores.py, then write compare.csv / compare.md

--dry-run stops after step 3 and makes no API calls.

Relay: upstream's GeminiClient POSTs {"model", "contents"} with a Bearer token to
GEMINI_API_URL, a proxy format rather than Google's public endpoint. This script starts a
local relay on 127.0.0.1 that passes the request through, so upstream's code runs
unchanged:
  --backend google   Google's generateContent endpoint with an API key (native Gemini
                     transport, like upstream). Key from $GEMINI_API_KEY.
  --backend openai   An OpenAI-compatible gateway, e.g. the parity gateway
                     (--base-url .../v1). Key from $OPENAI_API_KEY. This matches the
                     transport the recorded parity scores used.
"""

import argparse
import csv
import http.server
import importlib.util
import json
import os
import pathlib
import shutil
import subprocess
import sys
import threading
import urllib.error
import urllib.request

UPSTREAM_COMMIT = "ffdff6153ed1b76d87ff46ee371f3e061268aec6"
HERE = pathlib.Path(__file__).resolve().parent
ARTIFACTS = HERE / "artifacts"
CASES = [9, 13, 17, 5, 1]
SIDES = ["original", "harbor"]
RUNS = [1, 2, 3]
GOOGLE_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def model_dir(side, run):
    return f"{side}-r{run}"


# ---------------------------------------------------------------- 1. stage
def stage(work, only=None):
    """Copy reports into work/<report_dir>/<side>-r<run>/idx-<idx>.md.

    Returns (staged, empties). `only` restricts staging to a set of (side, run, idx).
    """
    results = json.loads((ARTIFACTS / "results.json").read_text())
    staged, empties = [], []
    for idx in CASES:
        for side in SIDES:
            for run in RUNS:
                score = results[str(idx)][side].get(str(run))
                if score is None:
                    empties.append((side, run, idx))
                    continue
                if only is not None and (side, run, idx) not in only:
                    continue
                src = ARTIFACTS / "reports" / f"p-{side}-r{run}-{idx}.md"
                if not src.exists():
                    sys.exit(f"[err] scored run has no saved report: {src}")
                dst = work / model_dir(side, run) / f"idx-{idx}.md"
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
                staged.append((side, run, idx, score))
    return staged, empties


# ---------------------------------------------------------------- 2. verify
def load_upstream_tasks(upstream):
    tasks = {}
    with open(upstream / "tasks_and_rubrics.jsonl", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                obj = json.loads(line)
                tasks[int(obj["idx"])] = obj
    return tasks


def verify(upstream, tasks, staged, chunk_size):
    head = subprocess.run(["git", "-C", str(upstream), "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()
    if head != UPSTREAM_COMMIT:
        sys.exit(f"[err] upstream checkout is at {head or '?'}, expected {UPSTREAM_COMMIT}")
    print(f"[ok] upstream at pinned commit {UPSTREAM_COMMIT[:7]}")
    for idx in CASES:
        cfg = json.loads((ARTIFACTS / "configs" / f"{idx}.json").read_text())
        content = tasks[idx]["content"]
        if cfg["rubric"] != content["rubric"] or cfg.get("blocked", {}) != content.get("blocked", {}):
            sys.exit(f"[err] saved rubric/blocked for idx-{idx} differs from upstream")
    print("[ok] saved rubrics and blocked references match upstream for all 5 cases")
    requests = 0
    for _, _, idx, _ in staged:
        rubric = tasks[idx]["content"]["rubric"]
        n = sum(len(rubric.get(d, [])) for d in ["info_recall", "analysis", "presentation"])
        requests += -(-n // chunk_size)
    print(f"[plan] {len(staged)} reports -> {requests} judge requests "
          f"(plus retries on invalid responses, up to 10 per batch)")


# ---------------------------------------------------------------- 3. prompts
def check_prompts(upstream, run_test_path, tasks, staged, chunk_size):
    """Rebuild judge prompts both ways and compare byte for byte. No API calls."""
    sys.path.insert(0, str(upstream))
    try:
        up = load_module("upstream_run_evaluation", upstream / "run_evaluation.py")
    finally:
        sys.path.pop(0)
    rt = load_module("adapter_run_test", run_test_path)
    max_chars = 150000

    def upstream_prompt(paper, task, items, blocked):
        rubric_json = json.dumps({"task": task, "rubric_items": items, "blocked": blocked},
                                 ensure_ascii=False, indent=2)
        return up.PROMPT_TEMPLATE.format(paper=paper, rubric=rubric_json)

    def run_test_prompt(paper, task, items, blocked):
        rubric_json = json.dumps({"task": task, "rubric_items": items, "blocked": blocked},
                                 ensure_ascii=False, indent=2)
        return rt.JUDGE_PROMPT.format(paper=paper, rubric=rubric_json)

    print(f"[prompts] judge template identical to upstream PROMPT_TEMPLATE: "
          f"{rt.JUDGE_PROMPT == up.PROMPT_TEMPLATE}")
    variants = {
        # task text sent to the judge, and whether the report is stripped first
        "given run_test.py template, task = agent prompt (earlier adapter versions)": ("prompt", True),
        "given run_test.py template, task = content.task (current adapter)": ("task", True),
    }
    mismatches = {name: 0 for name in variants}
    total = 0
    for side, run, idx, _ in staged:
        obj = tasks[idx]
        content = obj["content"]
        raw = (ARTIFACTS / "reports" / f"p-{side}-r{run}-{idx}.md").read_text(
            encoding="utf-8", errors="ignore")
        items = [i for d in ["info_recall", "analysis", "presentation"]
                 for i in content["rubric"].get(d, [])]
        batches = [items[i:i + chunk_size] for i in range(0, len(items), chunk_size)]
        up_paper = raw[:max_chars]
        for batch in batches:
            total += 1
            want = upstream_prompt(up_paper, content.get("task", ""), batch, content.get("blocked", {}))
            for name, (task_key, strip) in variants.items():
                paper = (raw.strip() if strip else raw)[:max_chars]
                task = obj["prompt"] if task_key == "prompt" else content.get("task", "")
                if run_test_prompt(paper, task, batch, content.get("blocked", {})) != want:
                    mismatches[name] += 1
    print(f"[prompts] compared {total} judge prompts against upstream's construction:")
    for name, n in mismatches.items():
        print(f"  - {name}: {total - n}/{total} identical")
    return mismatches, total


# ---------------------------------------------------------------- relay
def make_relay(backend, base_url, api_key):
    class Relay(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            model = body.get("model", "gemini-2.5-pro")
            try:
                if backend == "google":
                    req = urllib.request.Request(
                        GOOGLE_URL.format(model=model),
                        data=json.dumps({"contents": body["contents"]}).encode(),
                        headers={"Content-Type": "application/json", "x-goog-api-key": api_key})
                    with urllib.request.urlopen(req, timeout=600) as r:
                        out = r.read()
                else:
                    parts = body["contents"][0]["parts"]
                    if any("text" not in p for p in parts):
                        raise ValueError("openai backend supports text-only requests")
                    text = "".join(p["text"] for p in parts)
                    req = urllib.request.Request(
                        base_url.rstrip("/") + "/chat/completions",
                        data=json.dumps({"model": model,
                                         "messages": [{"role": "user", "content": text}]}).encode(),
                        headers={"Content-Type": "application/json",
                                 "Authorization": f"Bearer {api_key}"})
                    with urllib.request.urlopen(req, timeout=600) as r:
                        resp = json.loads(r.read())
                    usage = resp.get("usage") or {}
                    out = json.dumps({
                        "candidates": [{"content": {"parts": [
                            {"text": resp["choices"][0]["message"]["content"] or ""}]}}],
                        "usageMetadata": {
                            "promptTokenCount": usage.get("prompt_tokens", 0),
                            "candidatesTokenCount": usage.get("completion_tokens", 0),
                            "totalTokenCount": usage.get("total_tokens", 0)},
                    }).encode()
                self.send_response(200)
            except urllib.error.HTTPError as e:
                out = e.read() or str(e).encode()
                self.send_response(e.code)
            except Exception as e:  # surfaced to upstream as an HTTP error, which it retries
                out = json.dumps({"error": str(e)}).encode()
                self.send_response(502)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(out)

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Relay)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


# ---------------------------------------------------------------- 4. run
def successful_records(result_jsonl):
    """Latest successful record per (model_dir, idx), plus still-unresolved error records."""
    done, errors = {}, []
    if not result_jsonl.exists():
        return done, errors
    for line in result_jsonl.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        key = (obj["model"], int(obj["idx"]))
        result = obj.get("result") or {}
        if "error" in result or "scores" not in result:
            errors.append((key, result.get("error", "no scores")))
        else:
            done[key] = result
    # Keep only failures that no later successful record resolved.
    return done, [(k, e) for k, e in errors if k not in done]


def run_upstream(upstream, report_dir, work, args, api_key):
    relay = make_relay(args.backend, args.base_url, api_key)
    url = f"http://127.0.0.1:{relay.server_address[1]}/"
    cmd = [sys.executable, str(upstream / "run_evaluation.py"),
           "--pdf_dir", str(report_dir),
           "--out_jsonl", str(work / "result.jsonl"),
           "--tasks_jsonl", str(upstream / "tasks_and_rubrics.jsonl"),
           "--chunk_size", str(args.chunk_size),
           "--max_workers", str(args.workers),
           "--max_retries", "10",
           "--max_paper_chars", "150000",
           "--log_file", str(work / "run_evaluation.log"),
           "--model", args.model,
           "--api_url", url,
           "--token", "relay"]  # the relay holds the real key
    print(f"[run] upstream run_evaluation.py via {args.backend} relay -> {url}")
    try:
        subprocess.run(cmd, cwd=work, check=True)
    finally:
        relay.shutdown()


# ---------------------------------------------------------------- 5. compare
def compare(upstream, work, staged, empties, prompt_check):
    subprocess.run([sys.executable, str(upstream / "aggregate_scores.py"),
                    "--input", str(work / "result.jsonl"),
                    "--output-prefix", str(work / "agg_scores"),
                    "--tasks-file", str(upstream / "tasks_and_rubrics.jsonl")],
                   cwd=work, check=True)
    agg = load_module("upstream_aggregate_scores", upstream / "aggregate_scores.py")
    done, errors = successful_records(work / "result.jsonl")

    rows = []
    for side, run, idx, run_test_score in staged:
        result = done.get((model_dir(side, run), idx))
        dims = agg.compute_dimension_averages(result) if result else {}
        official = dims.get("total")
        rows.append({
            "side": side, "run": run, "idx": idx,
            "run_test_score": round(run_test_score, 6),
            "official_score": None if official is None else round(official, 6),
            "diff_official_minus_run_test": None if official is None else round(official - run_test_score, 6),
            "official_blocked_rate": None if dims.get("blocked_rate") is None else round(dims["blocked_rate"], 6),
        })
    with open(work / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    scored = [r for r in rows if r["official_score"] is not None]
    diffs = [r["diff_official_minus_run_test"] for r in scored]
    lines = ["# Official-evaluator re-score of the saved parity reports", "",
             f"Upstream `imlrz/DeepResearch-Bench-II@{UPSTREAM_COMMIT[:7]}` "
             "`run_evaluation.py` + `aggregate_scores.py`, unmodified; "
             f"{len(scored)}/{len(rows)} reports scored.", ""]
    if diffs:
        mean_abs = sum(abs(d) for d in diffs) / len(diffs)
        lines += [f"- Mean official − run_test.py: **{sum(diffs) / len(diffs):+.4f}**; "
                  f"mean |diff|: **{mean_abs:.4f}**; max |diff|: **{max(abs(d) for d in diffs):.4f}**."]
        for side in SIDES:
            s = [r for r in scored if r["side"] == side]
            if s:
                lines.append(f"- {side}: official mean {sum(r['official_score'] for r in s) / len(s):.4f} "
                             f"vs run_test.py mean {sum(r['run_test_score'] for r in s) / len(s):.4f} "
                             f"({len(s)} reports).")
    if prompt_check:
        mismatches, total = prompt_check
        lines += ["", "Judge-prompt construction (byte-for-byte, no API calls):"]
        lines += [f"- {name}: {total - n}/{total} identical to upstream" for name, n in mismatches.items()]
    lines += ["", "| side | run | idx | run_test.py | official | diff |", "|---|---|---|---|---|---|"]
    for r in rows:
        off = "error" if r["official_score"] is None else f"{r['official_score']:.4f}"
        diff = "" if r["diff_official_minus_run_test"] is None else f"{r['diff_official_minus_run_test']:+.4f}"
        lines.append(f"| {r['side']} | {r['run']} | {r['idx']} | {r['run_test_score']:.4f} | {off} | {diff} |")
    lines += ["", "**Empty outputs (not scored, accounted for separately):** "
              + ", ".join(f"idx-{i} {s} r{r}" for s, r, i in empties)]
    if errors:
        lines += ["", f"**Unresolved upstream errors** ({len(errors)}; retry with `--retry-errors`): "
                  + "; ".join(f"{m} idx-{i}: {e}" for (m, i), e in errors)]
    (work / "compare.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[done] {work / 'compare.md'}, {work / 'compare.csv'}, {work}/agg_scores_*.csv")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--upstream", required=True, type=pathlib.Path,
                    help=f"checkout of imlrz/DeepResearch-Bench-II at {UPSTREAM_COMMIT[:7]}")
    ap.add_argument("--run-test", type=pathlib.Path,
                    help="adapter tests/run_test.py, for the judge-prompt comparison (optional)")
    ap.add_argument("--work", type=pathlib.Path, default=ARTIFACTS / "official_rescore")
    ap.add_argument("--backend", choices=["google", "openai"], default="google")
    ap.add_argument("--base-url", help="OpenAI-compatible base URL (backend=openai), e.g. <gateway>/v1")
    ap.add_argument("--model", default="gemini-2.5-pro")
    ap.add_argument("--workers", type=int, default=2, help="concurrent reports (upstream default is 10)")
    ap.add_argument("--chunk-size", type=int, default=50)
    ap.add_argument("--dry-run", action="store_true", help="stage, verify and compare prompts only")
    ap.add_argument("--retry-errors", action="store_true",
                    help="re-run only reports without a successful upstream record")
    args = ap.parse_args()

    upstream = args.upstream.resolve()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    tasks = load_upstream_tasks(upstream)

    report_dir = work / "report"
    staged, empties = stage(report_dir)
    print(f"[stage] {len(staged)} reports staged, {len(empties)} empty outputs set aside: "
          + ", ".join(f"idx-{i} {s} r{r}" for s, r, i in empties))
    verify(upstream, tasks, staged, args.chunk_size)
    prompt_check = None
    if args.run_test:
        prompt_check = check_prompts(upstream, args.run_test.resolve(), tasks, staged, args.chunk_size)
    if args.dry_run:
        print("[dry-run] no API calls made")
        return

    key_env = "GEMINI_API_KEY" if args.backend == "google" else "OPENAI_API_KEY"
    api_key = os.environ.get(key_env)
    if not api_key:
        sys.exit(f"[err] set ${key_env} for --backend {args.backend}")
    if args.backend == "openai" and not args.base_url:
        sys.exit("[err] --base-url is required for --backend openai")

    done, _ = successful_records(work / "result.jsonl")
    if args.retry_errors:
        todo = {(s, r, i) for s, r, i, _ in staged if (model_dir(s, r), i) not in done}
        if not todo:
            print("[retry] every report already has a successful record")
        else:
            report_dir = work / "report_retry"
            shutil.rmtree(report_dir, ignore_errors=True)
            stage(report_dir, only=todo)
            print(f"[retry] re-running {len(todo)} report(s)")
            run_upstream(upstream, report_dir, work, args, api_key)
    elif done:
        sys.exit(f"[err] {work / 'result.jsonl'} already has results; use --retry-errors to "
                 "fill gaps, or pick a new --work directory")
    else:
        run_upstream(upstream, report_dir, work, args, api_key)
    compare(upstream, work, staged, empties, prompt_check)


if __name__ == "__main__":
    main()
