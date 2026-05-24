## `sources/graphics/mesa/src/imgui/imgui_widgets.cpp` (chunk `f2f983bb70fc-00002-of-00003`)

### Purpose
This chunk is the core of Dear ImGui widget behavior/state management for:
- `InputText` post-edit handling + rendering
- color editing/picking (`ColorEdit*`, `ColorPicker*`, `ColorButton`)
- tree/select/list multi-selection systems
- list boxes, simple plots, menu bars/menus/menu items
- tab bar layout/scroll/reorder internals (partial; chunk ends mid-function)

It combines input processing, persistent UI state, and immediate rendering in one frame-driven path.

### Important Symbols / Configuration
- Global context/state: `ImGuiContext& g = *GImGui`
- Text editing: `ImGuiInputTextState`, `stb_textedit_*`, `ImGuiInputTextFlags_*`
- Color tools: `ImGuiColorEditFlags_*`, `g.ColorEditOptions`, hue/sat preservation (`ColorEditRestoreH/HS`)
- Tree widgets: `TreeNodeBehavior`, `TreeNodeUpdateNextOpen`, `ImGuiTreeNodeFlags_*`, storage via `StateStorage`
- Selection systems:
  - `Selectable` + `ImGuiSelectableFlags_*`
  - typing select (`GetTypingSelectRequest`, `TypingSelectFind*`)
  - box select (`BeginBoxSelect/EndBoxSelect`)
  - multi-select (`BeginMultiSelect/EndMultiSelect`, `ImGuiSelectionRequest`)
- Selection storage helpers: `ImGuiSelectionBasicStorage`, `ImGuiSelectionExternalStorage`
- Menus: `BeginMenuBar`, `BeginMenuEx`, `MenuItemEx`
- Tabs: `ImGuiTabBar`, `TabBarLayout`, `TabBarScrollToTab`, reorder/scroll button logic
- Heavy reliance on style/config fields (`g.Style`, `g.IO`) and item/nav metadata (`g.LastItemData`, `g.Nav*`, `g.ActiveId`)

### Dependencies
- Internal ImGui subsystems: window/item lifecycle (`ItemAdd`, `ItemSize`, `ButtonBehavior`), nav/focus, popup stack, tables, logging, draw lists.
- External text edit backend: stb textedit (`ImStb::*`, undo state).
- Utility/math/string helpers: UTF-8 conversion/counting, clamp/lerp/geometry functions.
- Rendering path: `ImDrawList` primitives and font rendering.

### Integration Role
This file is the behavior glue layer between:
1. per-frame input (`g.IO`, key/mouse/nav),
2. persistent widget state (text buffers, selected/open IDs, multi-select state, tab ordering),
3. draw submission (`DrawList`) and final user-buffer writeback.

For engine integration (Mesa using Dear ImGui), this chunk is where interactive widget semantics are enforced, not just drawn.

### Risks / Fragility
- High state coupling: many branches depend on `ActiveId`, popup/nav state, and flag combinations.
- Callback invariants are strict (buffer pointer/size/UTF-8 assumptions); misuse can desync undo/cursor logic.
- Text-path edge cases:
  - single-line render capped (~2M chars), but multiline pathological long lines can still be problematic (explicit comment).
  - clipboard filtering and UTF-8 handling are correct-path dependent.
- Multi-select/box-select complexity: easy to regress with clipping/tables/focus-scope interactions.
- Tree/tab/menu behavior depends on subtle timing/order (Begin/End pairing, ID stack correctness, per-frame layout).
- Chunk ends mid-tab scrolling button logic, so full tab interaction flow is incomplete here.

### Study Notes
- Read this as subsystem blocks, not linearly:
  1. `InputText` finalize/apply/callback/render.
  2. Color edit/picker conversion + popup/options flow.
  3. Tree/selectable and selection frameworks (typing/box/multi).
  4. Container widgets (`ListBox`) and legacy plotting.
  5. Menus and tab bar internals.
- Track “state transitions” (`selected/open/active/visible`) more than draw calls.
- For debugging behavior, focus on request structs (`ImGuiSelectionRequest`, typing request) and storage fields (`RangeSrcItem`, `SelectedTabId`, etc.).
