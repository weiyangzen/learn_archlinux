# Research: sources/gaming/wine/programs/regedit/regedit.manifest

Source group: `group-020400-f7fdbb192b9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/regedit/Makefile.in`
- Purpose: Build definition for Wine’s `regedit.exe` module.
- Important symbols/configuration: `MODULE=regedit.exe`, `EXTRADLLFLAGS=-mwindows -municode`, explicit `SOURCES` list, version metadata fields.
- Dependencies: direct imports `advapi32`, `shcore`; delay-load imports include `shlwapi`, `shell32`, `comdlg32`, `comctl32`, `user32`, `gdi32`.
- Integration role: wiring point that ties UI, registry logic, resources, manifest, and icons into one Windows GUI binary.
- Risks/study notes: delay-import failures can surface at runtime if code paths hit unavailable DLLs/APIs.

### `sources/gaming/wine/programs/regedit/about.c`
- Purpose: Implements About dialog launch.
- Important symbols/configuration: `ShowAboutBox(HWND)`, `IDI_REGEDIT`, `IDS_APP_TITLE`, global `hInst`.
- Dependencies: `ShellAboutW`, `LoadImageW`, `LoadStringW`; includes `main.h`.
- Integration role: invoked from Help menu (`ID_HELP_ABOUT` path in frame command handling).
- Risks/study notes: fixed 64-char title buffer; icon load assumes resource availability.

### `sources/gaming/wine/programs/regedit/bin.ico`
- Purpose: Binary icon asset for “binary value” list/tree visuals.
- Important symbols/configuration: resource-linked as `IDI_BIN` in `.rc`.
- Dependencies: consumed by resource compiler and loaded via `LoadImageW`.
- Integration role: used by list view image list to represent non-string/binary-like registry types.
- Risks/study notes: opaque binary blob; functional risk is mainly missing/corrupt resource causing icon load failure.

### `sources/gaming/wine/programs/regedit/childwnd.c`
- Purpose: Child window controller for split-pane tree/list interaction and related input handling.
- Important symbols/configuration: global `g_pChildWnd`; split bar state `last_split`; persistence keys `LastKey` under `HKCU\Software\Microsoft\Windows\CurrentVersion\Applets\Regedit`.
- Dependencies: tree/list helper APIs (`CreateTreeView`, `RefreshListView`, `GetItemPath`, `FindPathInTree`, `RenameKey`, `RenameValue`, etc.), Win32 windowing/controls.
- Integration role: central event hub for pane focus, selection sync, context menus, resizing, splitter dragging, and key/value rename flow.
- Risks/study notes: heavy global-state coupling; many malloc/free paths (`CombinePaths`, path helpers) require careful ownership tracking; potential UX edge cases around splitter capture/cancel logic.

### `sources/gaming/wine/programs/regedit/computer.ico`
- Purpose: Binary icon asset for root computer node.
- Important symbols/configuration: resource-linked as `IDI_ROOT`.
- Dependencies: resource loading via `LoadImageW`.
- Integration role: tree root visual identity.
- Risks/study notes: same asset-integrity risk profile as other ICO resources.

### `sources/gaming/wine/programs/regedit/edit.c`
- Purpose: Registry edit/create/delete/rename operations and edit dialog procedures.
- Important symbols/configuration: `struct edit_params`; `ModifyValue`, `CreateKey`, `CreateValue`, `DeleteKey`, `DeleteValue`, `RenameKey`, `RenameValue`; static `isDecimal` for DWORD/QWORD edit base mode.
- Dependencies: registry APIs (`Reg*`), shell helpers (`SHDeleteKeyW`, `SHCopyKeyW`), dialog/control APIs, custom hex editor messages `HEM_SETDATA/GETDATA`.
- Integration role: business-logic layer called from frame/child command handlers to mutate registry and refresh UI state.
- Risks/study notes: manual memory and conversion paths are complex (MULTI_SZ normalization, binary buffers, numeric parsing); `isDecimal` is module-global (not per-dialog instance), so reentrancy/thread-safety is limited.

### `sources/gaming/wine/programs/regedit/folder.ico`
- Purpose: Binary icon asset for closed registry key/folder state.
- Important symbols/configuration: resource-linked as `IDI_CLOSED_FILE`.
- Dependencies: loaded by UI image-list/tree code.
- Integration role: visual state for non-expanded key nodes.
- Risks/study notes: asset-only; corruption/missing resource affects UI fidelity.

### `sources/gaming/wine/programs/regedit/folderopen.ico`
- Purpose: Binary icon asset for open registry key/folder state.
- Important symbols/configuration: resource-linked as `IDI_OPEN_FILE`.
- Dependencies: loaded by UI image-list/tree code.
- Integration role: visual state for expanded key nodes.
- Risks/study notes: asset-only; must stay paired semantically with closed-folder icon.

### `sources/gaming/wine/programs/regedit/framewnd.c`
- Purpose: Main frame window command routing, menu state management, import/export/find/favorites workflows.
- Important symbols/configuration: favorites key path (`...\\Regedit\\Favorites`), search globals (`searchString`, `searchMask`), file dialog buffers, command dispatcher `_CmdWndProc`.
- Dependencies: child window globals, edit/list/tree helpers, common dialogs (`GetOpenFileNameW`, `GetSaveFileNameW`, print dialog), registry APIs.
- Integration role: top-level UI controller connecting menus/accelerators to data operations and child-pane behaviors.
- Risks/study notes: large monolithic command handler; dynamic menu mutation and favorites enumeration rely on registry consistency; several FIXME/unimplemented branches (printing details, some errors).

### `sources/gaming/wine/programs/regedit/hexedit.c`
- Purpose: Custom `HexEdit` control implementation used for binary registry value editing.
- Important symbols/configuration: `HEXEDIT_INFO` state struct; custom messages `HEM_SETDATA`, `HEM_GETDATA`; class name `"HexEdit"`.
- Dependencies: low-level Win32 painting/input/caret/scroll APIs; registered by `HexEdit_Register`.
- Integration role: embedded in `IDD_EDIT_BINARY` dialog to edit raw bytes.
- Risks/study notes: TODOs explicitly note missing selection/copy-paste/mouse hit-testing completeness; extensive manual buffer/caret math increases bug surface.

### `sources/gaming/wine/programs/regedit/listview.c`
- Purpose: Registry value list view creation, population, formatting, sorting, and item data lifetime management.
- Important symbols/configuration: globals `g_columnToSort`, `g_invertSort`, `g_currentPath`, `g_currentRootKey`; `LINE_INFO` payload in `lParam`; `RefreshListView`, `AddEntryToList`, `format_value_data`.
- Dependencies: Win32 list-view APIs, registry APIs for value enumeration, `RtlUlongByteSwap` for big-endian DWORD display.
- Integration role: right-pane data model/presentation layer tied to tree selection and edit operations.
- Risks/study notes: ownership-sensitive dynamic allocations for names/values per row; sorting on “Data” column is marked FIXME; default-value row is special-cased across flows.

### `sources/gaming/wine/programs/regedit/main.c`
- Purpose: GUI entry point and application bootstrap.
- Important symbols/configuration: `wWinMain`, class registration for frame/child windows, globals (`hInst`, `hFrameWnd`, menus/status bar), `reg_class_namesW`, `ProcessCmdLine` gate.
- Dependencies: frame/child wndprocs, hexedit registration, common controls, WOW64 APIs.
- Integration role: initializes resources/UI loop; if CLI args are handled by `ProcessCmdLine`, exits early; on WOW64 may relaunch system `C:\windows\regedit.exe`.
- Risks/study notes: WOW64 redirection/relaunch path alters runtime behavior significantly; clipboard format placeholder string is marked TODO.

### `sources/gaming/wine/programs/regedit/main.h`
- Purpose: Shared public header for regedit modules.
- Important symbols/configuration: window/control IDs, constants (`SPLIT_WIDTH`, `MAX_NEW_KEY_LEN`, `KEY_MAX_LEN`), search/option enums, `ChildWnd` and `LINE_INFO`, extern globals, cross-module prototypes.
- Dependencies: `resource.h`, standard C headers, Win32 types.
- Integration role: contract boundary connecting UI modules, registry logic, parser/export/import helpers.
- Risks/study notes: exposes many globals, indicating tight coupling; some declared APIs/options may be partially implemented elsewhere.

### `sources/gaming/wine/programs/regedit/regedit.c`
- Purpose: Command-line mode parser and action executor (import/export/delete); message output utilities.
- Important symbols/configuration: `ProcessCmdLine`, `PerformRegAction`, `REGEDIT_ACTION`, `silent` flag, `output_message`/`usage`.
- Dependencies: `CommandLineToArgvW`, file APIs, registry import/export/delete helpers from `regproc.c`, Wine debug/message macros.
- Integration role: decides CLI-vs-GUI path before GUI startup; performs batch registry operations.
- Risks/study notes: behavior differs by switches; `/S` affects output style/localization in this implementation; always exits with code 0 via `error_exit()` for compatibility.

### `sources/gaming/wine/programs/regedit/regedit.ico`
- Purpose: Primary application icon resource (multi-image ICO; includes multiple resolutions/bit depths).
- Important symbols/configuration: linked as `IDI_REGEDIT`.
- Dependencies: loaded for window/class icons and About dialog icon usage.
- Integration role: branding/identification in shell/window chrome.
- Risks/study notes: large binary payload; mismatch/corruption mainly impacts UX, not core logic.

### `sources/gaming/wine/programs/regedit/regedit.man.in`
- Purpose: Manpage template for CLI usage/docs.
- Important symbols/configuration: documents switches (`-E`, `-D`, `-S`, `-V`, `-L`, `-R`, `-?`, `-C`) and links to Wine docs/bug tracker.
- Dependencies: packaging/doc generation pipeline (`@PACKAGE_STRING@` substitution).
- Integration role: user-facing documentation complementing `ProcessCmdLine`.
- Risks/study notes: may drift from code behavior (some options documented as ignored/unimplemented).

### `sources/gaming/wine/programs/regedit/regedit.manifest`
- Purpose: Windows application manifest.
- Important symbols/configuration: common-controls v6 dependency; `<dpiAware>true</dpiAware>`.
- Dependencies: embedded as RT_MANIFEST via `.rc`.
- Integration role: enables themed controls and DPI behavior at runtime.
- Risks/study notes: DPI config is simple (`true`), not per-monitor-v2; may limit high-DPI fidelity on modern setups.

### `sources/gaming/wine/programs/regedit/regedit.rc`
- Purpose: Central resource script for menus, strings, dialogs, accelerators, icons, and embedded manifest.
- Important symbols/configuration: `IDR_REGEDIT_MENU`, `IDR_POPUP_MENUS`, dialog templates (`IDD_EDIT_*`, find/favorites/export), command-line string table (`STRING_*`), accelerators (`Ctrl+F`, `F2`, `F3`, `F5`, etc.), icon bindings.
- Dependencies: `resource.h`, icon/manifest files, localization infrastructure (`#pragma makedep po`).
- Integration role: drives nearly all UI text/layout and command IDs used by C modules.
- Risks/study notes: high coupling between numeric resource IDs and code paths; any ID/string mismatch breaks menu dispatch, tooltips, or dialogs quickly.

