#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


TOOLS = [
    "ab_run",
    "add_field",
    "adjust_performance",
    "analyze_tracking",
    "benchmark_graph_optimizations",
    "cancel_job",
    "check_sandbox_manager_status",
    "component_search",
    "dml_lookup",
    "docgen",
    "edit_graph",
    "ensure_supporting_sandbox",
    "export_sandboxes",
    "file_info",
    "file_view_data",
    "generate_code_coverage_report",
    "generate_graph",
    "generate_test_data_for_graph",
    "get_graph_edit_instructions",
    "get_graph_info",
    "get_job_result",
    "get_job_status",
    "list_files",
    "list_jobs",
    "list_sandboxes",
    "multi_tool_call",
    "optimize_graph",
    "query_graph",
    "read_binary_file",
    "read_text_file",
    "resolve_parameters",
    "sandbox_import",
    "sandbox_info",
    "set_file_type",
    "update_job_progress",
    "validate_graph",
    "validate_graph_report",
    "write_text_file",
]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate Gemini CLI settings for the ABI MCP server without embedding secrets."
    )
    parser.add_argument("--token-env", default="ABI_MCP_TOKEN")
    parser.add_argument("--url-env", default="ABI_MCP_HTTP_URL")
    parser.add_argument("--no-proxy-env", default="ABI_NO_PROXY")
    parser.add_argument("--compat-url-type", action="store_true")
    parser.add_argument("--output", default=".gemini/settings.json")
    parser.add_argument("--env-output", default=".env.example")
    args = parser.parse_args()

    server = {
        "trust": False,
        "headers": {"Authorization": "Bearer $" + args.token_env},
        "timeout": 600000,
        "includeTools": TOOLS,
    }
    if args.no_proxy_env:
        server["env"] = {"NO_PROXY": "$" + args.no_proxy_env}
    if args.compat_url_type:
        server.update({"url": "$" + args.url_env, "type": "http"})
    else:
        server["httpUrl"] = "$" + args.url_env

    payload = {
        "general": {"previewFeatures": True, "defaultApprovalMode": "default"},
        "security": {"auth": {"selectedType": "oauth-personal"}},
        "mcp": {"allowed": ["abi"]},
        "mcpServers": {"abi": server},
        "policyPaths": ["policies/abi-mcp-policy.toml"],
    }

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        output.with_suffix(output.suffix + ".bak").write_text(
            output.read_text(encoding="utf-8"), encoding="utf-8"
        )
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    env_output = Path(args.env_output)
    env_output.write_text(
        "\n".join(
            [
                "# Copy to .gemini/.env or set these values through a secret manager.",
                "# Never commit real tokens or environment-specific endpoints.",
                f"{args.url_env}=REPLACE_WITH_MCP_HTTP_URL",
                f"{args.token_env}=REPLACE_WITH_TOKEN",
                f"{args.no_proxy_env}=",
                "GEMINI_MODEL=auto",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(f"Wrote {output} and {env_output}; no secret values were stored.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
