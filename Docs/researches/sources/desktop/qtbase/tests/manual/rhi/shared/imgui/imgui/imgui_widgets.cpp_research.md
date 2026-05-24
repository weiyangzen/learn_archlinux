# Research: sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_widgets.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_widgets.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_widgets.cpp/chunk-c6c11d119654-00001-of-00002_research.md` |
| 2 | 262144-413764 | `Docs/researches/chunks/sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_widgets.cpp/chunk-c6c11d119654-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c6c11d119654-00001-of-00002`

### `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_widgets.cpp` (chunk `00001/00002`)

**Purpose**
- Core Dear ImGui widget implementation (v1.88) for text, buttons, layout helpers, combo boxes, scalar editors (drag/slider/input), input text editing, and beginning of color editors/pickers.
- This chunk is foundational interaction code, not app-specific Qt test logic.

**Important symbols and configuration**
- Global constants: `DRAGDROP_HOLD_TO_OPEN_TIMER`, `DRAG_MOUSE_THRESHOLD_FACTOR`, typed min/max constants (`IM_S8_MIN` ... `IM_U64_MAX`).
- Central interaction primitive: `ImGui::ButtonBehavior()` (hover/held/pressed state machine across mouse, keyboard, gamepad, drag-drop, repeat modes).
- Text path split: `TextEx()` has optimized coarse clipping for long unwrapped text.
- Data-type infrastructure: `GDataTypeInfo`, `DataTypeFormatString`, `DataTypeApplyOp`, `DataTypeApplyFromText`, `DataTypeClamp`, `DataTypeCompare`.
- Scalar mechanics: `DragBehaviorT`, `SliderBehaviorT`, `ScaleRatioFromValueT`, `ScaleValueFromRatioT`.
- Input editing core: `InputTextEx()` + `ImStb` wrapper around `imstb_textedit.h`; callback/event pipeline (`CallbackResize`, completion/history/edit hooks).
- Format compatibility shim: `PatchFormatStringFloatToInt()` for legacy `%.0f` integer usage.
- Heavy flag-driven behavior via `ImGuiButtonFlags_*`, `ImGuiSliderFlags_*`, `ImGuiInputTextFlags_*`, `ImGuiColorEditFlags_*`.

**Dependencies**
- Internal Dear ImGui APIs and state (`imgui_internal.h`, `GImGui`, `ImGuiWindow`, `ImDrawList`, navigation/input subsystems).
- C runtime helpers (`memchr`, `strlen`, `sscanf`, varargs formatting).
- `imstb_textedit.h` embedded text-edit backend.

**Integration role**
- Shared engine layer used by most public widget APIs (`Button`, `Checkbox`, `Combo`, `DragFloat`, `SliderInt`, `InputText`, etc.).
- In this repository path, it is vendored under Qt RHI manual test assets, so changes affect UI behavior of any tests/examples using this bundled ImGui copy.

**Risks and sharp edges**
- Very stateful logic (`ActiveId`, nav state, drag accumulators, undo state) makes regressions easy when modifying small branches.
- `InputTextEx()` is large and complex; callback misuse (especially resize callback contracts) can corrupt behavior.
- Numeric parsing relies on format sanitation and `sscanf`; locale and malformed format interactions are delicate.
- Slider limitations for large integer ranges (asserted half-range constraints for 32/64-bit cases).
- Single-line text has a 2M char guard, but multiline pathological cases can still be expensive.
- `ImageButton()` notes known API flaw (ID derived from texture ID).

**Study notes**
- Best reading order: `ButtonBehavior` -> `Drag/Slider` helpers -> `InputTextEx` -> higher-level wrappers.
- Track behavior through flags first; many public APIs are thin wrappers over shared internals.
- This chunk ends mid-`ColorPicker4`; full color picker behavior requires chunk `00002/00002`.

### Chunk 2: `chunk-c6c11d119654-00002-of-00002`

## File: `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_widgets.cpp` (chunk `262144-413764`, partial)

### Purpose
This chunk implements a large set of Dear ImGui core widgets and their interaction/rendering logic, including:
- Color UI internals (`ColorPicker4` tail, `ColorButton`, tooltips/options popups)
- Tree/collapsing widgets (`TreeNode*`, `CollapsingHeader`)
- Selection/list widgets (`Selectable`, `BeginListBox`/`ListBox`)
- Lightweight plotting (`PlotLines`, `PlotHistogram` via `PlotEx`)
- Menus/menu bars (`BeginMenuBar`, `BeginMenuEx`, `MenuItemEx`, etc.)
- Tab bars/items (layout, scrolling, reorder, close, rendering)

### Important symbols and configuration
- Global/context/state:
  - `ImGuiContext& g = *GImGui`, `ImGuiWindow* window`, `window->DC`, `g.NextItemData`, popup/nav stacks.
- Color editing/picking flags:
  - `ImGuiColorEditFlags_*` controls input mode (RGB/HSV), picker style (wheel/bar), alpha preview/bar, side preview, options popup behavior.
  - Hue/sat restoration path uses `g.ColorEditLastHue`, `g.ColorEditLastSat`, `g.ColorEditLastColor`.
- Tree behavior flags:
  - `ImGuiTreeNodeFlags_*` controls framed/unframed rendering, open toggles, navigation behavior, leaf/bullet, open-on-arrow/double-click.
- Selectable flags:
  - `ImGuiSelectableFlags_*` controls click semantics, spanning columns, disabled behavior, popup auto-close.
- Tab system:
  - `ImGuiTabBar`, `ImGuiTabItem`, `ImGuiTabBarSection`.
  - Policies via `ImGuiTabBarFlags_*` (reorderable, fitting policy, scrolling buttons, tab-list popup, etc.).
  - Internal layout/sorting helpers: `TabBarLayout`, `TabBarScrollToTab`, `TabBarProcessReorder`, `TabItemLabelAndCloseButton`.

### Dependencies
- Heavy use of internal ImGui primitives:
  - Input/item lifecycle: `ItemAdd`, `ItemSize`, `ButtonBehavior`, `SetItemAllowOverlap`, `MarkItemEdited`.
  - Rendering: `ImDrawList` ops (`AddRectFilledMultiColor`, `AddCircle`, `PathArcTo`, `PrimVtx`, etc.), frame/nav highlight helpers.
  - Geometry/math helpers: barycentric triangle ops, rotation, clamp/saturate, HSV/RGB conversion.
  - Window/popup/nav systems: `BeginPopupEx`, popup stacks, nav move requests/cancel/forward.
- Relies on style metrics (`g.Style`, `g.FontSize`, paddings/spacings/rounding) for layout and hit-testing.

### Integration role
- This is central widget infrastructure; higher-level app UI calls these public APIs and gets:
  - Unified input handling (mouse/nav/drag-drop),
  - Consistent ID/state storage across frames,
  - Standard rendering and clipping behavior,
  - Popup/menu/tab coordination with global navigation.
- Tab/menu/list/tree internals here are foundational for most editor-like UIs built with ImGui.

### Risks and edge cases
- Stateful frame-to-frame behavior can be fragile:
  - Tab visibility/selection/closure and reorder requests are deferred and order-sensitive.
  - Tree open state depends on storage and `SetNextItemOpen` timing.
- ID stack misuse by callers can break persistence/interaction.
- Many “FIXME” comments indicate known complexity or compromises:
  - Hue wrap handling in color editing,
  - Menu hover triangle heuristics,
  - tab clipping/tooltip overlap quirks.
- Clipping/overlap logic is subtle (close buttons, popup hover, span-all-columns); regressions can appear as hover/selection inconsistencies.
- Plot widgets are explicitly marked legacy/limited quality in comments.

### Study notes
- Read this chunk as patterns, not isolated functions:
  - Input pipeline: submit item -> resolve behavior -> mutate state -> render -> report status.
- For tabs/menus, track stack/state fields (`OpenPopupStack`, `CurrentTabBarStack`, `Nav*`) while stepping frame-by-frame.
- For color picker internals, focus on:
  - HSV/RGB conversion boundaries,
  - preservation of hue through grayscale edits,
  - distinction between value change from wheel/bar vs text inputs.
- This chunk starts mid-color-picker function, so full picker setup is partially outside this view.
