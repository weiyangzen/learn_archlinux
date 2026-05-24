# Research: sources/gaming/wine/dlls/comctl32/tooltips.c

Source group: `group-018530-c450a51432c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/comctl32/tooltips.c`

- **Purpose**: Implements the Win32 tooltip common control (`TOOLTIPS_CLASSW`) for Wine `comctl32`, including tool registration, text resolution, popup/track modes, painting (normal and balloon), timing logic, and WM/TTM message dispatch.
- **Important symbols/config**:
  - `TTTOOL_INFO`: per-tool state (`uFlags`, target `hwnd`/`uId`, `rect`, text source, `lParam`, notify encoding).
  - `TOOLTIPS_INFO`: control-global state (tool array, timers, active/track state, colors/fonts, margins, title/icon, current tool indices).
  - Timer IDs: `ID_TIMERSHOW`, `ID_TIMERPOP`, `ID_TIMERLEAVE` drive show/autopop/leave detection.
  - Core state fields: `nTool`, `nCurrentTool`, `nTrackTool`, `bActive`, `bTrackActive`.
  - Style-specific layout constants for balloon geometry and margins.
- **Dependencies**:
  - Win32 user/gdi APIs (`SetTimer`, `SetWindowPos`, `DrawTextW`, regions, monitors, subclassing).
  - `commctrl` message contracts (`TTM_*`, `TTN_*`, custom draw).
  - Wine helpers (`Alloc/Free`, `Str_*`, `COMCTL32_RefreshSysColors`, debug channel).
- **Integration role**:
  - Acts as a shared UI service control used by other controls/apps via `TTM_*`.
  - Supports both direct relay (`TTM_RELAYEVENT`) and automatic subclass relay (`TTF_SUBCLASS` + `TOOLTIPS_SubclassProc`).
  - Emits notifications (`TTN_SHOW`, `TTN_POP`, `TTN_GETDISPINFOA/W`) to tool window/parent.
- **Risks / edge cases**:
  - Manual dynamic array growth/shrink (`AddTool`/`DelTool`) is O(n) and index-sensitive; correctness depends on careful index updates (`nTool`, `nCurrentTool`, `nTrackTool`).
  - `TOOLTIPS_SetTitleT` may leak previously copied non-stock title icons when title/icon is reset repeatedly (new `CopyIcon` without freeing prior custom icon first).
  - ANSI text retrieval path is hard-capped (`MAX_TEXT_SIZE_A=80`) by API behavior; callers cannot supply explicit length.
  - Some documented features are explicitly unimplemented (`TODO` block: custom draw completeness, animation, links, several `TTM_*` messages/styles).
- **Study notes**:
  - The timer state machine in the file header is crucial for correctness and matches many non-obvious mouse-leave scenarios.
  - `TOOLTIPS_GetDispInfoA/W` fallback-to-parent behavior is a compatibility nuance worth preserving in refactors.
  - Balloon placement and stem region logic is a good hotspot for pixel/parity tests.

## `sources/gaming/wine/dlls/comctl32/trackbar.c`

- **Purpose**: Implements the Win32 trackbar/slider control (`TRACKBAR_CLASSW`) in Wine, including range/position/tics, selection range, keyboard/mouse interaction, themed/non-themed painting, buddy windows, and optional tooltip tracking.
- **Important symbols/config**:
  - `TRACKBAR_INFO`: full control state (`lRangeMin/Max`, `lPos`, line/page increments, selection bounds, tics array, thumb/channel rects, flags, buddies, tooltip handle).
  - Interaction flags: `TB_DRAG_MODE`, `TB_AUTO_PAGE_LEFT/RIGHT`, `TB_THUMB_HOT`, `TB_IS_FOCUSED`, plus refresh flags (`TB_THUMBPOSCHANGED`, etc.).
  - Timer: `TB_REFRESH_TIMER`/`TB_REFRESH_DELAY` for auto-page repeat while mouse is held.
  - DPI-sensitive thumb initialization via `get_scaled_metric()` and `TRACKBAR_InitializeThumb()`.
- **Dependencies**:
  - Win32 messaging and drawing APIs, `WM_HSCROLL/WM_VSCROLL` notifications to parent.
  - Tooltip control integration (`TOOLTIPS_CLASSW`, `TTM_TRACK*`) when `TBS_TOOLTIPS` is set.
  - Theming hooks (`GetWindowTheme`, `DrawThemeBackground`, `COMCTL32_OpenThemeForWindow`).
  - Accessibility event emission (`NotifyWinEvent(EVENT_OBJECT_VALUECHANGE, ...)`).
- **Integration role**:
  - Serves as parent-notifying input control: sends both `WM_NOTIFY` (custom draw, capture release) and scroll-style codes (`TB_THUMBTRACK`, `TB_ENDTRACK`, page/line events).
  - Integrates with parent layout via buddy windows (`TBM_SETBUDDY`) and live alignment.
  - Can instantiate/manage an internal tooltip window for drag feedback.
- **Risks / edge cases**:
  - `TBM_GETTIC` sorts `tics` in place on each call (`qsort`), which is potentially expensive and mutates order semantics.
  - `TBM_SETRANGE` uses `SHORT` extraction from `LOWORD/HIWORD`; large-range callers are truncated by design/API shape.
  - Offscreen paint cleanup uses `DeleteObject(hdc)` for a compatible DC handle; typically `DeleteDC` is expected, so resource-lifetime correctness should be verified.
  - Auto-page and drag states rely on capture/timer interplay; regressions here can cause stuck tracking or missing `TB_ENDTRACK`.
- **Study notes**:
  - `TRACKBAR_Refresh` is the rendering/control-flow core (state recompute + custom-draw protocol + buffered paint).
  - Input model is split cleanly: click-on-thumb starts drag, click-on-channel starts timed auto-page.
  - Selection rendering (`TBS_ENABLESELRANGE`) and tooltip positioning logic are useful areas for parity testing across vertical/horizontal and themed/non-themed modes.

