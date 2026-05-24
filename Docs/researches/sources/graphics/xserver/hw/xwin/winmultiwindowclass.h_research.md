# Research: sources/graphics/xserver/hw/xwin/winmultiwindowclass.h

Source group: `group-022495-94c6859cfa76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xwin/wincmap.c`
- **Purpose:** XWin colormap lifecycle and default colormap creation for palettized (<=8bpp) modes; bridges X colormap APIs to Windows palette/DIB APIs.
- **Important symbols/config:** `winSetColormapFunctions()`, `winCreateDefColormap()`, `winGetPaletteDIB()`, `winGetPaletteDD()`, `pScreenPriv->pwin*Colormap` engine hooks, `WIN_NUM_PALETTE_ENTRIES`, `DynamicClass`.
- **Dependencies:** X server colormap APIs (`CreateColormap`, `AllocColor`, `WalkTree`, `TellLostMap/TellGainedMap`), Win32 GDI (`GetDIBColorTable`, `SetDIBColorTable`, `GetSystemPaletteEntries`), engine-private callbacks from `win.h`.
- **Integration role:** Central palette control path used by screen init and engine backends (ShadowGDI/DirectDraw); sets `whitePixel/blackPixel` and keeps X/Windows color state aligned.
- **Risks:** `winStoreColors()` indexes with `pdefs[0].pixel + i` (assumes contiguous pixels); early-return leak paths in `winGetPaletteDD()` (DC not always released); some 8-bit/16-bit comparisons look inconsistent in debug checks.
- **Study notes:** Trace engine-specific `pwinCreate/Install/Store/DestroyColormap` implementations to confirm palette synchronization semantics and leak behavior.

## FILE: `sources/graphics/xserver/hw/xwin/winconfig.c`
- **Purpose:** Runtime configuration ingestion (command line + optional XF86Config), keyboard/mouse/file option resolution, generic option parsing utilities.
- **Important symbols/config:** globals `g_cmdline`, `g_winInfo`, `g_xf86configptr`; `winConfigKeyboard()`, `winConfigMouse()`, `winConfigFiles()`; option helpers `winSet*Option()`, `ParseOptionValue()`, `winNameCompare()`.
- **Dependencies:** Xorg parser (`xf86readConfigFile` and related), XKB (`XkbGetRulesDflts`), Win32 keyboard APIs (`GetKeyboardLayoutName`, registry lookup, `SystemParametersInfo`), layout table in `winlayouts.h`.
- **Integration role:** Produces effective input/runtime config consumed by device init (`winkeybd.c`, mouse setup) and server startup.
- **Risks:** Multiple correctness issues visible: use of `from` in `winReadConfigfile()` appears mismatched with `filefrom/dirfrom`; `ParseOptionValue()` has `OPTV_PERCENT` fallthrough and suspect `%` test; `GetBoolValue()` always returns `TRUE`, weakening validation.
- **Study notes:** Validate against upstream/fixed versions; this file likely contains legacy parser bugs and partial/unimplemented layout logic (`configLayout/configImpliedLayout`).

## FILE: `sources/graphics/xserver/hw/xwin/winconfig.h`
- **Purpose:** Public config/types interface for XWin config subsystem.
- **Important symbols/config:** `WinCmdlineRec`, `winInfoRec`, server layout structs (`serverLayoutRec`, `confScreenRec`, etc.), option parsing enums (`OptionValueType`) and `OptionInfoRec`.
- **Dependencies:** `win.h`, optional `xf86Parser.h`, XKB `XkbRMLVOSet`.
- **Integration role:** Shared contract between config parsing (`winconfig.c`) and input/screen initialization modules.
- **Risks:** Duplicates/derives structures from XFree86 internals; drift risk if parser internals evolve.
- **Study notes:** Map which structs are actually populated vs legacy placeholders to reduce maintenance surface.

## FILE: `sources/graphics/xserver/hw/xwin/wincreatewnd.c`
- **Purpose:** Creates top-level XWin Windows windows (fullscreen/windowed), computes work area, and adjusts for auto-hide appbars.
- **Important symbols/config:** `winCreateBoundingWindowFullScreen()`, `winCreateBoundingWindowWindowed()`, `winGetWorkArea()`, `winAdjustForAutoHide()`, `winTaskbarOnScreenEdge()`.
- **Dependencies:** Win32 windowing APIs (`RegisterClassEx`, `CreateWindowExA`, `GetMonitorInfo`, `SHAppBarMessage`, metrics APIs), screen flags in `winScreenInfo`.
- **Integration role:** Core native window bootstrap before rendering/event dispatch; determines viewport sizes used by framebuffer logic.
- **Risks:** Re-registering class without explicit error handling; complex sizing logic with many mode flags can regress multi-monitor/taskbar edge cases.
- **Study notes:** Cross-check with resize/event handlers to confirm `dwWidth/dwHeight` updates stay consistent after user resizes.

## FILE: `sources/graphics/xserver/hw/xwin/wincursor.c`
- **Purpose:** Cursor integration layer: X cursor realization to Win32 `HCURSOR`, cursor visibility/set/move hooks, and mi pointer sprite interception.
- **Important symbols/config:** `winLoadCursor()`, `winSetCursor()`, `winPointerWarpCursor()`, `winInitCursor()`, `winSpriteFuncsRec`, `g_winPointerCursorFuncs`.
- **Dependencies:** X cursor structs (`CursorPtr`), mi pointer (`miPointer*`), Win32 cursor/icon/bitmap APIs.
- **Integration role:** Converts X cursor images (including ARGB path) into native cursors and keeps host cursor state synced with X pointer.
- **Risks:** Some allocations are used immediately (`memset`) without null-check; static first-warp suppression is global state; heavy per-cursor bitmap construction may be expensive.
- **Study notes:** Verify leak/error paths around `CreateIconIndirect`/bitmap handles and behavior under frequent cursor theme changes.

## FILE: `sources/graphics/xserver/hw/xwin/windialogs.c`
- **Purpose:** UI dialogs (Exit, Depth-change warning, About) and URL-like owner-draw controls.
- **Important symbols/config:** `winDisplayExitDialog()`, `winDisplayDepthChangeDialog()`, `winDisplayAboutDialog()`, dialog procs (`winExitDlgProc`, etc.), URL subclassing helpers.
- **Dependencies:** Win32 dialog APIs, shell execute, global prefs (`winprefs`), global dialog handles from `winglobals`.
- **Integration role:** User-facing control/notification path for shutdown and runtime display-depth incompatibility.
- **Risks:** Depth dialog `WM_CLOSE` destroys `g_hDlgAbout` (likely wrong handle); manual subclassing requires careful restore (mostly done).
- **Study notes:** Audit dialog-handle lifecycle globally to prevent stale globals and focus traps.

## FILE: `sources/graphics/xserver/hw/xwin/windisplay.c`
- **Purpose:** Build a usable `DISPLAY` string using whichever transport is actually listening.
- **Important symbols/config:** `winGetDisplayName()`, checks `_XSERVTransIsListening("local"|"inet"|"inet6")`.
- **Dependencies:** Xtrans server internals, global `display` from `opaque.h`, logging via `winDebug`.
- **Integration role:** Provides canonical connection string for helper components/messages.
- **Risks:** Assumes one of local/inet/inet6 must be active; fallback logs “can’t happen”.
- **Study notes:** Confirm callers expect IPv6 string format `::1:<display>.<screen>`.

## FILE: `sources/graphics/xserver/hw/xwin/windisplay.h`
- **Purpose:** Public prototype for display-name helper.
- **Important symbols/config:** `winGetDisplayName(char *szDisplay, unsigned int screen)`.
- **Dependencies:** None beyond C headers and paired `.c`.
- **Integration role:** Small interface used by modules needing server display string.
- **Risks:** Caller must provide buffer >= 512 (implicit contract).
- **Study notes:** Consider replacing magic size with explicit length parameter.

## FILE: `sources/graphics/xserver/hw/xwin/winengine.c`
- **Purpose:** Detect rendering engine availability (GDI/DirectDraw), choose engine per screen mode, and manage DirectDraw dynamic loading.
- **Important symbols/config:** `g_dwEnginesSupported`, `winDetectSupportedEngines()`, `winSetEngine()`, `winGetDDProcAddresses()`, `winReleaseDDProcAddresses()`.
- **Dependencies:** Win32 `LoadLibrary/GetProcAddress`, DirectDraw COM interfaces, screen mode flags (`fFullScreen`, `fMultiWindow`, `dwEnginePreferred`).
- **Integration role:** Central dispatch that selects backend-specific function tables (`winSetEngineFunctionsShadow*`).
- **Risks:** `winGetDDProcAddresses()` returns success on some failure paths (intentional fallback but confusing); strict `FatalError` on unknown engine enum.
- **Study notes:** Follow call chain to confirm backend init gracefully degrades when DirectDraw symbols are absent.

## FILE: `sources/graphics/xserver/hw/xwin/winerror.c`
- **Purpose:** XWin-specific fatal/error output and message box reporting.
- **Important symbols/config:** `OsVendorVErrorF()`, `OsVendorFatalError()`, `winMessageBoxF()`, `g_fSilentFatalError`, `g_pszLogFile`, `g_pszCommandLine`.
- **Dependencies:** Xorg logging (`LogVWrite`, `LogClose`, `LogInit`), pthread mutex for log serialization, Win32 `MessageBox`.
- **Integration role:** Last-resort error UX and diagnostics emission.
- **Risks:** Fatal path UI calls during unstable shutdown; relies on globals being sane enough to format.
- **Study notes:** Check where `g_fSilentFatalError` is toggled to avoid suppressing actionable failures unintentionally.

## FILE: `sources/graphics/xserver/hw/xwin/winglobals.c`
- **Purpose:** Defines most XWin process-wide globals and reset-time reinit helper.
- **Important symbols/config:** screen/global state (`g_ScreenInfo`, `g_dwEnginesSupported`, dialog handles, logging flags, clipboard flags, `g_pmTerminating`).
- **Dependencies:** `win.h`, pthread.
- **Integration role:** Shared mutable state backing many subsystems (input, UI, engine, shutdown).
- **Risks:** High coupling and thread-safety sensitivity; many globals mutated across threads.
- **Study notes:** Track which globals are thread-owned vs lock-protected; candidates for refactor into context structs.

## FILE: `sources/graphics/xserver/hw/xwin/winglobals.h`
- **Purpose:** External declarations for XWin globals and shared function pointer typedefs.
- **Important symbols/config:** externs for logging/auth/dialog/input flags; `winDispatchProcPtr`.
- **Dependencies:** `xwin-config.h`, pthread, Win32/X types.
- **Integration role:** Cross-module visibility layer.
- **Risks:** Header declares symbols not defined here (e.g., `g_iLastScreen`, `g_fButton`) so consistency depends on other compilation units.
- **Study notes:** Useful map for global-state audit.

## FILE: `sources/graphics/xserver/hw/xwin/winkeybd.c`
- **Purpose:** Keyboard device procedure and Windows-to-X key event translation/state synchronization.
- **Important symbols/config:** `winTranslateKey()`, `winKeybdProc()`, `winRestoreModeKeyStates()`, `winIsFakeCtrl_L()`, `winSendKeyEvent()`, `g_winKeyState`.
- **Dependencies:** keymap table in `winkeybd.h`, XKB server internals, Win32 keyboard APIs/messages, queue APIs (`QueueKeyboardEvents`).
- **Integration role:** Primary keyboard event path from Win32 messages into X input pipeline.
- **Risks:** Stateful fake-AltGr heuristics are timing-sensitive; array index safety depends on valid keycode range; focus transitions can produce phantom up/down corrections.
- **Study notes:** Instrument around AltGr/focus restore paths for locale-specific regressions.

## FILE: `sources/graphics/xserver/hw/xwin/winkeybd.h`
- **Purpose:** Static VK-to-X scan-code mapping table and keyboard constants.
- **Important symbols/config:** `g_iKeyMap[]`, `WIN_KEYMAP_COLS=3`, `VK_FN`, includes `winkeynames.h`.
- **Dependencies:** Win32 VK codes, X key symbol constants in `winkeynames.h`.
- **Integration role:** Data-driven translation backing `winTranslateKey()`.
- **Risks:** Static table maintenance burden; many zeros/legacy assumptions; hardware/locale quirks handled ad hoc.
- **Study notes:** Compare unusual entries (e.g., VK_OEM_8 mapping) against modern layouts/devices.

## FILE: `sources/graphics/xserver/hw/xwin/winkeyhook.c`
- **Purpose:** Low-level keyboard hook for intercepting special combos (Alt+Tab/Win keys) and reposting to XWin window.
- **Important symbols/config:** `winKeyboardMessageHookLL()`, `winInstallKeyboardHookLL()`, `winRemoveKeyboardHookLL()`, `g_hhookKeyboardLL`.
- **Dependencies:** Win32 `WH_KEYBOARD_LL`, window property `WIN_WINDOW_PROP`, screen/window priv structs.
- **Integration role:** Optional global keystroke interception path for multiwindow behavior and key ownership.
- **Risks:** Installer always returns `TRUE` even on hook failure; hook runs globally so correctness/perf impact is system-wide.
- **Study notes:** Check failure handling/logging and security/permission constraints on modern Windows.

## FILE: `sources/graphics/xserver/hw/xwin/winkeynames.h`
- **Purpose:** Canonical scan-code and modifier definitions used by XWin keyboard stack.
- **Important symbols/config:** `NUM_KEYCODES`, `MIN/MAX_KEYCODE`, `KEY_*` constants, modifier masks (`NumLockMask`, etc.).
- **Dependencies:** X modifier mask constants.
- **Integration role:** Shared keycode vocabulary across translation and event logic.
- **Risks:** Legacy scancode model comments indicate historical assumptions; modern keyboards/media keys may exceed coverage.
- **Study notes:** Essential reference when debugging raw scan-code mapping anomalies.

## FILE: `sources/graphics/xserver/hw/xwin/winlayouts.h`
- **Purpose:** Mapping table from Windows keyboard layout IDs to XKB model/layout/variant/options.
- **Important symbols/config:** `WinKBLayoutRec`, `winKBLayouts[]` sentinel `{-1,...}`.
- **Dependencies:** Used by `winConfigKeyboard()` in `winconfig.c`.
- **Integration role:** Auto-detect path translating host locale/keyboard type into XKB config defaults.
- **Risks:** Static mapping can lag new Windows locales/layout IDs.
- **Study notes:** Update path likely manual; verify against current Microsoft locale ID lists when extending.

## FILE: `sources/graphics/xserver/hw/xwin/winmessages.h`
- **Purpose:** Debug lookup table for Win32 message ID -> string names.
- **Important symbols/config:** `MESSAGE_NAMES[1024]`, `MESSAGE_NAMES_LEN`.
- **Dependencies:** Consumed only under debug logging (`winmsg.c`).
- **Integration role:** Improves diagnostic readability for message tracing.
- **Risks:** Sparse/null entries and fixed size; stale message naming possible.
- **Study notes:** Low-risk utility; useful for targeted `WIN_DEBUG_*` env-driven tracing.

## FILE: `sources/graphics/xserver/hw/xwin/winmisc.c`
- **Purpose:** Small helpers: bit-counting utility and framebuffer pointer rebind.
- **Important symbols/config:** `winCountBits()`, `winUpdateFBPointer()`.
- **Dependencies:** X screen pixmap update API (`ModifyPixmapHeader`), stride/format macros.
- **Integration role:** Supports engine/framebuffer transitions where shadow buffer address changes.
- **Risks:** `winUpdateFBPointer()` fatally aborts on pixmap header failure.
- **Study notes:** Verify all callers update stride/BPP coherently before rebinding pointer.

## FILE: `sources/graphics/xserver/hw/xwin/winmonitors.c`
- **Purpose:** Enumerate monitors and fetch geometry for a requested monitor ordinal.
- **Important symbols/config:** `QueryMonitor()`, callback `getMonitorInfo()`, `GetMonitorInfoData`.
- **Dependencies:** Win32 `EnumDisplayMonitors`.
- **Integration role:** Supplies monitor placement info for screen/window initialization.
- **Risks:** Ordinal-based monitor selection can be unstable across topology changes.
- **Study notes:** Confirm caller behavior when requested monitor doesn’t exist (`bMonitorSpecifiedExists=FALSE`).

## FILE: `sources/graphics/xserver/hw/xwin/winmonitors.h`
- **Purpose:** Monitor query data struct + function declaration.
- **Important symbols/config:** `struct GetMonitorInfoData`, `QueryMonitor()`.
- **Dependencies:** Win32/XWin types (`Bool`, `HMONITOR`).
- **Integration role:** Shared API between monitor discovery and window/screen setup.
- **Risks:** `bUserSpecifiedMonitor` exists but not set in `QueryMonitor()` shown here (likely set elsewhere).
- **Study notes:** Check full usage to confirm intended semantics of user-specified monitor flag.

## FILE: `sources/graphics/xserver/hw/xwin/winmouse.c`
- **Purpose:** Pointer device initialization and mouse event translation (buttons, wheel, 3-button emulation, motion enqueue).
- **Important symbols/config:** `winMouseProc()`, `winMouseWheel()`, `winMouseButtonsHandle()`, `winMouseButtonsSendEvent()`, `winEnqueueMotion()`, `g_winMouseButtonMap`.
- **Dependencies:** X input queue APIs (`QueuePointerEvents`), XI button/axis property labels, Win32 button/wheel semantics.
- **Integration role:** Core mouse input bridge from Win32 events into X pointer events.
- **Risks:** 3-button emulation timing/state machine complexity; button-map pointer lifetime must align with device lifecycle; subtle wheel delta accumulation behavior.
- **Study notes:** Focus tests on mixed wheel/button events and emulation edge cases under rapid click sequences.

## FILE: `sources/graphics/xserver/hw/xwin/winms.h`
- **Purpose:** Windows/DirectDraw include wrapper and macro hygiene for XWin.
- **Important symbols/config:** `DIRECTDRAW_VERSION`, `WINVER`, `WIN32_LEAN_AND_MEAN`, macro push/pop around `Status`, `ddraw.h`.
- **Dependencies:** Win32 headers and X11 Windows compatibility header.
- **Integration role:** Central compatibility shim to avoid symbol collisions while including DirectDraw APIs.
- **Risks:** Header-order sensitivity; macro side effects if included inconsistently.
- **Study notes:** Keep this include early and consistent in DirectDraw-using modules.

## FILE: `sources/graphics/xserver/hw/xwin/winmsg.c`
- **Purpose:** Logging/message helpers for XWin verbosity levels and Win32 error text formatting.
- **Important symbols/config:** `winErrorFVerb()`, `winDebug()`, `winTrace()`, `winW32Error(Ex)`, debug helper `winDebugWin32Message()`.
- **Dependencies:** Xorg logging APIs, optional `winmessages.h` for message name decoding.
- **Integration role:** Shared diagnostics layer used across nearly all XWin modules.
- **Risks:** Debug message tracing is env-var driven and can be very noisy at runtime.
- **Study notes:** Useful central point for improving structured diagnostics without touching many modules.

## FILE: `sources/graphics/xserver/hw/xwin/winmsg.h`
- **Purpose:** Prototypes/macros for XWin logging interface.
- **Important symbols/config:** `winMsg` alias to `LogMessage`, `winDrvMsg(Verb)` under `XWIN_XF86CONFIG`, `winW32Error`.
- **Dependencies:** X11/Xorg messaging types and printf attributes.
- **Integration role:** Public logging API contract for all xwin source files.
- **Risks:** Macro aliasing (`winMsg`) can obscure call-site behavior.
- **Study notes:** Stable and small; primarily a shared include dependency.

## FILE: `sources/graphics/xserver/hw/xwin/winmsgwindow.c`
- **Purpose:** Hidden message-only-style top-level window thread to receive external/system messages (notably shutdown).
- **Important symbols/config:** `winMsgWindowProc()`, `winCreateMsgWindow()`, `winMsgWindowThreadProc()`, `winCreateMsgWindowThread()`, `WINDOW_CLASS_X_MSG`.
- **Dependencies:** Win32 message loop/threading, pthread mutex `g_pmTerminating`, screen globals.
- **Integration role:** Shutdown coordination path: handles `WM_ENDSESSION`, posts `WM_GIVEUP`, and waits for termination lock release.
- **Risks:** Potential deadlock/hang if termination mutex protocol breaks; thread lifecycle detached/no explicit join.
- **Study notes:** Cross-read with `ddxGiveUp()`/termination unlock site is required to validate shutdown correctness.

## FILE: `sources/graphics/xserver/hw/xwin/winmultiwindowclass.c`
- **Purpose:** Reads ICCCM/X11 window properties from `WindowPtr` for multiwindow integration (class/name/hints/transient/role).
- **Important symbols/config:** `winMultiWindowGetClassHint()`, `winMultiWindowGetWMHints()`, `winMultiWindowGetWMNormalHints()`, `winMultiWindowGetTransientFor()`, `winMultiWindowGetWMName()`, atom helper `AtmWmWindowRole`.
- **Dependencies:** X server window/property internals (`windowstr.h`, `propertyst.h`, atoms).
- **Integration role:** Supplies metadata that native-window manager integration code can use for decoration/taskbar/grouping decisions.
- **Risks:** `memcpy` of hint structs assumes property size is large enough; manual string parsing must handle malformed properties (partially handled).
- **Study notes:** Audit for bounds checks before fixed-size copies to harden against malformed clients.

## FILE: `sources/graphics/xserver/hw/xwin/winmultiwindowclass.h`
- **Purpose:** Declares helper APIs and local copies of WM_HINTS/WM_NORMAL_HINTS wire-format structs.
- **Important symbols/config:** `WinXWMHints`, `WinXSizeHints`, flag defines (`InputHint`, `PMinSize`, etc.), function prototypes.
- **Dependencies:** X types (`Window`, `Pixmap`, `Bool`).
- **Integration role:** Shared type contract for multiwindow property consumers.
- **Risks:** Struct layout assumptions must match marshalled property format; portability-sensitive.
- **Study notes:** Keep in sync with actual ICCCM/Xlib marshalling expectations used by server property storage.

