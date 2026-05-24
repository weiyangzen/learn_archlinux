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
