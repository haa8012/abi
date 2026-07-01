# ABI MCP Tool Contract

The live `/mcp desc` schema is authoritative. This file gives the agent a stable
local routing guide and should be updated when the deployed MCP surface changes.

## Expected Categories

| Category | Examples | Default posture |
| --- | --- | --- |
| Health and inventory | `check_sandbox_manager_status`, `list_sandboxes`, `list_jobs` | Read-only |
| Graph inspection | `get_graph_info`, `query_graph`, `resolve_parameters` | Read-only |
| Knowledge lookup | `component_search`, `dml_lookup`, `get_graph_edit_instructions` | Read-only |
| Validation | `validate_graph`, `validate_graph_report` | Read-only |
| Sensitive read | `file_view_data`, `get_job_result`, `read_binary_file`, `read_text_file` | Ask first |
| Execution | `ab_run`, `generate_code_coverage_report`, `generate_test_data_for_graph` | Approval required |
| Graph writes | `generate_graph`, `edit_graph`, `add_field`, `multi_tool_call` | Approval required |
| Shared writes | `sandbox_import`, `set_file_type`, `write_text_file`, `export_sandboxes` | Approval required |
| Performance changes | `adjust_performance`, `optimize_graph`, `benchmark_graph_optimizations` | Approval required |
| Internal | `update_job_progress` | Deny |

## Required Practices

1. Prefer read-only tools for discovery.
2. Use sensitive-read tools only when metadata is insufficient.
3. Retrieve graph-edit instructions before graph writes.
4. Validate immediately after graph writes.
5. Stop before production-like targets.
6. Poll asynchronous jobs before fetching results.
7. Do not call internal producer-only tools.
