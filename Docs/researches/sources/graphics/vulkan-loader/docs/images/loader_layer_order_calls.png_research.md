# Research: sources/graphics/vulkan-loader/docs/images/loader_layer_order_calls.png

Source group: `group-021908-92ff47283ec7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-loader/docs/images/loader_layer_order.png`

**Purpose**
- Raster diagram used in Vulkan loader docs to explain **implicit vs explicit layer concepts**.
- Embedded in `LoaderApplicationInterface.md` at the “Implicit vs Explicit Layers” section (`line 386`).

**Important symbols/configuration**
- PNG, RGBA, non-interlaced.
- Resolution: `1122 x 465`.
- Size: `97,431 bytes`.
- SHA-256: `e3cffa620a1ef576057777727798db2e3738ff77a116c02a3a24de22f6fb8fb6`.
- Has `Software=www.inkscape.org` metadata, indicating Inkscape export.
- Source vector exists: `docs/images/svgs/loader_layer_order.svg`.

**Dependencies**
- Consumed by Markdown renderer in docs build/view path.
- Semantically coupled to nearby text describing:
  - explicit layers enabled by app,
  - implicit layers auto-enabled with env-var disable requirements.

**Integration role**
- Visual anchor for conceptual distinction before environment-variable and discovery details.
- Supports reader understanding of loader behavior without code/API samples.

**Risks**
- Diagram drift risk: image may become stale if layer semantics text changes.
- Accessibility risk: PNG likely lacks machine-readable text/alt-depth beyond caption.
- Sync risk between PNG and SVG if only one gets updated.

**Study notes**
- If modifying layer-order behavior docs, verify this image and its SVG source together.
- Treat SVG as authoritative edit source; regenerate PNG to keep docs consistent.

---

### FILE: `sources/graphics/vulkan-loader/docs/images/loader_layer_order_calls.png`

**Purpose**
- Raster diagram documenting **overall loader layer call ordering**.
- Embedded in `LoaderApplicationInterface.md` at “Overall Layer Ordering” (`line 562`).

**Important symbols/configuration**
- PNG, RGBA, non-interlaced.
- Resolution: `1437 x 277`.
- Size: `92,065 bytes`.
- SHA-256: `b5bc2dae37785fedcf9d0ef0e16bdb1ce52ffb21638e4ff62144fcac487ce262`.
- Inkscape-generated metadata present.
- Source vector exists: `docs/images/svgs/loader_layer_order_calls.svg`.

**Dependencies**
- Bound to text immediately above/below describing ordering semantics:
  - top-most layer closest to application,
  - env-var layers above app-specified layers,
  - duplicate removal by loader.

**Integration role**
- Canonical visual for call-chain precedence and stacking order.
- Bridges abstract ordering rules to concrete mental model used in debugging/troubleshooting.

**Risks**
- High correctness sensitivity: any ordering rule changes can invalidate diagram quickly.
- Readability risk at smaller render widths due to wide aspect ratio (`1437x277`).
- Same PNG/SVG divergence risk as above.

**Study notes**
- When auditing loader behavior regressions, cross-check this figure against:
  - env-var layer precedence text (`lines 538–543`),
  - ordering definition (`lines 532–535`).
- Prefer editing SVG first, then re-export PNG to avoid format drift.

