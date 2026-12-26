# aec-stack

`aec-stack` is a thin plugin for Cursor, Claude Code, and MCP-compatible AI assistants. It contains workflow skills and configuration only—all AEC/BIM quality assurance checks execute remotely on the **aec-stack engine** over Remote MCP (`before_issue_check`, `takeoff_check`, `engine_health`), and the agent presents the engine's verdict unchanged.

## Installation

Set your engine endpoint (ending in `/mcp`) and optional Team/Firm Pack API key in your environment:

```bash
export AEC_STACK_MCP_URL="https://YOUR-ENGINE-HOST/mcp"
export AEC_STACK_API_KEY="your-optional-api-key"
```

### Cursor

1. Install this plugin in Cursor (via `.cursor-plugin/plugin.json`) or copy [`mcp-config.example.json`](./mcp-config.example.json) to `.cursor/mcp.json`.
2. Ensure `AEC_STACK_MCP_URL` (and optional `AEC_STACK_API_KEY`) are exported in your environment.
3. Run `/setup-aec` in Cursor chat to verify connectivity via `engine_health`.

### Claude Code

1. Add this repository as a Claude Code plugin (reads `.claude-plugin/plugin.json` and `.mcp.json`).
2. Export `AEC_STACK_MCP_URL` and optional `AEC_STACK_API_KEY` in your shell before running `claude`.
3. Run `/setup-aec` to verify the Remote MCP connection with `engine_health`.

### Claude Desktop

1. Open **Settings -> Connectors** in Claude Desktop and add a **Remote MCP** connector.
2. Enter your engine URL (`https://YOUR-ENGINE-HOST/mcp`) and optional Team/Firm Pack bearer key.
3. Ask Claude to run `engine_health` to confirm the connection.

### ChatGPT

1. Open **Settings -> Connectors** in ChatGPT and add a custom **Remote MCP** server.
2. Provide your Remote MCP URL (`https://YOUR-ENGINE-HOST/mcp`) and optional bearer authentication key.
3. Call `engine_health` to confirm `before_issue_check` and `takeoff_check` are available.

## Commands & Principles

| Skill / Command | Purpose |
| --- | --- |
| `/aec-mode` | Intent router for AEC/BIM QA tasks; dispatches to the right workflow and enforces all 3 principles. |
| `/before-issue` | Pre-issue drawing, sheet naming, revision, parameter, and warning QA via `before_issue_check`. |
| `/takeoff-check` | Quantity takeoff, schedule, BOQ, and IFC quantity sanity check and category rollup via `takeoff_check`. |
| `/setup-aec` | Configure `AEC_STACK_MCP_URL` / `AEC_STACK_API_KEY` per client and verify via `engine_health`. |
| `principle-evidence-by-element-id` | Every finding must cite an explicit Element ID or sheet number from engine output. |
| `principle-exception-never-guess` | Missing or unclear data stays `EXCEPTION` as returned by the engine; never guess or upgrade to `PASS`. |
| `principle-preview-and-single-undo` | Preview edits before mutating live models in a single undoable transaction (Slice 1 is read-only). |

## Examples

- [Before-Issue Check Example](./examples/before_issue_example.md)
- [Takeoff Check Example](./examples/takeoff_check_example.md)

## Privacy

`aec-stack` only sends lightweight structured JSON payloads—such as sheet numbers, sheet names, parameter values, warning summaries, quantity rows, and Element IDs—to the Remote MCP engine. Your raw authoring models (`.rvt`, `.ifc`, `.dwg`) are **never** uploaded.

## Need your firm's own standards? Firm Pack waitlist

Want custom sheet naming conventions, discipline-specific parameter rules, and firm-wide QA packs enforced automatically on the hosted engine?

The Firm Pack waitlist link will be published with the public launch. Until then, open an issue in this repository titled "Firm Pack waitlist".

## License

This thin plugin wrapper is licensed under the [MIT License](./LICENSE).
