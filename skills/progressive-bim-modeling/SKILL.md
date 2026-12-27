---
name: progressive-bim-modeling
description: Guide progressive, staged Revit BIM and facade/family modeling from reference images with strict file-size budgets, wall-section joint verification, and zero-faking guardrails.
---

# Progressive BIM & Facade Modeling (`/progressive-bim-modeling`)

Use this skill when modeling complex architectural facades, repeating Revit families, curtain walls, or structural assemblies from reference images or sketches.

## Core Rule: Build Progressively, Never One-Shot

Always break complex modeling into verified stages instead of generating a fully detailed model in one pass.

### Stage 0 — Preparation (Before Modeling)
1. Gather reference images from multiple angles.
2. Sketch or confirm **wall sections** and real construction assembly (how cladding, glazing, and substructure meet) before creating geometry.
3. Decompose the design into repeating modular units.

### Stage 1 — Massing & Modular Families First (No Fine Details)
- Build each repeating unit as a separate, clean **Generic Model** family (level-based where appropriate, e.g., `FM_<ModuleName>`).
- Keep geometry lightweight and strictly focused on overall form and proportion first.

### Stage 2 — Assemble & Verify Overall Form
- Place the modular families in their project coordinates and verify the assembled massing against the references before adding detail.

### Stage 3 — Base & Lower Structure
- Model the podium, base, and grounding geometry so vertical datums and transitions are locked.

### Stage 4 — Cladding & Joint Resolution (Against Wall Sections)
- Resolve material intersections (such as tilted-to-flat stone or panel joints) directly against the wall-section sketches so joints close cleanly and are structurally constructible.
- Do not blindly overlay generic walls on top of modular families when joint geometry conflicts.

### Stage 5 — Glazing & Openings
- Model windows and glazed zones using native **Curtain Walls** aligned to the verified structural/module grid.

### Stage 6 — Supporting Steel & Fixing Substructure
- Add secondary steel framing, brackets, and stone/cladding support clips last, coordinated with the verified joints.

## Hard Guardrails

- **Strict file-size budgets:** Keep each individual facade/component family **`RFA <= 1 MB`** and the final host model **`RVT <= 15 MB`**.
- **Never fake a result:** If a Revit/MCP modeling tool is missing, unsupported, or fails, **stop immediately and report the exact failure** — never fabricate geometry, substitute fake placeholders, or claim success.
- **Enforce core principles:** Follow `principle-exception-never-guess` and `principle-preview-and-single-undo` before any live model write.
