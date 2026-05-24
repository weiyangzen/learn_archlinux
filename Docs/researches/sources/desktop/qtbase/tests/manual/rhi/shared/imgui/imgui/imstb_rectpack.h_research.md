# Research: sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imstb_rectpack.h

Source group: `group-017310-f83c8579f2d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_tables.cpp`

- **Purpose:** Core Dear ImGui implementation for the modern table API (`BeginTable`/`EndTable`) plus legacy columns API compatibility.
- **Primary flow:** Frame lifecycle is stateful: init/acquire table state (`BeginTableEx`) -> deferred layout (`TableUpdateLayout` on first row/header) -> per-row/per-cell submission -> finalize rendering/metrics/settings (`EndTable`).
- **Key symbols/config:** `TableFixFlags`, `TableUpdateLayout`, `TableSetColumnWidth`, `TableUpdateBorders`, `TableDrawBorders`, `TableSortSpecsBuild`, `TableDrawContextMenu`, settings handlers (`TableSettingsHandler_*`), and constants like `TABLE_BORDER_SIZE`, draw-channel indices, resize hover delay.
- **State model:** Heavy use of `ImGuiTable`, `ImGuiTableColumn`, `ImGuiTableTempData`, per-instance table data, bitmasks for enabled/visible/request-output columns, and deferred requests (resize/reorder/hide) applied at frame start.
- **Rendering integration:** Uses `ImDrawListSplitter` channels for BG/FG/frozen/unfrozen segments, clip-rect rewrites for draw-call merging, and row/cell background layering via deferred paint in `TableEndRow`.
- **Persistence integration:** Serializes user-facing table state (width/order/sort/visibility/ref-scale) into ImGui `.ini` settings chunks; includes parser/writer and rebinding logic across table recreation.
- **Dependencies:** Tight coupling to `imgui_internal.h` internals (window DC, clipping, nav layer, settings registry, ID stack, draw-list command headers); not standalone.
- **Risks:** Very high complexity and temporal coupling; correctness depends on strict API sequencing and frame coherency. Hardcoded border assumptions and clip/channel optimizations are fragile when styling/behavior changes. Not thread-safe. Sort/visibility/reorder interactions can silently invalidate specs and need careful handling.
- **Study notes:** Top-of-file commentary is essential; it documents intended call graph and sizing rules that explain many non-obvious branches and assertions.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imstb_rectpack.h`

- **Purpose:** Header-only rectangle packer (Skyline algorithm) vendored for Dear ImGui, used to place rectangles into an atlas without rotation.
- **Public API:** `stbrp_init_target`, `stbrp_pack_rects`, `stbrp_setup_allow_out_of_mem`, `stbrp_setup_heuristic`; core structs `stbrp_context`, `stbrp_node`, `stbrp_rect`.
- **Important config/macros:** `STB_RECT_PACK_IMPLEMENTATION` controls implementation emission; `STBRP_SORT`/`STBRP_ASSERT` override `qsort`/`assert`; `STBRP_STATIC` changes linkage; `STBRP__MAXVAL` marks failed placements.
- **Algorithm details:** Sorts rects by height, packs via skyline search (`BL` or `BF` heuristic), then restores original order; packing result returned both per-rect (`was_packed`, `x/y`) and as all-packed boolean.
- **Dear ImGui deltas:** Marked inline with `[DEAR IMGUI]` comments; notable edits include exposing `STBRP__MAXVAL`, forcing large-rect mode in version notes, and a relaxed BF-path assert.
- **Dependencies:** C stdlib/assert only (unless overridden), no heap allocations inside algorithm; caller provides node storage and must keep it alive during packing calls.
- **Integration role:** Utility dependency typically used by ImGui atlas/font packing paths; in this repo it is a vendored third-party primitive under the ImGui subtree.
- **Risks:** Single-thread unsafe on shared rect array (function reorders input temporarily), quality sensitive to `num_nodes` and heuristic choice, can fail even when area seems sufficient due to skyline/local-optimum behavior and alignment quantization.
- **Study notes:** Read `stbrp_setup_allow_out_of_mem` carefully; its quantization-vs-failure tradeoff is the key operational behavior when packing large or fragmented sets.

