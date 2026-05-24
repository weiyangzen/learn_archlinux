# Research: sources/graphics/xserver/hw/xwin/winshadddnl.c

Source group: `group-022497-0b86690bf948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xwin/winrandr.c`
- **Purpose:** Implements minimal RandR support for XWin: reports capabilities, initializes one synthetic CRTC/output, and handles screen resize requests.
- **Important symbols/configuration:**
  - `winRandRGetInfo()` only advertises `RR_Rotate_0` (no rotation support).
  - `winRandRUpdateMode()` destroys/recreates a single mode (`"%dx%d"` from current `pScreen->width/height`), updates `output->modes[0]` and `output->crtc->mode`.
  - `winDoRandRScreenSetSize()` is the core resize path: disables root clip, updates `winScreenInfo`, reallocates framebuffer via engine hooks (`pwinFreeFB`/`pwinAllocateFB`), updates pixmap pointer, repaints root, updates RandR mode, calls `RRScreenSizeNotify`.
  - `winRandRScreenSetSize()` rejects fullscreen/rootless/multiwindow resize, otherwise also resizes native HWND via `AdjustWindowRectEx` + `SetWindowPos`.
  - `winRandRInit()` wires RandR callbacks in `rrScrPriv`, creates one CRTC + one output + one mode, fixed gamma ramp (256), sets size range to `(0..32768)`.
- **Dependencies:** Xorg RandR internals (`RRScreenInit`, `RROutputCreate`, `RRCrtcCreate`, `RRModeGet`, etc.), XWin screen private hooks, Win32 window sizing APIs.
- **Integration role:** Glue between X RandR requests and XWin engine framebuffer/window lifecycle.
- **Risks:**
  - Manual mode object lifecycle (`RRModeDestroy` on existing pointers) is fragile if ownership assumptions change.
  - Resize does framebuffer reallocation mid-flight; clip/repaint ordering is critical.
  - No rotation/path for multiple outputs; limited RandR fidelity.
- **Study notes:** Compare with `winwndproc.c` `WM_DISPLAYCHANGE` and `WM_EXITSIZEMOVE` callers of `winDoRandRScreenSetSize()`.

## `sources/graphics/xserver/hw/xwin/winresource.h`
- **Purpose:** Defines Windows resource IDs for icon/menu/dialog command routing.
- **Important symbols/configuration:**
  - Tray/menu resources: `IDI_XWIN`, `IDM_TRAYICON_MENU`, `IDC_CLIENTS_CONNECTED`.
  - Command IDs consumed by wndproc: `ID_APP_EXIT`, `ID_APP_HIDE_ROOT`, `ID_APP_ALWAYS_ON_TOP`, `ID_APP_ABOUT`, `ID_APP_MONITOR_PRIMARY`.
  - `ID_ABOUT_WEBSITE` for About dialog action.
- **Dependencies:** Resource script (`.rc`) and message handling in `winwndproc.c` / tray icon code.
- **Integration role:** Shared numeric contract between UI resources and command dispatch.
- **Risks:** ID mismatch between header and RC/menu template breaks commands silently.
- **Study notes:** Trace `WM_COMMAND` switch in `winwndproc.c` for actual behavior.

## `sources/graphics/xserver/hw/xwin/winscrinit.c`
- **Purpose:** Main XWin screen initialization pipeline; sets engine, validates depth/monitor conditions, runs fb/visual/render/cursor/RandR setup, and installs mode-specific window wrappers.
- **Important symbols/configuration:**
  - `winScreenInit()` allocates privates, sets engine (`winSetEngine`), adjusts mode (`pwinAdjustVideoMode`), creates bounding window, finalizes via engine hook `pwinFinishScreenInit`.
  - Depth handling via `WIN_SUPPORTED_BPPS`; can warn/fail depending on `WIN_CHECK_DEPTH`.
  - Multi-monitor constraints (`SM_SAMEDISPLAYFORMAT`) may disable non-shadow-GDI multi-monitor mode.
  - `winFinishScreenInitFB()` does framebuffer init (`fbSetupScreen`, `fbFinishScreenInit`, `fbPictureInit`), initializes RandR (`winRandRInit` under `RANDR`), shadow setup/wrapping, colormap creation, and rootless/multiwindow function wrapping.
  - Initializes `pmServerStarted` mutex and starts multiwindow WM thread via `winInitWM` when needed.
- **Dependencies:** Xorg fb/render/shadow/RandR layers; engine function pointers from `winshadgdi.c`/`winshadddnl.c`; Win32 metrics/window handles; pthreads.
- **Integration role:** Central coordinator connecting platform engine, X screen structures, optional WM/compositor paths.
- **Risks:**
  - Long init path with many early returns; cleanup correctness depends on engine close hooks.
  - Function-pointer wrapping complexity for rootless/multiwindow can regress easily.
  - Runtime feature flags interact non-trivially (`fCompositeWM`, depth 8bpp, software cursor).
- **Study notes:** Build a call graph from `winScreenInit()` -> engine hooks to understand per-engine divergence.

## `sources/graphics/xserver/hw/xwin/winshadddnl.c`
- **Purpose:** Shadow framebuffer engine using DirectDraw non-locking path (DDNL): manages primary/shadow surfaces and blits damage from system-memory shadow buffer to display.
- **Important symbols/configuration:**
  - Surface lifecycle: `winCreatePrimarySurfaceShadowDDNL()`, `winReleasePrimarySurfaceShadowDDNL()`, `winAllocateFBShadowDDNL()`, `winFreeFBShadowDDNL()`.
  - Fullscreen path sets cooperative level `DDSCL_EXCLUSIVE|DDSCL_FULLSCREEN` and may `SetDisplayMode` (with refresh fallback).
  - Shadow surface created as `DDSCAPS_OFFSCREENPLAIN | DDSCAPS_SYSTEMMEMORY`; framebuffer pointer exported via `pScreenInfo->pfb`.
  - Damage updates in `winShadowUpdateDDNL()` choose per-rect blits vs clipped extents blit based on `dwClipUpdatesNBoxes`.
  - Expose repaint/recovery in `winBltExposedRegionsShadowDDNL()` handles `DDERR_SURFACELOST` retries (`WIN_REGAIN_SURFACE_RETRIES`).
  - Colormap pipeline via DirectDraw palettes (`winCreateColormapShadowDDNL`, `winInstallColormapShadowDDNL`, etc.).
  - `winSetEngineFunctionsShadowDDNL()` wires all engine hooks into `winPrivScreen`.
- **Dependencies:** DirectDraw COM interfaces (`IDirectDraw4`, `IDirectDrawSurface4`, `IDirectDrawClipper`, palettes), Win32 paint/DC APIs, X damage/shadow/fb framework.
- **Integration role:** One selectable rendering backend used by generic init logic in `winscrinit.c`.
- **Risks:**
  - Multiple failure paths can leak partially created COM objects if not perfectly paired.
  - Legacy DirectDraw behavior differs across drivers/Wine.
  - Uses static capped logging for blit failures (`FAIL_MSG_MAX_BLT`), can hide persistent issues after threshold.
- **Study notes:** Compare with GDI engine to understand why DDNL supports fullscreen mode changes and surface restoration logic.

## `sources/graphics/xserver/hw/xwin/winshadgdi.c`
- **Purpose:** Shadow framebuffer engine using GDI DIBSection + BitBlt.
- **Important symbols/configuration:**
  - Format detection: `winQueryScreenDIBFormat()` + `winQueryRGBBitsAndMasks()` establish bit masks and `dwBitsPerRGB`.
  - Framebuffer allocation: `winAllocateFBShadowGDI()` creates top-down DIB (`biHeight` negative), selects into shadow DC, sets stride from `biSizeImage`.
  - Damage transfer: `winShadowUpdateGDI()` does per-rect or clipped BitBlt; multiwindow path invalidates native windows instead of direct full-screen blit.
  - Expose handlers: `winBltExposedRegionsShadowGDI()` and per-window `winBltExposedWindowRegionShadowGDI()` (including COMPOSITE fast path using window pixmap-backed bitmap).
  - Palette/colormap handling via Win32 logical palettes + DIB color table.
  - `winSetEngineFunctionsShadowGDI()` registers engine function pointers.
- **Dependencies:** Win32 GDI (`CreateDIBSection`, `BitBlt`, palettes, DCs), X damage/shadow/composite hooks, multiwindow HWND enumeration.
- **Integration role:** Default/compatible backend where DirectDraw isn’t used; participates in shared init via function pointer table.
- **Risks:**
  - Palette logic (8bpp) is legacy and fragile on modern systems.
  - Some Wine-specific quirks are tolerated (test blit failure ignored).
  - Composite fallback notes missing “slow path” when pixmap lacks DIB-backed `hBitmap`.
- **Study notes:** Track conditions using `fMultiWindow` and `COMPOSITE` to understand when painting comes from shadow screen vs per-window pixmaps.

## `sources/graphics/xserver/hw/xwin/wintaskbar.c`
- **Purpose:** Minimal COM interop to show/hide a native window on the Windows taskbar via `ITaskbarList`.
- **Important symbols/configuration:**
  - Locally defines `CLSID_TaskbarList`, `IID_ITaskbarList`, and interface vtable (not relying on SDK headers).
  - `winShowWindowOnTaskbar(HWND hWnd, Bool show)` does `CoInitialize` -> `CoCreateInstance` -> `HrInit` -> `AddTab/DeleteTab` -> `Release` -> `CoUninitialize`.
- **Dependencies:** COM runtime, shell taskbar COM class.
- **Integration role:** Helper used by multiwindow/window-management behavior where taskbar visibility is toggled.
- **Risks:**
  - Repeated `CoInitialize/CoUninitialize` per call is heavyweight and sensitive to threading apartment semantics.
  - Local interface definitions may drift from platform headers.
- **Study notes:** Search call sites of `winShowWindowOnTaskbar` to see policy decisions for managed/unmanaged X windows.

## `sources/graphics/xserver/hw/xwin/wintrayicon.c`
- **Purpose:** Creates/deletes tray icon and handles tray icon mouse/menu interactions.
- **Important symbols/configuration:**
  - `winInitNotifyIcon()` populates `NOTIFYICONDATA` with `WM_TRAYICON` callback, icon from `winTaskbarIcon()`, tooltip using `PROJECT_NAME`, `display`, and screen index.
  - `winDeleteNotifyIcon()` removes icon via `Shell_NotifyIcon(NIM_DELETE)` and destroys cached `HICON`.
  - `winHandleIconMessage()` handles:
    - left click: foreground window,
    - left double click: exit dialog,
    - right click: build popup menu (`IDM_TRAYICON_MENU`), toggle/check items (`ID_APP_HIDE_ROOT`, `ID_APP_MONITOR_PRIMARY`), inject custom root menu, show with `TrackPopupMenuEx`.
- **Dependencies:** Win32 shell/menu APIs, resource IDs (`winresource.h`), prefs/clipboard globals (`g_fClipboard`, `fPrimarySelection`), custom menu setup.
- **Integration role:** User-facing control surface for XWin runtime actions.
- **Risks:**
  - Menu state depends on global flags; stale states possible if not synchronized.
  - Reliance on `WM_NULL` post-menu workaround indicates event-order sensitivity.
- **Study notes:** Pair with `winwndproc.c` (`WM_TRAYICON`, `WM_COMMAND`) for full command flow.

## `sources/graphics/xserver/hw/xwin/winvalargs.c`
- **Purpose:** Validates command-line screen/mode option combinations before server startup.
- **Important symbols/configuration:**
  - `isEveryScreenExplicit()` enforces contiguous explicit screen specs from screen 0.
  - `winValidateArgs()` rejects invalid combinations:
    - `-multiwindow` with `-rootless`,
    - XDMCP with multiwindow unless screen 0 is “normal,”
    - fullscreen with rootless/multiwindow or with scroll/resize/nodecoration/lesspointer,
    - `-refresh`/`-depth` unless fullscreen,
    - `-nodecoration` with rootless/multiwindow.
  - Overrides `-swcursor` off when `-multiwindow -compositewm`.
- **Dependencies:** Global runtime option state (`g_ScreenInfo[]`, `g_iNumScreens`, `g_fXdmcpEnabled`, `g_fSoftwareCursor`), logging helpers.
- **Integration role:** Early guardrail preventing unsupported runtime topologies from reaching init paths.
- **Risks:** Hardcoded policy matrix can diverge from actual capability over time; error strings include minor typo (“specific” vs “specified”).
- **Study notes:** Useful map of supported operating modes; compare against checks in `winrandr.c` and `winwndproc.c`.

## `sources/graphics/xserver/hw/xwin/winwakeup.c`
- **Purpose:** X server wakeup hook that pumps one Windows message per wake cycle.
- **Important symbols/configuration:**
  - `winWakeupHandler()` uses `PeekMessage(..., PM_REMOVE)` and routes dialog messages via `IsDialogMessage` for depth/exit/about dialogs; otherwise `DispatchMessage`.
- **Dependencies:** Win32 message queue, global dialog HWNDs.
- **Integration role:** Bridge from X event loop into Win32 GUI event processing.
- **Risks:** Processes only one message per wakeup; heavy message bursts could lag unless wakeups are frequent.
- **Study notes:** Complements `winWindowProc`; this is the entry point that feeds it.

## `sources/graphics/xserver/hw/xwin/winwindow.c`
- **Purpose:** Rootless-mode window wrapper logic and shape-to-region synthesis for native window clipping.
- **Important symbols/configuration:**
  - Wrapper funcs (`winCreate/Destroy/Position/...Rootless`) unwrap underlying screen ops, call original, rewrap, then update region/state.
  - `winSetShapeRootless()` updates per-window shape region and recomputes aggregate rootless region.
  - `winReshapeRootless()` converts X bounding shape (`wBoundingShape`) for top-level windows into Windows `HRGN` (union of rects), stored in `winPrivWinRec.hRgn`.
  - `winUpdateRgnRootless()` walks window tree (`WalkTree` + `winAddRgn`) and applies combined region to screen HWND via `SetWindowRgn`.
- **Dependencies:** X window tree/region APIs (`WalkTree`, `Region*`, `wBoundingShape`), Win32 region APIs.
- **Integration role:** Makes rootless X mode map shaped/mapped X windows into a single host window region.
- **Risks:**
  - Region recomputation on many window operations can be expensive.
  - Careful ownership of `HRGN` is required to avoid leaks/dangling handles.
  - Only top-level windows contribute shaped regions in `winReshapeRootless`.
- **Study notes:** Cross-reference with rootless function-pointer wrapping in `winscrinit.c`.

## `sources/graphics/xserver/hw/xwin/winwindow.h`
- **Purpose:** Shared declarations/constants for XWin native window integration and multiwindow WM messaging.
- **Important symbols/configuration:**
  - String constants for class/title/property names (`WINDOW_CLASS`, `WIN_SCR_PROP`, `WIN_WINDOW_PROP`, etc.).
  - `winPrivWinRec` private per-X-window structure (`hRgn`, `hWnd`, `fXKilled`, etc.).
  - `winWMMessageRec` IPC-like message struct for WM thread coordination.
  - Custom WM message IDs (`WM_WM_MOVE`, `WM_WM_SIZE`, ...).
  - Motif hints subset (`MwmHints`) and decoration flags.
  - Prototypes for WM/taskbar/app-ID helpers (`winInitWM`, `winShowWindowOnTaskbar`, etc.).
- **Dependencies:** Included across xwin modules; contracts with multiwindow WM thread modules.
- **Integration role:** Interface boundary between core XWin code and multiwindow/native window manager components.
- **Risks:** Global string/property names are ABI-like contracts; changes can break inter-module communication.
- **Study notes:** Useful index for finding property usage and cross-thread message flow.

## `sources/graphics/xserver/hw/xwin/winwndproc.c`
- **Purpose:** Central Win32 window procedure for XWin top-level window; routes UI, input, resize, display-change, tray/menu, and activation messages into X server behavior.
- **Important symbols/configuration:**
  - Maintains static cached pointers (`s_pScreenPriv`, `s_pScreenInfo`, `s_pScreen`) resolved from window property `WIN_SCR_PROP`.
  - Handles `WM_CREATE` setup of window property and tray icon; tracks `TaskbarCreated` message for tray re-add.
  - `WM_DISPLAYCHANGE`: depth-change handling (`fBadDepth`, dialogs, minimize), RandR-driven resize for rootless/multiwindow monitor-sized screens, or DD primary-surface recreate path.
  - Resize/scroll path:
    - `WM_SIZE` updates scrollbars and offsets for `resizeWithScrollbars`,
    - `WM_EXITSIZEMOVE` triggers RandR resize for `resizeWithRandr`.
  - Paint/palette path delegates to engine hooks (`pwinBltExposedRegions`, `pwinRedrawScreen`, `pwinRealizeInstalledPalette`).
  - Input path maps mouse/keyboard/timers/wheel to X input queue (`winEnqueueMotion`, `winSendKeyEvent`, `winMouseButtonsHandle`, `winMouseWheel`), with software cursor and focus/hook management.
  - Command path handles tray/menu actions (`ID_APP_*`) and graceful shutdown (`WM_GIVEUP`, `WM_CLOSE`).
- **Dependencies:** Heavy Win32 API usage, engine hook table from screen privates, clipboard/prefs/global config, RandR resize helper (`winDoRandRScreenSetSize`), X input subsystems.
- **Integration role:** Main event translation layer between Windows message model and X server internals.
- **Risks:**
  - Large monolithic switch with many mode-conditional branches; regression risk is high.
  - Static cached privates in wndproc rely on property correctness and handle changes.
  - Fullscreen/depth-change and multi-monitor behavior contains policy assumptions and TODO/FIXME notes.
- **Study notes:** Prioritize reading together with `winwakeup.c`, `winscrinit.c`, and engine files to understand full event-to-render path.

