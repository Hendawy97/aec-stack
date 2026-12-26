---
name: setup-aec
description: Connect Claude, Cursor, or ChatGPT to the hosted AEC Stack engine in three simple steps, with no API key, and confirm it works with engine_health.
---

# Set up AEC Stack (`/setup-aec`)

Help the user connect their AI app to AEC Stack. Use plain language and short steps. Most users are architects, not developers.

**Engine address:** `https://aec-stack-engine.vercel.app/mcp`

The free version needs **no API key**. Do not ask the user for a key, a terminal, or any installation.

## Three steps, by app

### Claude Desktop / claude.ai / Cowork
1. Open **Settings**, then **Connectors**.
2. Click **Add custom connector**.
3. Paste `https://aec-stack-engine.vercel.app/mcp` and save.

### Cursor
1. If AEC Stack is listed in the Cursor Marketplace, click **Install**. Otherwise open **Cursor Settings**, then **MCP**.
2. Add a new server and paste `https://aec-stack-engine.vercel.app/mcp`.
3. Save.

### Claude Code
1. Run `claude plugin marketplace add Hendawy97/aec-stack`.
2. Install the `aec-stack` plugin from that marketplace.
3. Start Claude Code again if the plugin is not loaded yet.

### ChatGPT
1. Open **Settings**, then **Connectors**.
2. Add a custom MCP connector.
3. Paste `https://aec-stack-engine.vercel.app/mcp` and save.

## Confirm it works

1. Call the `engine_health` tool.
2. Show the user the result as returned. It works when `status` is `ok`.
3. If it fails, check that the address ends in `/mcp` and is spelled exactly as above, then restart the app and try again.

If the user has a Team or Firm Pack key, it can be added as a bearer token in the app's connector settings. Never print, repeat, or save that key in chat, logs, or files.
