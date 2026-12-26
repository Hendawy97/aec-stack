# Privacy Policy — aec-stack

**Effective date:** December 26, 2026  
**Publisher:** Hendoo (`graduser2020@gmail.com`)

## What data is processed
When you invoke an `aec-stack` tool (such as `before_issue_check` or `takeoff_check`), the CSV/JSON schedule text you send in that request is transmitted over HTTPS to the hosted MCP endpoint (`https://aec-stack-engine.vercel.app/mcp`) solely to run deterministic QA checks and return the PASS/FAIL report.

## Data retention
- `aec-stack-engine` processes requests statelessly in memory and does not store, archive, or train models on your Revit schedules or project data.
- Standard infrastructure access logs (HTTP status, timestamp, and endpoint path) may be retained temporarily by our hosting provider (Vercel) for reliability and abuse prevention.

## Authentication & third-party sharing
- Free-tier tools require no account, personal information, or API key.
- We do not sell, rent, or share submitted schedule data with third parties.

## Contact
For privacy questions or security reports, email **graduser2020@gmail.com** or open an issue at https://github.com/Hendawy97/aec-stack/issues.
