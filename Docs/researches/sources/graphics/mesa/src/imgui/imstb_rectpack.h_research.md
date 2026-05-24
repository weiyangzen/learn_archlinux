# Research: sources/graphics/mesa/src/imgui/imstb_rectpack.h

Source group: `group-021459-b681790e72b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imgui/imstb_rectpack.h`

- **Purpose:** Header+implementation for rectangle atlas packing (Skyline algorithm) used by Dear ImGui to place many small rects (typically glyph/texture subregions) into a fixed target area.
- **Important symbols/config:**
- `stbrp_context`, `stbrp_node`, `stbrp_rect` are core data structures.
- `stbrp_init_target()` initializes packing state with caller-provided node storage.
- `stbrp_pack_rects()` sorts input rects, packs them, then restores original order; outputs `x/y/was_packed`.
- `stbrp_setup_allow_out_of_mem()` toggles quantized alignment vs potentially better-but-failable packing.
- `stbrp_setup_heuristic()` selects `Skyline_BL_sortHeight` or `Skyline_BF_sortHeight`.
- `STBRP_SORT`, `STBRP_ASSERT` are override hooks; default to `qsort`/`assert`.
- `STBRP__MAXVAL` is public sentinel for failed placement.
- **Dear ImGui-specific modification:** Relaxed/assertion behavior in BF tie-break path (`stbrp__skyline_find_best_pos`) marked `[DEAR IMGUI]`, likely to avoid false assertion in valid tie scenarios.
- **Dependencies:** C runtime only (`stdlib.h`, `assert.h` by default). No heap allocation; caller owns node buffer lifetime.
- **Integration role:** Low-level utility embedded in ImGui vendored sources; likely used by font atlas building and any internal atlas packing path.
- **Risks/edge cases:**
- `stbrp_pack_rects()` mutates/reorders rect array during execution; not thread-safe for concurrent readers.
- Under-provisioned `num_nodes` can degrade packing via width quantization unless OOM mode enabled.
- Repeated incremental packing can produce worse density than one-shot full batch.
- Fails hard on some invalid heuristic/init combinations via asserts in debug-oriented flows.
- **Study notes:**
- Read `stbrp__skyline_find_min_y` and `stbrp__skyline_pack_rectangle` together to understand waste metric + skyline list surgery.
- Track invariant checks in `_DEBUG` block (`count == num_nodes + 2`) to understand free/active list correctness.

## `sources/graphics/mesa/src/imgui/imstb_textedit.h`

- **Purpose:** Dear ImGui-vendored `stb_textedit` core for cursor movement, selection, insertion/deletion, and undo/redo in multiline/single-line text widgets.
- **Important symbols/config:**
- Public state: `STB_TexteditState` (cursor, selection, insert mode, per-page row count, undo state).
- Layout contract: `StbTexteditRow` + required macros (`STB_TEXTEDIT_LAYOUTROW`, `GETWIDTH`, `GETCHAR`, etc.).
- Edit ops: `stb_textedit_click`, `drag`, `key`, `text`, `cut`, `paste`, `initialize_state`.
- Undo engine: `StbUndoState`, `StbUndoRecord`, plus `stb_text_undo`/`stb_text_redo`.
- Capacity knobs: `IMSTB_TEXTEDIT_UNDOSTATECOUNT`, `IMSTB_TEXTEDIT_UNDOCHARCOUNT`, chartype/position typedef macros.
- **Dear ImGui-specific modifications:**
- Namespace shift from `STB_TEXTEDIT_*` to `IMSTB_TEXTEDIT_*` for external-facing macros.
- UTF-8 navigation support via `IMSTB_TEXTEDIT_GETPREVCHARINDEX` / `GETNEXTCHARINDEX`.
- `STB_TEXTEDIT_INSERTCHARS` now returns inserted count (partial insert support).
- Fixes for redo discard memmove safety checks and last-line/wrap cursor positioning.
- Added `stb_textedit_text()` API path for direct text input (needed for UTF-8 multi-byte text).
- ImGui coupling fields/usages such as `str->LastMoveDirectionLR`, `ImGuiDir_Left/Right`, `ImS8`, `IM_ASSERT`.
- **Dependencies:** `memmove` (overrideable), optional `string.h`; relies heavily on host-provided macro interface and ImGui-side string wrapper contract.
- **Integration role:** Core editing engine behind ImGui text inputs; this file is algorithmic logic while host code supplies text storage, layout, glyph advance widths, and key mapping.
- **Risks/edge cases:**
- Macro contract is strict; wrong `GETNEXTCHARINDEX`/`GETWIDTH` behavior breaks cursor movement and selection in UTF-8/wrapped lines.
- Undo/redo buffers are fixed-size; large edits silently reduce undo fidelity or discard history.
- Paste failure can still delete prior selection (undo needed to recover).
- Non-circular undo storage and frequent memmoves may be costly for large documents.
- **Study notes:**
- Follow flow `stb_textedit_key -> movement/edit helpers -> undo record creation` to understand behavioral guarantees.
- For UTF-8 correctness, focus on all loops that advance by `GETNEXTCHARINDEX` delta rather than `+1`.
- The `[DEAR IMGUI]` markers identify divergence points worth regression-testing when rebasing upstream stb.

