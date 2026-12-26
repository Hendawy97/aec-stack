---
name: setup-aec
description: Configure AEC_STACK_MCP_URL and optional AEC_STACK_API_KEY across Cursor, Claude Code, Claude Desktop, and ChatGPT, and verify with engine_health.
---

# Setup AEC Stack (`/setup-aec`)

Guide the user through connecting their AI client to the `aec-stack` Remote MCP engine and verifying connectivity.

## Required Environment Variables

- `AEC_STACK_MCP_URL` *(required)*: Full Remote MCP endpoint URL of your `aec-stack` engine server ending in `/mcp` (for example, `https://YOUR-ENGINE-HOST/mcp`).
- `AEC_STACK_API_KEY` *(optional)*: Bearer API key for Team or Firm Pack rule access. Leave unset or empty for standard public tier servers that do not require a key.

**Security rule**: Never print, echo, or repeat the value of `AEC_STACK_API_KEY` back in chat, logs, or files.

## Client Configuration

### 1. Cursor
Add the server to `.cursor/mcp.json` (project or global `~/.cursor/mcp.json`) using environment variable expansion (see `mcp-config.example.json`):

```json
{
  "mcpServers": {
    "aec-stack": {
      "type": "http",
      "url": "${AEC_STACK_MCP_URL}",
      "headers": {
        "Authorization": "Bearer ${AEC_STACK_API_KEY}"
      }
    }
  }
}
```

Export `AEC_STACK_MCP_URL` (and optional `AEC_STACK_API_KEY`) in your shell environment before launching Cursor.

### 2. Claude Code
Install or enable the `aec-stack` plugin (which includes `.mcp.json`), or add the `aec-stack` entry to your project `.mcp.json`. Export `AEC_STACK_MCP_URL` and optional `AEC_STACK_API_KEY` in your terminal prior to starting `claude`.

### 3. Claude Desktop
Open **Settings -> Connectors** (or **Integrations**), choose **Add Remote MCP Connector**, and enter your Remote MCP URL ending in `/mcp` (plus your Team/Firm Pack authorization token if applicable).

### 4. ChatGPT
Open **Settings -> Connectors / Custom MCP**, add a new Remote MCP connector pointing to your `AEC_STACK_MCP_URL` (ending in `/mcp`), and configure bearer authentication if using a Team/Firm Pack key.

## Verify Connection

1. Call the Remote MCP tool `engine_health`.
2. Report the returned engine health status, version, and active tier/pack metadata unchanged.
3. If `engine_health` fails or is not registered, double-check that `AEC_STACK_MCP_URL` ends with `/mcp`, that the client was restarted after setting environment variables, and never display the user's secret key.
