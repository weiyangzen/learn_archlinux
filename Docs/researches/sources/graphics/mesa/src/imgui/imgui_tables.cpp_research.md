# Research: sources/graphics/mesa/src/imgui/imgui_tables.cpp

Source group: `group-021458-ca8adefe05a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imgui/imgui_tables.cpp`

### Purpose
Implements Dear ImGui’s full table system (public API + internal engine) and legacy columns API.  
Core responsibilities in this file are table lifecycle (`BeginTable`/`EndTable`), layout/width solving, clipping, drawing channels, sorting metadata, header interactions, context menus, `.ini` persistence, and table GC/debug tooling.

### Important symbols and configuration
- **Core entry points:** `BeginTable()`, `BeginTableEx()`, `EndTable()`, `TableNextRow()`, `TableNextColumn()`, `TableSetupColumn()`, `TableSetupScrollFreeze()`, `TableGetSortSpecs()`.
- **Layout engine:** `TableUpdateLayout()` is the central pass that resolves enabled columns, auto-fit, fixed/stretch widths, visibility masks, clip rects, and draw channels.
- **Width management:** `TableSetColumnWidth()`, `TableGetColumnWidthAuto()`, `TableCalcMaxColumnWidth()`, `TableUpdateColumnsWeightFromWidth()`.
- **Interaction/state:** `TableUpdateBorders()` (resize hit-testing), `TableSetColumnDisplayOrder()`/`TableQueueSetColumnDisplayOrder()`, sorting helpers (`TableSortSpecsSanitize()`, `TableSortSpecsBuild()`).
- **Rendering channel constants:** `TABLE_DRAW_CHANNEL_BG0`, `TABLE_DRAW_CHANNEL_BG2_FROZEN`, `TABLE_DRAW_CHANNEL_NOCLIP`.
- **Hardcoded metrics:** `TABLE_BORDER_SIZE`, `TABLE_RESIZE_SEPARATOR_HALF_THICKNESS`, `TABLE_RESIZE_SEPARATOR_FEEDBACK_TIMER`.
- **Persistence:** `TableSaveSettings()` / `TableLoadSettings()` and settings handler callbacks (`TableSettingsHandler_*`) serialize table state into ImGui `.ini`.
- **Legacy path:** `BeginColumns()/NextColumn()/EndColumns()` and related helpers remain for backward compatibility.

### Dependencies
- Internal ImGui runtime types and globals: `ImGuiContext`, `ImGuiWindow`, `ImDrawListSplitter`, `ImBitArray`, settings chunk streams, ID stack/navigation/input state.
- Requires `imgui.h` + `imgui_internal.h`; tightly coupled to frame lifecycle and current window/DC internals.
- Uses style/font/IO values (`g.Style`, `g.FontSize`, `g.IO`) and low-level draw list channel/clip manipulation.

### Integration role
- This file is the implementation backbone for all table widgets in ImGui.  
- It translates user-declared table/column flags into per-frame render/layout behavior and interaction state.
- It bridges public API usage to persistence and replay across frames (resizing, reorder, hide/show, sort state).
- It also handles synchronization constraints for frozen rows/columns, scroll child windows, and multi-instance same-ID tables.

### Risks and fragile areas
- **High state complexity:** many frame-to-frame mutable fields (`AutoFitQueue`, resize/reorder pending requests, instance state) can regress subtly.
- **Order-sensitive API:** many operations require calls before layout lock; misuse can silently degrade behavior.
- **Float/rounding sensitivity:** width distribution and remainder handling can cause off-by-one visual drift.
- **Clipping/channel merge complexity:** `TableMergeDrawChannels()` is intricate; small changes can break draw-call merging or clipping correctness.
- **Mixed sizing policies:** fixed/stretch + scrolling combinations have special-case rules and known UX tradeoffs.
- **Persistence mismatch risk:** column count changes or stale settings require sanitization/repair paths.
- **Documented technical debt:** many `FIXME-TABLE` notes indicate known constraints (border rendering model, first-frame auto-fit behavior, clipping limitations).

### Study notes
- Best reading order for understanding behavior:
1. Top-of-file call-flow commentary.
2. `BeginTableEx()` setup path.
3. `TableUpdateLayout()` (main solver).
4. Row/cell flow: `TableNextRow()` → `TableBeginCell()` → `TableEndCell()` → `TableEndRow()`.
5. `EndTable()` finalization, draw merge, scroll extent updates.
6. Sorting/header/context-menu blocks.
7. Settings load/save and handlers.
- Keep in mind: tables are solved lazily (first row/header triggers full layout), and many public helpers are thin wrappers over this deferred internal state machine.

