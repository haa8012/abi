#!/usr/bin/env bash
set -euo pipefail

: "${ABI_MCP_HTTP_URL:?Set ABI_MCP_HTTP_URL}"
: "${ABI_MCP_TOKEN:?Set ABI_MCP_TOKEN}"
if [[ -n "${ABI_NO_PROXY:-}" ]]; then
  export NO_PROXY="$ABI_NO_PROXY"
fi

exec gemini --model "${GEMINI_MODEL:-auto}" --approval-mode plan
