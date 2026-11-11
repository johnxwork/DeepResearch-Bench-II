# Harbor Parity Harness — original-benchmark side (`claude-code` + `deepseek-v4-pro`)

This directory runs **DeepResearch-Bench-II the original way** — feeding each task's
**raw upstream prompt** to a research agent and scoring the resulting report with the
upstream `gemini-2.5-pro` rubric judge — so the numbers can be compared, run for run,
against the [Harbor adapter](https://github.com/harbor-framework/harbor/tree/main/adapters/deepresearch-bench).

The point of a Harbor *parity* test is to show the adapter is faithful: **the same agent
should score the same whether it is driven by the raw upstream prompt (this harness) or
by the adapter's `instruction.md` (the Harbor side).** If the two score distributions
overlap, the adapter introduces no systematic shift.

> **Note on an earlier draft.** An earlier version of this harness targeted NVIDIA AI-Q.
> That approach was dropped; the demonstrated parity (and the Harbor PR) uses
> **`claude-code` driving `deepseek-v4-pro`** as the research agent on **both** sides.
> This directory now reflects that.

## The agent is identical on both sides

The whole experiment hinges on running the **same agent, model, tools, and judge** on
both sides; only the task-presentation harness differs. That is the variable parity
isolates.

| Setting | This harness (original side) | Harbor side |
|---|---|---|
| Agent | `claude-code` CLI 2.1.177 | `claude-code` CLI 2.1.177 (Harbor-native agent) |
| Model | `deepseek-v4-pro` via the parity gateway (`ANTHROPIC_BASE_URL`, Anthropic-compatible) | same |
| Instruction the agent receives | the **raw upstream `prompt`** (verbatim from `tasks_and_rubrics.jsonl`) + a one-line "write the report to `/workspace/output.md`" suffix | the adapter's `instruction.md` (same upstream prompt + the adapter's output-format suffix) |
| Tools | Claude Code's built-in web/research tools | same |
| Judge | `gemini-2.5-pro`, chunk 50, 1/0/-1 rubric scoring — the upstream judge prompt, run via the adapter's `tests/run_test.py` (a verbatim port of the upstream pipeline) | same `run_test.py`, same judge |
| Parity subset | `idx % 4 == 1` (the deterministic parity split) | adapter `--split parity` (same rule) |
| Orchestration | one agent invocation per task, sequential (`run_parity.py`) | one Harbor container per task |

Using the **same `run_test.py` judge on both sides** is deliberate: it isolates the only
thing that differs — the agent-execution harness — which is the relevant parity question
for a harness-free, report-in/score-out benchmark.

## What "original side" means here

DeepResearch-Bench-II is **harness-free**: it ships tasks + rubrics and a judge, but no
agent/inference harness — systems submit pre-generated reports. So "running it the
original way" means: take the upstream `prompt`, hand it to a research agent, collect the
report, and score it with the upstream rubric judge. That is exactly what `run_parity.py`
does. The agent never sees the rubric, the reference report, or the benchmark identity —
only the prompt.

Provenance is verifiable: `check_provenance.py` confirms every `original-<idx>.txt`
instruction begins with the verbatim upstream `prompt` for that `idx`.

## Prerequisites

Inference is fully remote (gateway), so **no GPU is required**.

1. A container/host with the `claude` CLI installed and on `PATH` (the harness shells out
   to it). `run_parity.py` drives it via `podman exec` into a long-lived container; adapt
   `CONTAINER`/`pexec` if you run the CLI directly.
2. Export the gateway key (used for both the agent and the judge):
   ```bash
   export PARITY_API_KEY=...   # gateway key; agent uses it as ANTHROPIC_AUTH_TOKEN, judge as OPENAI_API_KEY
   ```
   Gateway base URLs are set at the top of `run_parity.py` (`GW_ANT` / `GW_OAI`).

## Usage

```bash
# 1. Build the per-side instruction files from the upstream prompts (parity subset),
#    and confirm each original-side instruction == upstream prompt + output suffix.
python parity_harness/check_provenance.py --write-instructions --split parity

# 2. Run the parity driver: per case, 3 original-side runs then 3 Harbor-side runs,
#    each scored immediately by run_test.py (gemini-2.5-pro). Sequential, resumable,
#    stops cleanly on a gateway quota error so completed work is never lost.
python parity_harness/run_parity.py

# 3. Inspect results: per-case scores + range-overlap verdict.
cat parity_harness/artifacts/results.json
```

## Proof bundle — `artifacts/`

Every data point behind the PASS verdict is preserved here, fully traceable:

| Path | Contents |
|---|---|
| `artifacts/PARITY_DEMONSTRATION.md` | Human-readable writeup: setup, method, results table, interpretation, caveats |
| `artifacts/results.json` | All scores + per-case range-overlap verdicts (machine-readable; empties recorded as `null`) |
| `artifacts/reports/p-<side>-r<run>-<idx>.md` | Every deep-research report the agent produced (27 files) |
| `artifacts/judge_logs/score-<side>-<run>-<idx>.log` | The judge's per-batch rubric scoring for each report (e.g. `Final Score: 0.7143`) |
| `artifacts/instructions/<side>-<idx>.txt` | The exact prompt each side received |
| `artifacts/configs/<idx>.json` | The hidden rubric + blocked-reference list the judge graded against |
| `artifacts/driver.log` | The full sequential generation+scoring log, in order |

**To re-verify any single number** — e.g. idx-9 original run-1 = 0.714 — open
`artifacts/reports/p-original-r1-9.md` (the report),
`artifacts/judge_logs/score-original-1-9.log` (`Final Score: 0.7143`), and
`artifacts/configs/9.json` (the rubric it was graded against). The chain is closed end
to end for all 27 scored runs.

## On the 3 empty runs

3 of 30 runs came back with a **0-byte report** (`bytes=0` in `driver.log`: idx-13
original r1, idx-13 Harbor r2, idx-5 Harbor r3) — the agent terminated without writing
`/workspace/output.md`. They are recorded as `null` in `results.json` rather than scored.
Treating an empty report as `0.0` instead would only *lower* both sides symmetrically and
does not change any range-overlap verdict; every case still has ≥2 scored runs per side.

## Official-evaluator re-score — `official_rescore.py`

Re-grades the 27 saved non-empty reports in `artifacts/reports/` with the **unmodified**
upstream `run_evaluation.py` + `aggregate_scores.py` at the pinned commit `ffdff61`, and
compares each report's official score with the `run_test.py` score in `results.json`. No new
research runs; the 3 empty outputs are listed separately, not scored. Cost: 53 judge
requests (plus upstream's retries on invalid responses).

```bash
git clone https://github.com/imlrz/DeepResearch-Bench-II.git upstream
git -C upstream checkout ffdff6153ed1b76d87ff46ee371f3e061268aec6
pip install requests   # upstream's only runtime dependency for markdown reports

# Free: stage reports, verify pins/rubrics, and compare judge prompts byte for byte
python parity_harness/official_rescore.py --upstream upstream \
  --run-test <adapters>/src/deepresearch-bench/src/deepresearch_bench/task-template/tests/run_test.py --dry-run

# Native Gemini API (same transport as upstream)
GEMINI_API_KEY=... python parity_harness/official_rescore.py --upstream upstream --backend google
# or the parity gateway's OpenAI-compatible endpoint (the transport the recorded scores used)
OPENAI_API_KEY=... python parity_harness/official_rescore.py --upstream upstream \
  --backend openai --base-url <gateway>/v1

# Re-run only reports that upstream recorded as errors
python parity_harness/official_rescore.py --upstream upstream --backend google --retry-errors
```

Upstream's `GeminiClient` POSTs `{model, contents}` with a Bearer token to `GEMINI_API_URL`.
The script starts a local relay on `127.0.0.1` that forwards those requests to the chosen
backend, so upstream's code runs unchanged. Output goes to `artifacts/official_rescore/`:
`result.jsonl` (upstream's raw output), `agg_scores_*.csv` (upstream's aggregation),
`compare.csv` and `compare.md` (per-report official vs `run_test.py`).
