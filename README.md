# ABI MCP Agent Starter

This repository contains a small Gemini CLI project for working with an ABI MCP server.
It intentionally does not include any organization-specific hostnames, private IPs,
tokens, screenshots, or environment defaults.

## Files

- `GEMINI.md` - agent operating instructions.
- `.gemini/settings.http.example.json` - recommended Gemini CLI MCP settings.
- `.gemini/settings.compat-url-type.example.json` - compatibility settings for builds that expect `type` plus `url`.
- `.gemini/commands/abi` - a short set of reusable slash commands.
- `policies/abi-mcp-policy.toml` - safety policy for production blocks and write approvals.
- `scripts` - launch and settings-generation helpers.

## Configure

Install Gemini CLI, then copy the sample environment and settings files:

```powershell
npm install -g @google/gemini-cli
Copy-Item .env.example .gemini\.env
Copy-Item .gemini\settings.http.example.json .gemini\settings.json
```

Edit `.gemini/.env` locally and set:

```text
ABI_MCP_HTTP_URL=your MCP HTTP endpoint
ABI_MCP_TOKEN=your token
ABI_NO_PROXY=optional comma-separated bypass list
GEMINI_MODEL=auto
```

Do not commit `.gemini/.env` or `.gemini/settings.json`.

## Install the policy

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\policies" | Out-Null
Copy-Item policies\abi-mcp-policy.toml "$env:USERPROFILE\.gemini\policies\abi-mcp-policy.toml" -Force
```

## Start

```powershell
.\scripts\start-agent.ps1
```

Inside Gemini CLI:

```text
/mcp
/mcp desc
/commands reload
/abi:connect
```

## Workflow guardrails

- Keep `trust: false` for MCP tools.
- Use read-only inspection tools before proposing changes.
- Validate graph changes before execution.
- Stop before production-like paths or environments.
- Keep tokens in local environment files or a secret manager, never in source.

See `docs/prompt-library.md` for the trimmed command examples and
`docs/tool-contract.md` for the expected tool categories.
