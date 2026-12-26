---
name: principle-preview-and-single-undo
description: Never mutate a live BIM model without previewing proposed edits first and wrapping writes in one undoable transaction; Slice 1 is strictly read-only.
---

# Principle: Preview and Single Undo

Never modify a live BIM model without first displaying a complete preview of proposed changes and grouping approved edits into a single undoable transaction.
All Slice 1 `aec-stack` skills (`/before-issue`, `/takeoff-check`, `/setup-aec`) are strictly read-only quality checks and must never write back to an authoring model or file.
