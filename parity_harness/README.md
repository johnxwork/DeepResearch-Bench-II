# Harbor Parity Harness (original-benchmark side)

This directory adds a report-generation harness to DeepResearch-Bench-II so the
benchmark can be run with a Harbor-compatible agent for parity experiments with
the [Harbor adapter](https://github.com/harbor-framework/harbor/tree/main/adapters/deepresearch-bench)
("Scenario 2" of Harbor's adapter guide: the upstream benchmark is harness-free,
so the fork supplies the agent).

The upstream evaluation pipeline (`run_evaluation.py`, `aggregate_scores.py`,
`gemini_client.py`) is **unmodified** — this harness only produces the report
files that pipeline consumes.

## Symmetry with the Harbor side

| Setting | Value | Harbor-side equivalent |
|---|---|---|
| Container image | `parity_harness/Dockerfile` (python:3.13-slim + git/curl/jq + litellm/pdfplumber) | adapter task `environment/Dockerfile` (identical layers) |
| Agent | claude-code, pinned via `CLAUDE_CODE_VERSION` build arg (default 2.1.170) | `harbor run ... -a claude-code==<same version>` |
| Model | `--model` (default `claude-haiku-4-5-20251001`) | `model_name` in the run config (must be the same dated ID) |
| Instruction | case `prompt` + `## Expected Output` suffix, byte-identical to the adapter's `instruction.md` template | generated `instruction.md` |
| Launch command | `claude --verbose --output-format=stream-json --permission-mode=bypassPermissions --print -- <instruction>` | identical (from `src/harbor/agents/installed/claude_code.py`) |
| Launch env | `FORCE_AUTO_BACKGROUND_TASKS`, `ENABLE_BACKGROUND_TASKS`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`, `IS_SANDBOX=1`, `CLAUDE_CONFIG_DIR` | identical |
| Resources / timeout | `--cpus 1 --memory 2g`, 3600 s agent timeout | `task.toml`: cpus=1, memory_mb=2048, `[agent].timeout_sec=3600` |
| Judge | `.env`: `GEMINI_MODEL=gemini-2.5-pro`, `CHUNK_SIZE=50` (default) | verifier `MODEL_NAME=gemini/gemini-2.5-pro`, chunk 50 |
| Parity subset | `--split parity` → `idx % 4 == 1` (33 cases) | adapter `--split parity` (same rule) |

**Known asymmetry (accepted, documented):** Harbor executes the agent as a
non-root user inside the task container; this harness runs it as root.
`IS_SANDBOX=1` makes claude-code's permission behavior identical in both cases.

## Usage

```bash
# 1. Build the agent image (pin the version agreed for the parity run)
docker build -t drb2-claude-code --build-arg CLAUDE_CODE_VERSION=2.1.170 parity_harness/

# 2. Generate reports for the parity subset (one label per run)
export ANTHROPIC_API_KEY=sk-ant-...
python parity_harness/generate_reports.py --split parity --label claude-code-run1

# Sanity-check variant (5-10 cases first, per Harbor's parity protocol):
python parity_harness/generate_reports.py --task-ids idx-1 idx-5 idx-9 idx-13 idx-17 --label sanity

# 3. Score with the unmodified official pipeline
#    .env at the repo root: GEMINI_API_URL=..., GEMINI_API_TOKEN=..., GEMINI_MODEL=gemini-2.5-pro
python run_evaluation.py --pdf_dir report
python aggregate_scores.py

# 4. Repeat steps 2-3 with --label claude-code-run2 / run3, alternating with
#    Harbor-side runs (never complete all runs on one side first).
```

Per-case agent trajectories (claude-code stream-json logs) are kept under
`parity_work/<label>/idx-N/logs/agent/claude-code.txt` for the overlap/debug
analysis steps of the parity protocol.

## Values to record in parity_experiment.json notes

- claude-code version (`claude --version` inside the image)
- exact model ID
- Harbor commit on the Harbor side
- image digest (`docker images --digests drb2-claude-code`)
- judge model + chunk size (gemini-2.5-pro, 50)
- dates of each run
