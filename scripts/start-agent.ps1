$ErrorActionPreference = "Stop"

if (-not $env:ABI_MCP_HTTP_URL) { throw "ABI_MCP_HTTP_URL is not set." }
if (-not $env:ABI_MCP_TOKEN) { throw "ABI_MCP_TOKEN is not set." }
if ($env:ABI_NO_PROXY) { $env:NO_PROXY = $env:ABI_NO_PROXY }

$model = if ($env:GEMINI_MODEL) { $env:GEMINI_MODEL } else { "auto" }
gemini --model $model --approval-mode plan
