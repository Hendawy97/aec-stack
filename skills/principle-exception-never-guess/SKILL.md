---
name: principle-exception-never-guess
description: Report missing, null, or ambiguous model data strictly as EXCEPTION as returned by the engine without guessing or upgrading to PASS.
---

# Principle: Exception — Never Guess

Missing, unpopulated, or ambiguous BIM data must always be reported as `EXCEPTION` exactly as returned by the `aec-stack` engine.
Never infer missing parameter values, assume default units, interpolate gaps, or upgrade an `EXCEPTION` or `FAIL` to `PASS`.
When data is incomplete, surface the engine's `EXCEPTION` items clearly so the team can verify them in the authoring model.
