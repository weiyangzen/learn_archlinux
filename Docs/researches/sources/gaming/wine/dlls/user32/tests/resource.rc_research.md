# Research: sources/gaming/wine/dlls/user32/tests/resource.rc

Source group: `group-019559-6c1150483a4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user32/tests/monitor.c`

- **Purpose:** Large conformance suite for monitor/display behavior in `user32`/`gdi32`: device enumeration, mode changes, monitor handles, DisplayConfig APIs, DPI scaling/awareness, display DC semantics, and fullscreen restore behavior.
- **Important symbols/configuration:**  
  `init_function_pointers()` (late-bind optional APIs), `flush_events()`, `test_enumdisplaydevices*`, `test_ChangeDisplaySettingsEx()`, `test_EnumDisplayMonitors()`, `test_display_config()` (`GetDisplayConfigBufferSizes`, `QueryDisplayConfig`, `DisplayConfigGetDeviceInfo`), `test_DisplayConfigSetDeviceInfo()` (DPI scale set), `test_monitor_dpi()` / `test_monitor_dpi_awareness()`, `test_display_dc()`.  
  Uses many `todo_wine`, `broken(...)`, `win_skip(...)` for cross-version/driver variance.
- **Dependencies:** Win32 display stack (`EnumDisplayDevices`, `ChangeDisplaySettingsEx`, `EnumDisplaySettingsEx`, `GetMonitorInfo`, `MonitorFrom*`, `ClipCursor`, `GetSystemMetrics`), DisplayConfig and WDDM-related APIs, SetupAPI monitor interface property queries, D3DKMT adapter open/close, DPI APIs (`SetThreadDpiAwarenessContext`, `GetDpiForWindow`, logical/physical point transforms).
- **Integration role:** Acts as regression net for Wine’s monitor pipeline across user32+gdi32+driver interfaces, including multi-monitor layout rules, registry/apply semantics, and awareness-context-sensitive coordinate conversions.
- **Risks/hotspots:**  
  Highly environment-dependent (driver model, virtual GPU, monitor count, color depth availability, Win version behavior).  
  Stateful tests mutate system display/DPI settings and rely on restoration paths; failures can cascade.  
  Multi-process fullscreen restoration tests are timing-sensitive.
- **Study notes:** Focus first on helper contracts (`expect_dm`, `wait_for_dm`, monitor/device info helpers), then test clusters: enumeration, mode transitions, DisplayConfig, DPI awareness math, DC invariants. Pay attention to assumptions marked by comments (documented MSDN mismatches, known Windows quirks).

## `sources/gaming/wine/dlls/user32/tests/resource.c`

- **Purpose:** Validates user32 resource-related API behavior: string loading, accelerator table creation/copy semantics, icon extraction (`PrivateExtractIconsA`), and bitmap resource lookup/loading.
- **Important symbols/configuration:**  
  `test_LoadStringW()` checks pointer-return mode (`buflen=0`), missing-resource errors, English built-in user32 string table IDs.  
  `test_LoadStringA()` checks truncation/NUL rules and high-word-ID masking behavior.  
  `test_accel1()`/`test_accel2()` stress invalid accelerator flags and normalization (`fVirt & 0x7f`).  
  `test_PrivateExtractIcons()` covers count behaviors and multi-size extraction edge cases.  
  `test_LoadImage()` verifies numeric string resource references (`"#100"`).
- **Dependencies:** `LoadStringA/W`, `Create/Copy/DestroyAcceleratorTableA`, `PrivateExtractIconsA` (optional, resolved dynamically), `LoadBitmapA`, `FindResourceA`.
- **Integration role:** Confirms Wine compatibility for resource parser/loader and classic UI table/image handling, including legacy/quirky Windows return codes.
- **Risks/hotspots:** Locale-sensitive assertions (explicit skip on non-English systems), OS-version-specific icon count differences, known broken expectations on older/newer Windows.
- **Study notes:** Cross-check with `resource.rc` IDs and literal strings; many tests intentionally assert nuanced API corner behavior rather than simple success/failure.

## `sources/gaming/wine/dlls/user32/tests/resource.rc`

- **Purpose:** Resource fixture file supplying data consumed across user32 tests (not only `resource.c`): accelerators, string table entries, many dialog templates, bitmaps, and a menu.
- **Important symbols/configuration:**  
  Accelerator tables `1` and `2`; string IDs `0`, `1`, `2`, `65534`; bitmap IDs `100`, `101`; multiple named dialog templates (focus, radio, edit, class/custom control scenarios); menu resource `1`.
- **Dependencies:** Compiled by resource toolchain; references bitmap files via `@makedep` comments (`test_mono.bmp`, `bmp1x1_32bpp.bmp`).
- **Integration role:** Canonical test input surface for Win32 resource loading/instantiation paths (dialog manager, control styles, accelerator decoding, menu parsing, bitmap loading).
- **Risks/hotspots:** Resource ID coupling is strict; changing IDs/text/styles can silently break many tests in other files. Dialog style combinations intentionally include tricky edge cases (`WS_CHILD|WS_POPUP`, `BS_AUTORADIOBUTTON`, custom classes/data blobs).
- **Study notes:** Treat as shared contract data; when debugging failures, map failing test ID/style directly back to this file before touching runtime code.

## `sources/gaming/wine/dlls/user32/tests/scroll.c`

- **Purpose:** Scrollbar behavior suite for control scrollbars (`SB_CTL`) and window scrollbars (`SB_HORZ`/`SB_VERT`), including visibility/enabled state, metrics, style side effects, subclassing, and cross-process interaction.
- **Important symbols/configuration:**  
  `MyWndProc` creates child `"SCROLLBAR"`; `test_EnableScrollBar`, `test_SetScrollPos`, `test_SetScrollInfo`, `test_ShowScrollBar`, `test_GetScrollBarInfo`, `scrollbar_test_default`, `scrollbar_test_init`, `test_subclass`, `test_cross_process`, `test_visual`.  
  Uses optional `GetScrollBarInfo` and theme-awareness toggle (`IsThemeActive`) for expected differences.
- **Dependencies:** Core scroll APIs (`Set/GetScrollInfo`, `Set/GetScrollPos`, `Set/GetScrollRange`, `EnableScrollBar`, `ShowScrollBar`), window/class APIs, cross-process `CreateProcessA`, message pumping for remote write operations.
- **Integration role:** Locks down scrollbar state model in Wine, including less-documented interactions (auto-style creation via range/info APIs, undocumented `SetScrollInfo` flag `0x1000`, accessibility state bits in `SCROLLBARINFO`).
- **Risks/hotspots:** Behavior diverges by Windows version and theme engine; many `todo_wine` expectations indicate known Wine gaps. Cross-process writes depend on active message loop and timing.
- **Study notes:** Distinguish three planes: logical scroll state, visual state, and style mutation side effects. The subclass tests are valuable for internal message contract expectations (`SBM_SETSCROLLINFO`, extra bytes).

## `sources/gaming/wine/dlls/user32/tests/static.c`

- **Purpose:** Tests static-control painting, text/image APIs, control-type-dependent `STM_SETIMAGE` behavior, and class extra-data protection semantics.
- **Important symbols/configuration:**  
  `WndProc` validates `WM_CTLCOLORSTATIC` clipping region and counts notifications.  
  `test_updates()` checks repaint behavior by style (`SS_*`) and derived exstyle/client rect quirks (`SS_ETCHED*`, `SS_SUNKEN`).  
  `test_set_text`, `test_set_image`, `test_STM_SETIMAGE` cover text/image transitions for icon/bitmap/EMF statics.  
  `test_window_extra_data` + `static_wrapper_proc` validate that internal extra bytes are protected post-initialization and edge behavior across processes.
- **Dependencies:** Static control class (`"static"`), `STM_SETIMAGE/GETIMAGE/SETICON`, GDI bitmap inspection (`GetDIBits`), class metadata (`GetClassInfoW`, `cbWndExtra`), process creation for cross-process extra-data checks.
- **Integration role:** Guards Wine’s static control implementation details that apps depend on implicitly: repaint notifications, resource-backed image loading, and strict window-extra-data index handling.
- **Risks/hotspots:** Style-specific behavior is subtle and often undocumented; `WM_CTLCOLORSTATIC` count assertions can be sensitive to repaint flow. Extra-data tests probe implementation internals and can regress with refactors.
- **Study notes:** Start with `test_updates()` and `test_STM_SETIMAGE()` for externally visible behavior; then use extra-data tests as internal ABI/safety checks.

