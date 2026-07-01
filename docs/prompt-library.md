# ABI MCP Prompt Examples

These examples are intentionally generic. Replace placeholders with server-visible
paths and environment names from your own MCP deployment.

## Safety Legend

- Read-only: inspect metadata or validation output.
- Sensitive read: may return records, logs, binary files, or generated artifacts.
- Approval required: executes work, changes files, imports, cancels jobs, or writes shared assets.

## Connect

Command: `/abi:connect`

Prompt:

```text
Start by running /mcp desc and confirm the MCP server named abi is ready.
Use read-only status, sandbox, and job inventory tools with small limits.
Report workspace status, visible tools, authentication health, and safe next actions.
Do not print authorization headers or token-derived values.
```

## Tool Inventory

Command: `/abi:tool-map`

Prompt:

```text
Inspect the live abi MCP tool descriptions and compare them with docs/tool-contract.md.
Classify each tool as read-only, sensitive read, validation, execution, write,
destructive, asynchronous, or internal. Do not execute state-changing tools.
```

## Graph Overview

Command: `/abi:graph-info {{GRAPH_PATH}}`

Prompt:

```text
Use sandbox metadata and get_graph_info to inspect {{GRAPH_PATH}}.
For large graphs, use bounded filters instead of requesting full payloads.
Explain components, flows, parameters, subgraphs, record formats, transforms,
partitioning, rejects, and unresolved questions.
```

## Validate

Command: `/abi:validate {{GRAPH_PATH}}`

Prompt:

```text
Use validate_graph on {{GRAPH_PATH}}.
Return the summary, warnings and errors grouped by graph and component, and the
recommended next action. Do not run the graph.
```

## Prepare Run

Command: `/abi:prepare-run {{GRAPH_PATH}}`

Prompt:

```text
Validate {{GRAPH_PATH}}, resolve important parameters, identify inputs and
outputs, and show the exact execution plan. Prove the target sandbox is not
production-like. Stop and request approval before execution.
```

## Change Planning

Prompt:

```text
For {{GRAPH_PATH}}, inspect the graph and retrieve the graph-edit instructions.
Identify the required components, functions, parameters, and validation checks.
Return a proposed write plan only. Do not call write or execution tools until I
approve the exact target and arguments.
```
