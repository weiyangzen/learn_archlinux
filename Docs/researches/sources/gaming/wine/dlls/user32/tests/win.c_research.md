# Research: sources/gaming/wine/dlls/user32/tests/win.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/user32/tests/win.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/user32/tests/win.c/chunk-389fd836f682-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/user32/tests/win.c/chunk-389fd836f682-00002-of-00003_research.md` |
| 3 | 524288-604494 | `Docs/researches/chunks/sources/gaming/wine/dlls/user32/tests/win.c/chunk-389fd836f682-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-389fd836f682-00001-of-00003`

## CHUNK: `sources/gaming/wine/dlls/user32/tests/win.c` (bytes 0–262144)

### Purpose
Large Wine `user32` conformance test chunk for window-management semantics. It validates Windows-compatible behavior across creation, parenting/ownership, z-order, activation/focus/capture, non-client calculations, dialogs, MDI, shell window handling, input routing, scrolling, and icon selection.

### Key symbols and configuration
- Dynamic API pointers loaded at runtime:
  - `pGetWindowInfo`, `pGetGUIThreadInfo`, `pAdjustWindowRectExForDpi`, `pSystemParametersInfoForDpi`
  - Layered-window APIs, `pInternalGetWindowIcon`, shell/startup policy/internal NtUser helpers.
- Global test state:
  - `hwndMain`, `hwndMain2`, `hwndMessage`, `hhook`, message counters, activation flags, menu/class globals.
- Core helpers:
  - Event/message sync: `flush_events()`, `pump_messages()`, `wait_for_events()`, `peek_message()`.
  - Relationship/state assertions: `check_parents()`, `check_wnd_state()`, `check_active_state()`, `check_z_order_debug()`.
  - Geometry/reference models: `FixedAdjustWindowRectEx()`, `wine_AdjustWindowRectEx()`, `wine_AdjustWindowRectExForDpi()`.
- Frequent compatibility markers: `todo_wine`, `broken`, `flaky_wine`.

### Dependencies
- Win32 headers/APIs: `winuser`, `wingdi`, `winbase`, `winreg`, `winternl`.
- Wine test framework: `wine/test.h` (`ok`, `trace`, `skip`, context push/pop).
- Runtime DLL usage: `uxtheme.dll` (`IsThemeActive`) and user32 internals via `GetProcAddress`.
- Multi-thread/process primitives: events, worker threads, child-process launch for activation edge cases.

### Integration role
- Acts as a regression/conformance suite for Wine `user32`.
- Encodes exact/quirky Windows behavior (including version differences) for:
  - parent vs owner resolution (`GetParent`, `GWLP_HWNDPARENT`, `GA_*`)
  - `SetParent`/`SetWindowLong` style transitions
  - MDI child creation/stack/menu coupling
  - dialog style canonicalization and owner disabling rules
  - focus/foreground/capture semantics under visibility/minimize/cross-thread conditions
  - geometry and non-client calculations (`WM_NCCALCSIZE`, `AdjustWindowRectEx`, DPI variants).

### Risks and fragility points
- Timing/input flakiness:
  - Real cursor/keyboard synthesis (`SetCursorPos`, `mouse_event`, `keybd_event`) and async queues.
- Cross-version divergence:
  - Many branches/comments for Win9x/Win2k/Win10+/Win11 behavior.
- Global mutable state:
  - Hook/window-proc replacement and globals can leak between tests if cleanup order breaks.
- Cross-thread/window-lifetime races:
  - Parent-thread exit tests rely on precise message pumping and handle validity transitions.

### Study notes
- Read by test clusters, not linearly:
  1. parent/owner + `SetParent` matrix  
  2. activation/focus/foreground/capture  
  3. non-client/geometry  
  4. MDI + dialogs  
  5. input/scrolling/icons.
- Treat helpers (`check_*`, `flush_events`, custom wndprocs) as the invariant vocabulary.
- `todo_wine` assertions indicate known Wine gaps and highest-value behavior mismatches.
- This chunk ends mid-macro (`parentdc_rect_ok`), so parent-DC paint-clip tests continue in later chunks.

### Chunk 2: `chunk-389fd836f682-00002-of-00003`

## `sources/gaming/wine/dlls/user32/tests/win.c` (chunk `262144-524288`)

### Purpose
This chunk is a large mid-file segment of Wine’s `user32` window-behavior conformance tests. It validates Windows-compatible behavior for window creation, styles/exstyles, z-order/topmost rules, message dispatch, geometry mapping, visibility/minimize/maximize flows, layering, RTL layout, update regions, and cross-thread interactions.

### Important symbols and configuration
- Test entry points include:
  - `test_csparentdc`, `test_IsWindowUnicode`, `test_CreateWindow`, `test_SetWindowLong`, `test_set_window_style`
  - `test_ShowWindow`, `test_ShowWindow_owned`, `test_ShowWindow_child`, `test_ShowWindow_mdichild`
  - `test_EnableWindow`, `test_gettext`, `test_GetUpdateRect`, `test_Expose`, `test_NCRedraw`
  - `test_GetWindowModuleFileName`, `test_hwnd_message`, `test_message_window_topmost`
  - `test_layered_window`, `test_fullscreen`, `test_thick_child_size`, `test_handles`
  - `test_winregion`, `test_rtl_layout`, `test_FlashWindow`, `test_FlashWindowEx`
  - `test_FindWindowEx`, `test_FindWindow`, `test_GetLastActivePopup`
  - `test_child_window_from_point`, `test_window_from_point`, `test_map_points`
  - `test_update_region`, `test_window_without_child_style`, `test_smresult`
  - `test_GetMessagePos`, `test_activateapp`, `test_topmost`, `test_display_affinity`
- Core helper/test infrastructure:
  - Wine test macros: `ok`, `todo_wine`, `todo_wine_if`, `win_skip`, `broken`, `trace`
  - Event/message helpers: `flush_events`, `check_wnd_state`, `check_active_state`, `wait_for_message`, `wait_child_process`
  - Dynamic API pointers (`p...`) gate optional functionality (layered windows, flash APIs, display affinity, process default layout, etc.).
- Heavy use of style constants and message constants:
  - `WS_*`, `WS_EX_*`, `GWLP_*`, `GWL_*`, `WM_*`, `SW_*`, `SC_*`, `RDW_*`, `ULW_*`, `LWA_*`
- Several custom wndprocs enforce expectations during lifecycle callbacks (`WM_CREATE`, `WM_NCCREATE`, `WM_GETMINMAXINFO`, `WM_NCCALCSIZE`, `WM_PAINT`, `WM_DESTROY`, `WM_NCDESTROY`).

### Dependencies
- Win32 subsystems: `user32`, `gdi32`, monitor APIs, message queue APIs, input APIs (`SendInput`), synchronization/threading (`CreateThread`, events).
- Wine test runtime conventions and compatibility markers (`todo_wine`) indicating known divergence.
- Behavior is desktop/compositor/window-manager sensitive (notes about KDE/FVWM/TestBots, DWM, monitor count).

### Integration role
This chunk acts as a compatibility contract for Wine’s `user32` implementation. It encodes expected Windows semantics across many edge cases, so regressions in window state transitions, style inheritance, message ordering, and geometry handling are caught by automated tests.

### Risks and fragility
- Timing/race sensitivity:
  - Cross-thread `SendMessage`/`SendNotifyMessage`, focus/foreground transitions, async message pumping.
- Environment variance:
  - Multi-monitor, DWM on/off, WM behavior (KDE/FVWM), Windows version differences.
- Conditional behavior:
  - Optional APIs and version-specific error codes complicate strict assertions.
- Some tests intentionally probe unstable/legacy behavior with `broken(...)` and `todo_wine`, so failures may be expected on certain platforms.
- Chunk ends mid-function (`destroy_thread2` path), so lifecycle conclusions for that block are incomplete in this partial view.

### Study notes
- Read alongside adjacent chunks to recover:
  - Global fixtures (`hwndMain`, class registration, helper implementations).
  - Final orchestration (`START_TEST` or equivalent test runner calls).
- If debugging failures, classify first by category:
  - Style/exstyle normalization, focus/activation, geometry mapping, layered-window state machine, cross-thread message ordering.
- `todo_wine` locations are high-value hotspots for current Wine/Windows behavioral mismatch tracking.

### Chunk 3: `chunk-389fd836f682-00003-of-00003`

## Chunk `chunk-389fd836f682-00003-of-00003` (`sources/gaming/wine/dlls/user32/tests/win.c`)

- **Purpose:** This tail chunk is a dense conformance suite for `user32` window-management behavior in Wine, covering destruction flow, show state/placement semantics, capture/input edge cases, MDI-style arrangement APIs, cross-process visibility observations, and startup-info-driven `ShowWindow` behavior.
- **Scope in file:** It includes many `test_*` functions plus `START_TEST(win)` main dispatch/ordering, so this chunk defines both individual behavioral assertions and final test orchestration.

### Important symbols and configuration
- `test_destroy_quit()`: Multi-threaded destroy sequencing using `WM_USER` messages, events, and per-thread windows; validates destruction completion and no leaked windows.
- `test_window_placement()`: Exhaustive `Get/SetWindowPlacement` transitions (`SW_MINIMIZE`, `SW_RESTORE`, `SW_MAXIMIZE`, `SW_SHOWNORMAL`), `ptMinPosition`/`ptMaxPosition` expectations, monitor work-area interactions, and parameter validation (`ERROR_INVALID_PARAMETER`).
- `test_arrange_iconic_windows()`: Uses `SPI_GET/SETMINIMIZEDMETRICS` and `ArrangeIconicWindows`; verifies icon placement rules for different `ARW_*` layouts and metric gaps.
- `other_process_proc()` + `test_other_process_window()`: Parent/child-process coordination via named events (`test_opw_window`, `test_opw_test`) to validate observed `WINDOWPLACEMENT` across process boundary.
- `test_DragDetect()`: Validates drag rectangle behavior vs client/screen coordinates and highlights historical divergence (`broken(...)` on Win7).
- `ncdestroy_test_proc()` + `test_ncdestroy()`: Validates API behavior during `WM_NCDESTROY` (e.g., `SetWindowPos`, `SetParent`, `MoveWindow`, child creation failure).
- `test_startupinfo_showwindow_*`: Table-driven tests (`test_startupinfo_showwindow_tests`) for `STARTF_USESHOWWINDOW` semantics, first-use consumption, ignored window styles, and `NtUserModifyUserStartupInfoFlags` behavior.
- `test_cascade_windows()` / `test_tile_windows()`: Validates selection/exclusion criteria (visibility, disabled, styles), z-order effects, and geometric packing behavior, including explicit HWND lists.
- `test_GW_ENABLEDPOPUP()`: Owner/popup enable-visible precedence for `GetWindow(..., GW_ENABLEDPOPUP)`.
- `START_TEST(win)`: Dynamic proc lookup (`GetProcAddress`), subprocess command routing by argv, class/window setup, CBT hook installation, then long ordered execution list.

### Dependencies and integration role
- **Core dependencies:** Win32 `user32/gdi32/win32u` APIs, Wine test harness macros (`ok`, `skip`, `todo_wine`, `broken`, `win_skip`), helper utilities (`flush_events`, `pump_messages`, `wait_child_process`, etc. from other file regions).
- **Runtime sensitivity:** Depends on real desktop/session behavior (`SetForegroundWindow`, cursor movement, shell tray presence, monitor work area).
- **Integration:** This chunk is the final behavioral gate for many window-manager invariants and also wires subprocess test modes (`showwindow_proc`, `test_other_process_window`, etc.) used to test process-scoped semantics.

### Risks and fragility points
- **Global-state mutation:** Tests modify system/window state (`SPI_SETMINIMIZEDMETRICS`, capture state, foreground, startup flags); failures before restoration can cascade.
- **Timing/race sensitivity:** Thread/event waits and UI message pumping (`WaitForSingleObject` with timeouts) can be flaky under load/CI.
- **Environment variability:** `Shell_TrayWnd`-dependent test may skip; geometry expectations depend on monitor/work-area and window manager behavior.
- **Known divergence markers:** `todo_wine` and `broken(...)` indicate acknowledged Wine-vs-Windows differences and version-specific behavior.

### Study notes
- Track how helpers/globals (`destroy_data`, `hwndMain`, hooks, `RegisterWindowClasses`) are defined in earlier chunks; they are critical to interpreting side effects.
- When debugging regressions, prioritize failures in `test_window_placement`, `test_startupinfo_showwindow_proc`, and `test_tile/cascade_windows`; they encode many nuanced policy rules.
- Preserve test order from `START_TEST(win)` when bisecting; comments explicitly note ordering dependencies (z-order/activation sensitivity).
