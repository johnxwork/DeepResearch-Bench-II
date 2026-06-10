# Replica of the Harbor adapter task environment for parity report generation.
#
# Base layers mirror adapters/deepresearch-bench/src/deepresearch_bench/
# task-template/environment/Dockerfile in harbor-framework/harbor exactly,
# then add a pinned claude-code install replicating Harbor's installed-agent
# setup (src/harbor/agents/installed/claude_code.py, Debian path).
FROM python:3.13-slim

WORKDIR /workspace

# Install system dependencies (identical to the Harbor task image)
RUN apt-get update && apt-get install -y \
    git curl jq \
    && rm -rf /var/lib/apt/lists/*

# Install litellm and pdfplumber (identical to the Harbor task image; unused by
# the agent but kept so the container contents match on both sides)
RUN pip install --no-cache-dir litellm==1.83.14 pdfplumber==0.11.9

# Pin to the claude-code version agreed for the parity run. The Harbor side
# must pin the same version: harbor run ... -a claude-code==<version>
ARG CLAUDE_CODE_VERSION=2.1.170
RUN curl -fsSL https://claude.ai/install.sh | bash -s -- ${CLAUDE_CODE_VERSION}
ENV PATH="/root/.local/bin:$PATH"

RUN claude --version
