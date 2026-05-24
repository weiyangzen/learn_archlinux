# Research: sources/graphics/xserver/hw/xwin/winmultiwindowwndproc.c

Source group: `group-022496-f4e3b4d3f638`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xwin/winmultiwindowicons.c`
- **Purpose:** Converts X11 icon data (`_NET_WM_ICON`, `WM_HINTS` pixmap/mask) into Win32 `HICON`s and applies per-window large/small icons.
- **Important symbols/config:** `winScaleXImageToWindowsIcon()`, `NetWMToWinIconAlpha()`, `NetWMToWinIconThreshold()`, `NetWMToWinIcon()`, `winXIconToHICON()`, `winUpdateIcon()`, global defaults `g_hIconX/g_hSmallIconX`, override hooks `winOverrideIcon()/winOverrideDefaultIcon()`.
- **Dependencies:** Win32 GDI/User32 (`CreateDIBSection`, `CreateIconIndirect`, `SendMessage(WM_SETICON)`), XCB (`xcb_icccm`, `xcb_image`, atom/property APIs), shared globals (`serverGeneration`, `g_hInstance`).
- **Integration role:** Icon pipeline used by WM update path (property-change driven in WM thread) and by default class/icon initialization for multiwindow top-level windows.
- **Risks:** Complex pixel-format conversions (1/8/16/24/32 bpp) are easy to regress; threshold alpha fallback loses smooth transparency on old/unsupported paths; `SetPixelV` fallback is slow; resource-lifetime correctness is critical (icons/bitmaps/replies).
- **Study notes:** Good reference for `_NET_WM_ICON` parsing safety checks (overflow/malformed bounds) and Win32 icon ownership (`winDestroyIcon` avoids destroying shared/default/override icons).

---

### `sources/graphics/xserver/hw/xwin/winmultiwindowicons.h`
- **Purpose:** Public interface for multiwindow icon lifecycle/update helpers.
- **Important symbols/config:** `winUpdateIcon`, `winInitGlobalIcons`, `winDestroyIcon`, `winSelectIcons`.
- **Dependencies:** `xcb/xcb.h` and Win32 handle types (`HWND`, `HICON`).
- **Integration role:** Consumed by WM code (`UpdateIcon`) and window creation/class registration code.
- **Risks:** Minimal; main concern is callers respecting ownership rules implied by `winDestroyIcon`.
- **Study notes:** API is intentionally small: update/apply/select/destroy only.

---

### `sources/graphics/xserver/hw/xwin/winmultiwindowshape.c`
- **Purpose:** Maps X Shape extension regions onto Win32 window regions for top-level multiwindow windows.
- **Important symbols/config:** `winSetShapeMultiWindow()`, `winReshapeMultiWindow()`, `winUpdateRgnMultiWindow()`, use of `wBoundingShape()` and window privates `hWnd/hRgn`.
- **Dependencies:** X server region API (`RegionCopy/Translate/Rects`) and Win32 region API (`CreateRectRgn`, `CombineRgn`, `SetWindowRgn`).
- **Integration role:** Called after map/shape/style updates so native window clipping matches X bounding shape.
- **Risks:** Region creation/merge path is delicate; “title-bar hack” (`CreateRectRgn` for caption area) is explicitly noted as fragile; early-return error paths need careful audit for temporary resource cleanup.
- **Study notes:** `SetWindowRgn` transfers ownership to the system; code correctly nulls `hRgn` after apply.

---

### `sources/graphics/xserver/hw/xwin/winmultiwindowwindow.c`
- **Purpose:** Core multiwindow DDX window/pixmap glue: creates/destroys native `HWND`s for X top-level windows, keeps geometry/stack/state in sync, and provides DIB-backed pixmaps.
- **Important symbols/config:** Window hooks (`winCreate/Destroy/Map/Unmap/Position/Reparent/Restack...MultiWindow`), native window creators (`winCreateWindowsWindow`, `winDestroyWindowsWindow`, `winUpdateWindowsWindow`), stack sync (`winReorderWindowsMultiWindow`), geometry inverse mapping (`winAdjustXWindow`), pixmap funcs (`winCreatePixmapMultiwindow`, `winDestroyPixmapMultiwindow`, `winModifyPixmapHeaderMultiwindow`).
- **Dependencies:** DIX window ops (`ConfigureWindow`, `FindClientResourcesByType`), Win32 windowing/GDI, multiwindow class/icons modules, GLX flags (`XWIN_GLX_WINDOWS`), screen/window/pixmap privates.
- **Integration role:** Central bridge between X window lifecycle and native Windows window lifecycle; also plugs custom pixmap allocation into screen ops.
- **Risks:** High complexity around bidirectional geometry sync and restacking; style toggles (`WS_OVERLAPPEDWINDOW` then `WS_POPUP`) are subtle; native handle/property validity must be maintained; pixmap ownership (`owned`) and DIB-header memory handling are easy leak/corruption points.
- **Study notes:** This file is the main “state machine” for top-level X windows in multiwindow mode.

---

### `sources/graphics/xserver/hw/xwin/winmultiwindowwm.c`
- **Purpose:** Internal WM implementation using two threads: one consumes WM command queue and applies X actions; one listens to X events and posts WM queue messages.
- **Important symbols/config:** `WMInfoRec`, `WMMsgQueueRec`, `winInitWM()`, `winMultiWindowWMProc()`, `winMultiWindowXMsgProc()`, `winSendMessageToWM()`, `winApplyHints()`, `UpdateName/Icon/Style/State()`, `CheckAnotherWindowManager()`, `g_shutdown`.
- **Dependencies:** pthreads (mutex/cond/thread), XCB + ICCCM + EWMH + Composite, Win32 window APIs, prefs overrides (`winOverrideStyle`, `winOverrideIcon`), shape/icon helpers.
- **Integration role:** Event/control hub between Win32 UI thread/window proc and X server objects/properties/protocols.
- **Risks:** Concurrency correctness is critical (queue waits, shutdown ordering, cross-thread window/property updates); unchecked XCB requests can defer failures; style synthesis from multiple standards (ICCCM/EWMH/Motif + local prefs) is complex and regression-prone.
- **Study notes:** Good place to trace end-to-end: X property change -> queued WM event -> native style/title/icon mutation.

---

### `sources/graphics/xserver/hw/xwin/winmultiwindowwndproc.c`
- **Purpose:** Win32 top-level window procedure for multiwindow mode; translates native input/window messages into X-side actions and WM-thread messages.
- **Important symbols/config:** `winTopLevelWindowProc()`, `ValidateSizing()/ConstrainSize()`, `CheckForAlpha()`, `winRaiseWindow()`, timer-based mouse polling (`WIN_POLLING_MOUSE_TIMER_ID`), globals `winInDestroyWindowsWindow`, `g_fSoftwareCursor`, `g_fKeyboardHookLL`.
- **Dependencies:** Win32 message loop APIs, DIX input helpers (`winEnqueueMotion`, `winMouseButtonsHandle`), WM queue (`winSendMessageToWM`), DWM APIs (`DwmEnableBlurBehindWindow`), multiwindow helpers.
- **Integration role:** Frontline bridge for per-window runtime behavior: focus, move/resize sync, map/unmap/kill, Z-order feedback, paint/input dispatch.
- **Risks:** Message-order sensitivity (WM_MOVE/WM_SIZE/STYLECHANGING/EXITSIZEMOVE), recursion/guard flags, and global static state can cause subtle multiwindow interactions; alpha/composition path uses OS-version-dependent behavior.
- **Study notes:** Key file for debugging user-visible behavior (focus issues, resize constraints, stacking oddities, cursor/input anomalies).

---

### `sources/graphics/xserver/hw/xwin/winos.c`
- **Purpose:** Reports Windows OS version/build and process bitness mode to log.
- **Important symbols/config:** `winOS()`, helper `IsWow64()`.
- **Dependencies:** Win32 version/process APIs (`GetVersionEx`, `IsWow64Process` lookup).
- **Integration role:** Called from startup version logging (`winLogVersionInfo`).
- **Risks:** `GetVersionEx` accuracy depends on app manifest behavior on newer Windows; informational only.
- **Study notes:** Small utility module, useful for diagnostic context in logs.

---

### `sources/graphics/xserver/hw/xwin/winprefs.c`
- **Purpose:** Loads/parses `.XWinrc` preferences and applies runtime customizations: menus, icon overrides, style overrides, reload behavior, command execution.
- **Important symbols/config:** `LoadPreferences()`, `SetupSysMenu()`, `SetupRootMenu()`, `HandleCustomWM_COMMAND()`, `HandleCustomWM_INITMENU()`, `ReloadPrefs()`, icon helpers (`winOverrideIcon`, `winOverrideDefaultIcon`, `winTaskbarIcon`, `LoadImageComma`), global `pref`.
- **Dependencies:** Parser entry `parse_file()`, Win32 menu/process/icon APIs, multiwindow icon/WM integration, optional Cygwin process/path helpers.
- **Integration role:** Policy/config layer influencing WM styling/icon selection and user-visible window/system menus.
- **Risks:** Config-driven command execution (`EXEC`) has security/operational implications; heavy manual allocation/reallocation and reload-time cleanup can leak or dangle if mishandled; path parsing and Windows/Cygwin path conversion are edge-case heavy.
- **Study notes:** Preference reload intentionally clears/rebuilds per-window custom state via enum callbacks and WM icon refresh messages.

---

### `sources/graphics/xserver/hw/xwin/winprefs.h`
- **Purpose:** Declares preference data model, style/menu constants, and public APIs for config-driven customization.
- **Important symbols/config:** `WINPREFS`, `MENUITEM`, `MENUPARSED`, `SYSMENUITEM`, `ICONITEM`, `STYLEITEM`, style flags (`STYLE_*`), command enums (`CMD_*`).
- **Dependencies:** X/Win types (`Bool`, `HWND`, `HICON`), path limits (`PATH_MAX`, `NAME_MAX`).
- **Integration role:** Contract shared by parser (`winprefsyacc.y`), lexer, and runtime application code (`winprefs.c`, WM/style/icon consumers).
- **Risks:** Fixed-size arrays imply truncation risk; callers must respect max lengths and ownership conventions.
- **Study notes:** Useful schema reference when extending `.XWinrc` features.

---

### `sources/graphics/xserver/hw/xwin/winprefslex.l`
- **Purpose:** Lex scanner for `.XWinrc` syntax.
- **Important symbols/config:** Tokenization for keywords (`MENU`, `ICONS`, `STYLES`, etc.), comment handling (`#`, `//`), `STRING` token handling, `parse_file()` entrypoint.
- **Dependencies:** Flex runtime + parser interface (`winprefsyacc.h`), `yyparse()/yylex_destroy()`.
- **Integration role:** Front-end for preferences parser used at startup and reload.
- **Risks:** String lexing is simple (no escape-sequence support in quoted strings), so unusual quoting/content may fail; allocation failures in `makestr()` are fatal.
- **Study notes:** Returns `NEWLINE` tokens explicitly, so grammar is line-structure aware.

---

### `sources/graphics/xserver/hw/xwin/winprefsyacc.y`
- **Purpose:** Bison grammar and semantic actions building `WINPREFS` from `.XWinrc`.
- **Important symbols/config:** Grammar rules for `MENU`, `ICONS`, `STYLES`, `SYSMENU`, `ROOTMENU`, `DEFAULTICON`, `TRAYICON`, `FORCEEXIT`, `SILENTEXIT`; semantic builders (`Open*`, `Add*`, `Close*`).
- **Dependencies:** `winprefs.h` data structures, lexer tokens/values, global `pref`.
- **Integration role:** Converts config text into runtime structures consumed by `winprefs.c` and WM/style/icon logic.
- **Risks:** Realloc-heavy builders without robust OOM recovery; partial parse failures can leave partially populated state; style grammar allows limited combinations by design.
- **Study notes:** Parsing model is append-based and mutable; `LoadPreferences()` zeroes `pref` before parse to avoid stale state.

---

### `sources/graphics/xserver/hw/xwin/winprocarg.c`
- **Purpose:** Command-line argument processor for XWin DDX plus startup logging/screen-default initialization.
- **Important symbols/config:** `ddxProcessArgument()`, `winInitializeScreenDefaults()`, `winInitializeScreens()`, per-screen inheritance via `iLastScreen`, logging helpers `winLogCommandLine()/winLogVersionInfo()`.
- **Dependencies:** Win32 system metrics/monitor APIs, global runtime flags (`g_fCompositeAlpha`, clipboard/auth/XDMCP options, keyboard hooks, GL, host-in-title), prefs icon loader (`LoadImageComma`), monitor query helpers.
- **Integration role:** Primary runtime configuration entrypoint; seeds `g_ScreenInfo` and global behavior before screen init/WM startup.
- **Risks:** Order-dependent option scoping (before vs after `-screen`) can surprise; many `atoi/sscanf` parses with limited validation; malformed/invalid options may call `UseMsg()`/`exit()`.
- **Study notes:** Multiwindow/composite flags set here directly influence later WM/style/alpha/icon behavior across this code group.

