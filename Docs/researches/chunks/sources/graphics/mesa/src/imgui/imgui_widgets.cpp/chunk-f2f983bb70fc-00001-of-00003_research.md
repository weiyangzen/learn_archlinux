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
