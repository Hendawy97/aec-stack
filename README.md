# AEC Stack

AEC Stack checks your drawings before you issue them and checks your quantity takeoffs. It works inside the AI assistant you already use: Claude, Cursor, or ChatGPT. The checks run on the hosted AEC Stack engine, and your assistant shows you the result exactly as the engine returned it.

**Your engine address:** `https://aec-stack-engine.vercel.app/mcp`

The free version needs no account, no API key, and no installation of Python.

## Setup (pick your app)

### Claude Desktop / claude.ai / Cowork

1. Open **Settings**, then **Connectors**.
2. Click **Add custom connector**.
3. Paste `https://aec-stack-engine.vercel.app/mcp` and save. Then ask: "Check engine health".

### Cursor

1. Once AEC Stack is listed in the Cursor Marketplace, click **Install**. Until then, open **Cursor Settings**, then **MCP**.
2. Add a new server and paste `https://aec-stack-engine.vercel.app/mcp`.
3. Save, and ask: "Check engine health".

### Claude Code

1. Run `claude plugin marketplace add Hendawy97/aec-stack`.
2. Install the `aec-stack` plugin from that marketplace.
3. Ask: "Check engine health".

### ChatGPT

1. Open **Settings**, then **Connectors** (turn on developer mode if asked).
2. Add a custom MCP connector.
3. Paste `https://aec-stack-engine.vercel.app/mcp` and save. Then ask: "Check engine health".

If the health check says `status: ok`, you are ready.

## What you can ask

| Command | What it does |
| --- | --- |
| `/aec-mode` | Send your request to the right check. |
| `/before-issue` | Check sheets before issue: sheet numbers, names, revisions, parameters, and model warnings. |
| `/takeoff-check` | Check quantity takeoffs, schedules, and BOQs for mistakes and totals. |
| `/setup-aec` | Help connect your app and confirm it works. |

Three safety rules always apply:

- Every finding names the element ID or sheet number it came from.
- Missing or unclear data is reported as an exception, never guessed or marked as passed.
- Changes to a live model are previewed first and can be undone in one step. This version only reads and reports.

## Examples

- [Before-issue check example](./examples/before_issue_example.md)
- [Takeoff check example](./examples/takeoff_check_example.md)

## Privacy

AEC Stack sends only small pieces of structured information to the engine, such as sheet numbers, sheet names, parameter values, warning summaries, quantity rows, and element IDs. Your model files (`.rvt`, `.ifc`, `.dwg`) are **never** uploaded.

## Need your firm's own standards? Firm Pack waitlist

Want your own sheet naming rules, discipline parameters, and firm-wide checks?

The Firm Pack waitlist link will be published with the public launch. Until then, open an issue in this repository titled "Firm Pack waitlist".

## License

GNU Affero General Public License v3.0 (`AGPL-3.0-only`). See [LICENSE](./LICENSE). The hosted checking engine (`aec-stack-engine`) is proprietary and All Rights Reserved.
