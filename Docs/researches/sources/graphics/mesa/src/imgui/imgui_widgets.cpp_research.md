# Research: sources/graphics/mesa/src/imgui/imgui_widgets.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/imgui/imgui_widgets.cpp`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/imgui/imgui_widgets.cpp/chunk-f2f983bb70fc-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/imgui/imgui_widgets.cpp/chunk-f2f983bb70fc-00002-of-00003_research.md` |
| 3 | 524288-549443 | `Docs/researches/chunks/sources/graphics/mesa/src/imgui/imgui_widgets.cpp/chunk-f2f983bb70fc-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f2f983bb70fc-00001-of-00003`

## CHUNK Notes — `sources/graphics/mesa/src/imgui/imgui_widgets.cpp` (bytes `0-262144`)

**Scope in this chunk**
- File prologue, warning pragmas, widget/global constants, type min/max constants.
- Major widget implementations from text/button/layout/combo through drag/slider/input scalar APIs.
- Large portion of `InputTextEx()` and full stb_textedit integration glue; chunk ends mid input-edit command handling.

**Purpose**
- Central implementation file for Dear ImGui widget behavior and rendering.
- Defines both public APIs (`Text`, `Button`, `Checkbox`, `Combo`, `Drag*`, `Slider*`, `Input*`, `InputText*`) and key internal mechanics (`ButtonBehavior`, scalar formatting/parsing/clamping, text editor state machine).
- Serves as the interaction bridge between low-level input state (`ImGuiContext`, IO/Nav/ActiveId) and rendered widget visuals.

**Important symbols and configuration**
- Interaction tuning constants:
  - `DRAGDROP_HOLD_TO_OPEN_TIMER` (drag-hold activation timing).
  - `DRAG_MOUSE_THRESHOLD_FACTOR` (drag sensitivity vs global mouse threshold).
- Typed min/max constants (`IM_S8_MIN`, `IM_U64_MAX`, etc.) used by generic scalar codepaths.
- Extensive flag-driven behavior:
  - `ImGuiButtonFlags_*` controls press semantics (`PressedOnClickRelease`, `PressedOnRelease`, repeat, double-click, drag-drop hold, etc.).
  - `ImGuiItemFlags_*` influences overlap, focus, disabled/read-only, multiselect.
  - `ImGuiSliderFlags_*` controls clamp/log/wrap/rounding/input behavior.
  - `ImGuiInputTextFlags_*` controls multiline, filtering, callbacks, undo/redo, wrapping, password, read-only, etc.
- Compile/runtime compatibility notes embedded in code:
  - Obsolete API adapters (`Image(...)`, old `Combo` forms, old `ImageButton` remarks).
  - Multiple `FIXME` comments mark known API/design debt and behavioral inconsistencies.

**Key internal mechanics covered**
- `TextEx()` has optimized long-text coarse clipping path to avoid full width calculation/render for huge multiline blocks.
- `ButtonBehavior()` is the core state machine for mouse/nav/gamepad activation, hold, repeat, focus, key ownership, and drag-drop interaction.
- Combo pipeline:
  - `BeginCombo` opens popup and renders frame/preview.
  - `BeginComboPopup` applies popup sizing/position strategy and recycles popup windows by depth.
  - `BeginComboPreview`/`EndComboPreview` provide custom preview drawing area.
- Scalar data helpers:
  - `DataTypeGetInfo`, `DataTypeFormatString`, `DataTypeApplyOp`, `DataTypeApplyFromText`, `DataTypeCompare`, `DataTypeClamp`.
  - Parsing sanitizers (`ImParseFormat...`) normalize printf/scanf formats and precision handling.
- Drag/slider core templates:
  - `DragBehaviorT` and `SliderBehaviorT` provide shared behavior across numeric types.
  - Parametric transforms `ScaleRatioFromValueT` / `ScaleValueFromRatioT` implement linear/logarithmic mapping, including zero-crossing handling.
- Text editing subsystem:
  - Wraps `imstb_textedit.h` with UTF-8 aware adapters and word/line movement logic.
  - `ImGuiInputTextState` lifecycle/undo integration and callback mutation helpers (`InsertChars`, `DeleteChars`).
  - `InputTextEx()` orchestrates activation, focus, hover, child-window multiline mode, mouse/nav/text events, selection, clipboard, undo/redo, and temporary input mode.

**Dependencies**
- Direct includes: `imgui.h`, `imgui_internal.h`, `<stdint.h>`.
- Heavily depends on internal context/state and rendering primitives:
  - `ImGuiContext`, `ImGuiWindow`, `ImDrawList`, `ImGuiIO`, `ImGuiStyle`.
  - Internal helpers like `ItemAdd`, `ItemHoverable`, `RenderFrame`, `RenderTextClipped`, `MarkItemEdited`, `TempInputScalar`.
- Embedded third-party edit engine: `imstb_textedit.h` (via `namespace ImStb` wrappers).
- Platform hooks used indirectly:
  - URL open (`Platform_OpenInShellFn`), clipboard functions, locale decimal point.

**Integration role in repository**
- This is a high-centrality vendored upstream file: many higher-level UI calls route into it.
- Provides canonical behavior for input/edit widgets likely reused across tools/UI modules that embed ImGui in Mesa-related apps/debug tooling.
- Changes here have broad UX and input-regression blast radius.

**Risks and sharp edges**
- `ButtonBehavior()` complexity creates high regression risk when modifying focus/hover/pressed order, especially with nav + drag-drop + repeat interactions.
- Slider bounds for larger integer types are intentionally restricted (asserts around half-range); out-of-range usage can assert/fail.
- `TempInputScalar`/`DataTypeApplyFromText` use format-driven scanning; malformed or surprising formats can yield unexpected parse behavior.
- Callback-resize contract in `InputText` is strict; missing callback with `CallbackResize` is asserted.
- Locale decimal adaptation is partial; numeric/text boundary behavior may still be surprising with non-`.` locales.
- Word-wrap in text edit has custom movement/indexing paths; cursor/selection edge cases likely around wrap transitions.
- Many memory moves and manual buffer management (`memmove`, resizing) mean off-by-one/UTF-8 boundary bugs are historically sensitive areas.
- Chunk ends mid `InputTextEx()` key-command section; full deactivation/commit pipeline is not visible here.

**Study notes**
- Best reading order for understanding:
  - `ButtonBehavior` -> `DragBehaviorT/SliderBehaviorT` -> `InputTextEx` state transitions.
- Track these invariants while studying:
  - `g.ActiveId`, `g.NavActivateId`, `g.LastItemData`, key ownership routing, and `state->TextA/TextSrc/TextLen`.
- For debugging widget bugs, first classify by subsystem:
  - Press semantics (`ButtonBehavior`), value mapping (`Drag/Slider`), string parse/format (`DataType*`), or editor state (`InputTextEx` + `ImStb` bridge).

### Chunk 2: `chunk-f2f983bb70fc-00002-of-00003`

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

### Chunk 3: `chunk-f2f983bb70fc-00003-of-00003`

## CHUNK: `sources/graphics/mesa/src/imgui/imgui_widgets.cpp` (bytes `524288-549443`)

### Purpose
This chunk implements Dear ImGui tab-item behavior inside a tab bar: creation, layout, interaction, rendering, closing, tooltip behavior, and optional tab-list popup selection. It is the core path behind `BeginTabItem()/EndTabItem()` and internal `TabItemEx()`.

### Important symbols and configuration
- `TabBarTabListPopupButton(ImGuiTabBar*)`
  - Renders a compact combo button (`"##v"`) to list/select tabs.
  - Skips tabs flagged `ImGuiTabItemFlags_Button`.
- Public tab APIs:
  - `BeginTabItem(label, p_open, flags)` -> calls `TabItemEx`, pushes tab ID.
  - `EndTabItem()` -> pops ID unless `NoPushId`.
  - `TabItemButton(label, flags)` -> button-style tab (`Button|NoReorder`).
  - `TabItemSpacing(str_id, flags, width)` -> invisible spacing item via tab path.
  - `SetTabItemClosed(label)` -> marks tab `WantClose` for next layout pass.
- Internal core:
  - `TabItemEx(...)` handles:
    - lazy `TabBarLayout()` when `WantLayout`
    - tab lookup/create (`TabBarFindTabByID`)
    - width calculation (`TabItemCalcSize`, `NextItemData.Width`)
    - selection/focus queue (`TabBarQueueFocus`)
    - clipping for scrolled central section
    - input (`ButtonBehavior`, right/middle click, drag reorder)
    - drawing (`TabItemBackground`, overline, nav cursor, label/close button)
- Rendering helpers:
  - `TabItemCalcSize(...)`
  - `TabItemBackground(...)`
  - `TabItemLabelAndCloseButton(...)`
    - computes ellipsis region
    - prioritizes unsaved marker over close button
    - handles middle-click close unless disabled.

### Dependencies
- Heavy reliance on ImGui context/state:
  - `ImGuiContext`, `ImGuiWindow`, `ImGuiTabBar`, `ImGuiTabItem`, `ImGuiStyle`, `ImDrawList`.
- Uses many internal utilities:
  - `ItemAdd`, `ItemSize`, `ButtonBehavior`, `RenderTextEllipsis`, `CloseButton`,
    `RenderNavCursor`, `PushClipRect/PopClipRect`, `TabBarQueueReorderFromMousePos`, etc.
- Behavior gates via flags/styles:
  - Tab/item flags (`Button`, `NoCloseButton`, `UnsavedDocument`, `SetSelected`, etc.)
  - Bar flags (`Reorderable`, `NoTooltip`, `DrawSelectedOverline`, etc.)
  - Style knobs (`TabRounding`, `TabBorderSize`, close-button min widths, overline size).

### Integration role
This is the tab-widget execution path used each frame by user code between `BeginTabBar()` and `EndTabBar()`. It bridges input state, tab-bar model state, and final draw commands while preserving ID-stack correctness and interaction semantics.

### Risks / edge cases
- Complex hover/active overlap logic around close button (`HoveredId` vs local hovered) is explicitly noted as subtle.
- Tooltip path has in-code “FIXME” comments; clipping/hover interactions can be fragile.
- Ellipsis math depends on `frame_padding`; known inconsistency is acknowledged in comments.
- Placeholder docking branch stub (`TabItemCalcSize(ImGuiWindow*)` asserts) indicates branch-merge scaffolding.
- Tab appearing/reappearing behavior distinguishes `tab_is_new` vs `tab_appearing`; easy to regress if refactoring.

### Study notes
- Read `TabItemEx()` as state machine: layout -> acquire tab -> selection updates -> interaction -> rendering -> close/tooltip side effects.
- For debugging selection bugs, inspect `SelectedTabId`, `VisibleTabId`, `NextSelectedTabId`, `LastFrameSelected`.
- For visual issues, focus on `TabItemBackground()` and `TabItemLabelAndCloseButton()` plus style fields controlling close-button visibility and overline.
