---
name: principle-evidence-by-element-id
description: Require every reported AEC/BIM QA finding to cite an explicit Element ID or sheet number from the engine output.
---

# Principle: Evidence by Element ID

Every QA finding presented to the user must cite the exact Element ID or sheet number returned by the `aec-stack` engine.
Never report a generalized claim or finding without concrete element-level or sheet-level evidence from the engine response.
If an observation lacks an Element ID or sheet number in the engine output, do not invent one or state a finding unsupported by engine evidence.
