# Research: sources/gaming/wine/programs/explorer/explorer_private.h

Source group: `group-020357-b9707f38aa1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/explorer/Makefile.in`
- Purpose: Build recipe for `explorer.exe` in Wine’s `programs/explorer` module.
- Important symbols/configuration:
  - `MODULE = explorer.exe`
  - `IMPORTS = rpcrt4 user32 gdi32 advapi32 win32u`
  - `DELAYIMPORTS = comctl32 shell32 oleaut32 ole32 shlwapi`
  - `EXTRADLLFLAGS = -mwindows -municode` (GUI subsystem + Unicode entrypoints)
  - Version metadata: `VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION`
  - Source set: `appbar.c`, `desktop.c`, `explorer.c`, `explorer.rc`, `startmenu.c`, `systray.c`
- Dependencies: Core Win32 APIs plus delayed COM/shell/control libraries to reduce startup load and defer linkage.
- Integration role: Defines the compilation boundary and link-time API surface for all Explorer desktop/taskbar/systray logic.
- Risks: Delay-load failures at runtime if shell/common-controls pieces are unavailable or partially implemented.
- Study notes: Cross-check imported DLLs against runtime `FIXME` hotspots to identify missing behavior vs missing dependencies.

## `sources/gaming/wine/programs/explorer/appbar.c`
- Purpose: In-process service endpoint for `SHAppBarMessage` behaviors, using a hidden message window (`WineAppBar`) and `WM_COPYDATA` IPC.
- Important symbols/configuration:
  - `struct appbar_data`, global `appbars` list, `get_appbar()`
  - `handle_appbarmessage()` for `ABM_*` dispatch
  - `appbar_cliprect()` resolves reserved-edge conflicts by list order
  - `send_poschanged()` emits `ABN_POSCHANGED`
  - `initialize_appbar()` registers class and creates `HWND_MESSAGE` listener
- Dependencies: `shellapi.h` appbar constants, Win32 process/handle APIs (`OpenProcess`, `DuplicateHandle`, `MapViewOfFile`), Wine list/debug helpers.
- Integration role: Supplies appbar coordination for desktop/taskbar clients in Wine explorer process; called from desktop init path.
- Risks:
  - Multiple features are stubbed (`ABM_GETSTATE`, autohide APIs).
  - Conflict resolution is order-dependent and single-monitor oriented.
  - TODOs explicitly note missing fullscreen notifications and monitor/screen-change handling.
- Study notes: Trace `ABM_SETPOS` + `ABM_QUERYPOS` flow first; it defines practical layout behavior.

## `sources/gaming/wine/programs/explorer/desktop.c`
- Purpose: Virtual desktop/root desktop manager plus shell COM server glue (`IShellWindows`, desktop `IWebBrowser2`/`IShellBrowser` facades), launcher rendering, clipboard and display-state helper threads.
- Important symbols/configuration:
  - Desktop mode entry: `manage_desktop(WCHAR *arg)` parses `/desktop` options (`name,widthxheight,driver`)
  - Driver selection: `load_graphics_driver()` with default `"mac,x11,wayland"` and registry fallback
  - Desktop policies/flags from registry:
    - `EnableShell`, `ShowSystray`, `NoDesktop`, `NoTrayItemsDisplay`
  - Launcher subsystem:
    - `initialize_launchers()`, `watch_desktop_folders()`, `.lnk` discovery, icon/title layout metrics
  - Shell integration:
    - `shellwindows_init()` registers `CLSID_ShellWindows`
    - `desktopshellbrowserwindow_init()` creates desktop shell view object
  - Thread helpers: `clipboard_thread`, `display_settings_restorer_thread`
- Dependencies: Heavy Win32 shell/COM surface (`shlobj`, `exdisp`, `IShellView`, `ITypeLib`), registry APIs, display APIs (`EnumDisplayDevices`, `ChangeDisplaySettingsExW`), internal `ntuser`.
- Integration role: Core runtime for Wine virtual desktop sessions; also hosts shell object registration used by explorer windows.
- Risks:
  - Large portions of `IWebBrowser2`/`IShellBrowser` are `E_NOTIMPL` stubs, so shell automation compatibility is partial.
  - Concurrency complexity (folder watcher, display restorer, clipboard manager) with global mutable state.
  - Behavior depends on registry defaults and desktop naming conventions (notably `"root"` and `"shell"` special cases).
- Study notes: Read `manage_desktop()` top-to-bottom first, then map helper subsystems; it is the orchestration spine.

## `sources/gaming/wine/programs/explorer/explorer.c`
- Purpose: Main Explorer window executable path (non-desktop mode): command parsing, window creation, `IExplorerBrowser` host, nav toolbar/path combobox, shell window registration, and selection IPC.
- Important symbols/configuration:
  - Entry: `wWinMain()` -> `parse_command_line()` -> either `manage_desktop()` or `make_explorer_window()`
  - Command options: `/n`, `/e,`, `/cd,`, `/root,`, `/select,`, `/desktop`
  - Window state: `explorer_info` (browser object, PIDL, icon list, `IShellWindows` registration cookie)
  - Events: `IExplorerBrowserEventsImpl_fnOnNavigationComplete()` updates path box, title, and reports navigation to `IShellWindows`
  - Reuse behavior: checks `IShellWindows_FindWindowSW` for existing explorer on same PIDL path
  - IPC: `handle_copydata()` supports `SHOpenFolderAndSelectItems()` style item selection
- Dependencies: COM (`OleInitialize`), shell interfaces (`IExplorerBrowser`, PIDL ops), common controls (`rebar`, `toolbar`, `comboboxex`), `shlwapi`.
- Integration role: User-facing file browser UI process mode; also bridge between shell automation (`IShellWindows`) and concrete window instances.
- Risks:
  - `IExplorerBrowserEventsImpl_fnQueryInterface` always returns `E_NOINTERFACE` (minimal COM contract).
  - Path box and PIDL ownership are complex; leaks/UAF risk if notification sequences change.
  - Message loop and cleanup are mostly manual; sensitive to partial init failures.
- Study notes: Focus on lifecycle checkpoints: create (`make_explorer_window`) -> navigate callbacks -> `WM_DESTROY` teardown.

## `sources/gaming/wine/programs/explorer/explorer.manifest`
- Purpose: Embedded manifest for common-controls v6 and DPI awareness.
- Important symbols/configuration:
  - Dependency on `Microsoft.Windows.Common-Controls` `6.0.0.0`
  - `<dpiAware>true/pm</dpiAware>` (per-monitor DPI aware)
- Dependencies: Side-by-side activation context for visual styles and DPI behavior.
- Integration role: Enables themed controls and high-DPI scaling assumptions used by toolbar/pathbox sizing code.
- Risks: DPI mode mismatch with host environment can still surface layout issues despite manifest declaration.
- Study notes: Pair with runtime `MulDiv(..., LOGPIXELS*, USER_DEFAULT_SCREEN_DPI)` usage in `explorer.c`.

## `sources/gaming/wine/programs/explorer/explorer.rc`
- Purpose: Resource table for UI strings and manifest embedding.
- Important symbols/configuration:
  - English string IDs for window labels, Start menu, exit prompt, desktop title
  - `1 RT_MANIFEST explorer.manifest`
- Dependencies: `resource.h` identifier mapping.
- Integration role: Centralized user-visible text consumed by explorer/systray/startmenu modules.
- Risks: Locale coverage appears minimal here; only explicit English + neutral manifest block.
- Study notes: Any text/UI behavior changes usually require matching updates in `resource.h` and relevant `LoadStringW` callers.

## `sources/gaming/wine/programs/explorer/explorer_private.h`
- Purpose: Internal cross-module interface for explorer subsystem C files.
- Important symbols/configuration:
  - Exposed functions: `manage_desktop`, `initialize_systray`, `initialize_appbar`, `handle_parent_notify`, `do_startmenu`, `menu_wndproc`
- Dependencies: Shared Win32 types (`HWND`, `WPARAM`, `LRESULT`, `WCHAR`).
- Integration role: Glue contract connecting `explorer.c`, `desktop.c`, `systray.c`, `startmenu.c`, and `appbar.c`.
- Risks: No struct-level API abstraction; coupling is procedural and global-state-heavy.
- Study notes: Good index for subsystem entrypoints and ownership boundaries.

## `sources/gaming/wine/programs/explorer/resource.h`
- Purpose: Numeric resource ID definitions for Explorer resources.
- Important symbols/configuration: `IDS_EXPLORER_TITLE` through `IDS_DESKTOP_TITLE` constants.
- Dependencies: Included by C modules and `.rc` file.
- Integration role: Stable identifier contract between compile-time code and resource data.
- Risks: ID drift breaks `LoadStringW` lookups silently at runtime.
- Study notes: Keep IDs append-only when possible to avoid accidental remapping.

## `sources/gaming/wine/programs/explorer/startmenu.c`
- Purpose: Dynamic Start menu construction/execution for Wine desktop taskbar.
- Important symbols/configuration:
  - `menu_item` tree/list model with PIDL composition
  - Folder merge behavior: user + common start menu combined (`user_startmenu.base = &public_startmenu`)
  - Lazy population on `WM_INITMENUPOPUP` via `fill_menu()`
  - Commands: `MENU_ID_RUN` invokes shell32 ordinal 61 Run dialog; `MENU_ID_EXIT` prompts then `ExitWindows`
- Dependencies: Shell folder enumeration/binding (`IShellFolder`, `IEnumIDList`), menu APIs, PIDL helpers.
- Integration role: Called from systray taskbar start button and context menu routing.
- Risks:
  - Uses shell32 ordinals (`RunFileDlg`) which are fragile.
  - Duplicate-name merge logic can be subtle; folder/file collisions are handled asymmetrically.
  - Recursive emptiness checks may be expensive on large trees.
- Study notes: Study PIDL assembly path (`copy_pidls`/`build_pidl`) before altering execution behavior.

## `sources/gaming/wine/programs/explorer/systray.c`
- Purpose: Shell tray implementation: notification icon ingestion, icon windows/tooltips/balloons, optional full taskbar buttons, and host systray docking bridge.
- Important symbols/configuration:
  - Core icon model: `struct icon`, `icon_list`, display states (`HIDDEN`, `DOCKED`)
  - Inbound protocol: `handle_incoming()` decodes custom marshaled `notify_data` from `WM_COPYDATA`
  - Icon lifecycle: `add_icon`, `modify_icon`, `delete_icon`, `show_icon`, `hide_icon`
  - Balloon pipeline: create/show timers, `TTM_TRACKACTIVATE`, queue progression
  - Taskbar mode: `taskbar_buttons` list, owner-draw buttons, start button integration (`do_startmenu`)
  - Init: `initialize_systray(using_root, enable_shell, show_systray, no_tray_items)`
- Dependencies: Win32/user32/comctl32 tooltip/button APIs, `ntuser` private calls (`WINE_SYSTRAY_*`), `startmenu` hooks.
- Integration role: Desktop shell surface for tray icons and task switching; reacts to `handle_parent_notify` from desktop window events.
- Risks:
  - Complex state machine across docked vs standalone modes and visibility policies.
  - Custom interprocess icon bitmap unmarshalling is error-prone; malformed payload handling is basic.
  - Focus/activation and parent switching edge cases can affect UX.
- Study notes: Track three parallel flows separately when reading: icon IPC, rendering/layout, and taskbar-button window management.

