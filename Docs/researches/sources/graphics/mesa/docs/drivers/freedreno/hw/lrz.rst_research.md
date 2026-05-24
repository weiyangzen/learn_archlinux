# Research: sources/graphics/mesa/docs/drivers/freedreno/hw/lrz.rst

Source group: `group-020591-7fb21b5832d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/docs/drivers/freedreno/hw/lrz.rst`

### Purpose
Documents Freedreno’s understanding of Adreno Low Resolution Z (LRZ): a coarse depth-rejection mechanism (similar to depth prepass behavior) that enables early rejection and improves binning/render performance while remaining draw-order independent.

### Important Symbols / Configuration
- `GRAS_LRZ_CNTL`
  - Core LRZ control register.
  - Tracks/compares direction state (`DIR`) and gates LRZ enable/disable.
  - `FC_ENABLE` toggles LRZ fast-clear metadata behavior.
- `GRAS_LRZ_DEPTH_VIEW`
  - Encodes depth view parameters; compared to stored metadata to validate LRZ reuse across render passes (layer/mip consistency).
- `LRZ_FEEDBACK_ZMODE_MASK`
  - Enables rendering-pass LRZ feedback for depth-writing draws that could not contribute during binning (e.g., fragment `discard` cases).
- Events/ops:
  - `LRZ_FLIP_BUFFER` (A7XX): flips concurrent binning/render LRZ buffer usage.
  - `LRZ_FLUSH`: flush+invalidate LRZ caches.
  - `LRZ_CLEAR`: clears LRZ cache contents; requires later `LRZ_FLUSH` for visibility.
- Precision/format:
  - LRZ uses `Z16_UNORM` regardless of full-res depth format.

### Dependencies and Generation-Specific Behavior
- Pre-a650 (pre-gen3): LRZ direction tracked on CPU only; direction changes invalidate LRZ for rest of render pass; weak secondary-CMDB and cross-renderpass reuse support.
- A650+ (gen3+): GPU-side direction/depth-view tracking allows safer reuse logic.
- A7XX:
  - Bidirectional LRZ (separate buffers per direction) to avoid disabling on direction changes.
  - Additional duplicated LRZ sets for concurrent binning vs rendering, switchable via `LRZ_FLIP_BUFFER`.
  - Fast-clear supports exact clear value metadata (not only conservative 0.0/1.0 behavior).

### Integration Role
- Sits at depth-test/per-tile optimization boundary between binning and rendering passes.
- Influences command emission strategy around depth compare mode, renderpass transitions, depth view changes, sysmem paths, and cache/event sequencing.
- Interacts with shader behavior (`discard`) through LRZ feedback path to recover optimization opportunities later in pass.

### Risks / Pitfalls
- Late-Z-required draws cannot use LRZ.
- Direction incompatibility can silently disable LRZ if compare direction changes (notably older gens).
- Reusing LRZ across mismatched depth views (layer/mip) is invalid; guarded by depth-view comparison on newer gens.
- Fast-clear metadata/cache ordering errors (`LRZ_CLEAR` without `LRZ_FLUSH`) can cause stale state.
- Precision mismatch (`Z16_UNORM` LRZ vs `Z32_*` depth) may create edge-case comparison sensitivity, though doc notes hardware “slack” mitigates expected failures.

### Study Notes
- Treat this doc as reverse-engineering guidance, not formal spec.
- Key mental model: LRZ validity depends on direction coherence + depth-view coherence + correct cache/event lifecycle.
- For implementation/debugging, trace:
  - when `GRAS_LRZ_CNTL` is emitted,
  - depth compare transitions,
  - fast-clear enable/clear/flush order,
  - feedback mask usage for discard-heavy passes,
  - A7XX buffer flip timing in concurrent BV/BR flows.

