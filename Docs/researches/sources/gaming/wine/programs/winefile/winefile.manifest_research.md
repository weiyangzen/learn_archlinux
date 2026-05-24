# Research: sources/gaming/wine/programs/winefile/winefile.manifest

Source group: `group-020452-e4f86c01ebe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/winefile/Makefile.in`
- **Purpose:** Build definition for `winefile.exe`.
- **Important config/symbols:**  
  - `MODULE = winefile.exe`  
  - `IMPORTS = uuid shell32 comdlg32 comctl32 ole32 mpr version user32 gdi32 advapi32 shlwapi`  
  - `EXTRADLLFLAGS = -mwindows -municode` (GUI subsystem + Unicode entry points)  
  - `SOURCES = winefile.c winefile.man.in winefile.rc winefile.svg`
- **Dependencies:** Wine build system + listed Win32 DLL imports.
- **Integration role:** Declares compile/link inputs and runtime import surface for Winefile.
- **Risks/study notes:** Import list is broad; shell/COM/UI coupling is intentional and high.

## FILE: `sources/gaming/wine/programs/winefile/drivebar.bmp`
- **Purpose:** Bitmap strip used by drive toolbar (`IDB_DRIVEBAR`).
- **Important config/symbols:** BMP appears to be small indexed image (~`96x13`, 4bpp palette) matching 16x13 drive icons.
- **Dependencies:** Loaded from resources by `CreateToolbarEx(..., IDB_DRIVEBAR, ...)`.
- **Integration role:** Visual icons for shell namespace + drive-type buttons.
- **Risks/study notes:** Legacy paletted bitmap; edits should preserve strip layout/icon order expected by code.

## FILE: `sources/gaming/wine/programs/winefile/images.bmp`
- **Purpose:** Main image list bitmap (`IDB_IMAGES`) for file/folder/item glyphs.
- **Important config/symbols:** Indexed BMP strip (likely `128x13`, 4bpp) used with `ImageList_LoadImageW(..., 16, ...)`.
- **Dependencies:** Mapped to `enum IMAGE` slots in `winefile.h`/`winefile.c`.
- **Integration role:** Core per-row icons in both panes.
- **Risks/study notes:** Icon index order is API contract with `draw_item()`; reordering breaks semantics.

## FILE: `sources/gaming/wine/programs/winefile/resource.h`
- **Purpose:** Central numeric IDs for resources, commands, controls, strings.
- **Important config/symbols:**  
  - Bitmap/icon IDs: `IDB_TOOLBAR`, `IDB_DRIVEBAR`, `IDB_IMAGES`, `IDI_WINEFILE`.  
  - Menu/accelerator IDs: `IDM_WINEFILE`, `IDA_WINEFILE`.  
  - Dialog IDs and control IDs for filter/properties dialogs.  
  - Command ranges include drive commands (`ID_DRIVE_FIRST`..`+0xFF`) and shell button (`ID_DRIVE_SHELL_NS`).
- **Dependencies:** `winefile.rc` and `winefile.c` switch logic.
- **Integration role:** Glue between RC declarations and runtime message dispatch.
- **Risks/study notes:** ID collisions would be high-impact; drive command range is explicitly reserved and relied on in frame command routing.

## FILE: `sources/gaming/wine/programs/winefile/toolbar.bmp`
- **Purpose:** Toolbar icon strip (`IDB_TOOLBAR`) for window commands.
- **Important config/symbols:** Indexed BMP (likely `112x15`, 4bpp), matching toolbar buttons created in `show_frame()`.
- **Dependencies:** `CreateToolbarEx(..., IDB_TOOLBAR, toolbarBtns, ...)`.
- **Integration role:** Visuals for New/Cascade/Tile actions.
- **Risks/study notes:** Width/ordering must match `TBBUTTON` bitmap indices (`0..3` used).

## FILE: `sources/gaming/wine/programs/winefile/winefile.c`
- **Purpose:** Full Winefile application implementation (WinMain, UI, model, shell/fs traversal, commands, dialogs, rendering).
- **Important symbols/configuration:**
  - Data model: `Entry`, `Root`, `Pane`, `ChildWnd`, `WINEFILE_GLOBALS Globals`.
  - Namespaces: `ENTRY_TYPE` (`ET_WINDOWS` vs `ET_SHELL`) for filesystem vs shell PIDL trees.
  - Sorting/filtering: `SORT_ORDER`, `TYPE_FILTER`, `sortFunctions[]`, `pattern_match`.
  - UI architecture: MDI frame (`FrameWndProc`), MDI child split view (`ChildWndProc`), subclassed listboxes (`TreeWndProc`) + header controls.
  - Resource-driven behavior: command IDs and dialogs from `resource.h/.rc`.
  - Shell integration: COM (`IShellFolder`, `IEnumIDList`, `IContextMenu2/3`), `ShellExecuteExW`, PIDL conversion helpers.
  - Persistence: HKCU `Software\Wine\WineFile` window/font settings.
- **Dependencies:** Win32 user/gdi/comctl32/comdlg/shell32/shlwapi/mpr/version APIs, COM allocator and shell folder interfaces, registry, `SHFileOperationW`, `ImageList`.
- **Integration role:** Runtime core linking resources, shell APIs, and two-pane explorer behavior.
- **Risks/study notes:**
  - `display_error()`: `LocalFree(msg)` is called even if `FormatMessageW` fails; `msg` may be uninitialized.
  - `load_registry_settings()`: does not check `RegOpenKeyExW` result before `RegQueryValueExW` calls.
  - `read_directory_shell()`: sets `entry->bhfi_valid = FALSE` near end after earlier updates, likely discarding computed validity.
  - `find_entry_win()` uses `tolower` on wide chars; non-ASCII correctness is questionable.
  - `pattern_match()` is recursive wildcard matcher; pathological patterns can be expensive.
  - Large global mutable state (`Globals`, context-menu globals, CBT hook globals) increases reentrancy/thread-safety sensitivity.
  - Legacy APIs (`SHFileOperationW`, `WinHelpW`) indicate compatibility-first code path.

## FILE: `sources/gaming/wine/programs/winefile/winefile.h`
- **Purpose:** Shared declarations/constants for Winefile implementation.
- **Important symbols/configuration:**  
  - UI geometry constants (`IMAGE_WIDTH/HEIGHT`, `SPLIT_WIDTH`, `TREE_LINE_DX`).  
  - Control/window IDs (`IDW_*`) and custom messages (`WM_DISPATCH_COMMAND`, `FRM_CALC_CLIENT`).  
  - `enum IMAGE` mapping to image list indices.  
  - `windowOptions` for persisted frame placement.  
  - `WINEFILE_GLOBALS` struct with handles, state, COM pointers, drive buffer.
- **Dependencies:** Win32 headers (`windows.h`, shell headers, commdlg, locale/time).
- **Integration role:** Contract between `winefile.c` and resource/render logic.
- **Risks/study notes:** `Globals` centralizes many responsibilities; changes here ripple across most message paths.

## FILE: `sources/gaming/wine/programs/winefile/winefile.ico`
- **Purpose:** Application icon resource (`IDI_WINEFILE`).
- **Important config/symbols:** Multi-image ICO containing several sizes/bit-depths, including PNG-compressed high-res icon (seen in embedded PNG chunk).
- **Dependencies:** Loaded by frame class registration, About dialog image, and RC icon resource.
- **Integration role:** App identity in window chrome and dialogs.
- **Risks/study notes:** Keep multi-size variants for scaling/HiDPI compatibility.

## FILE: `sources/gaming/wine/programs/winefile/winefile.man.in`
- **Purpose:** Man page template for `winefile` CLI entry.
- **Important symbols/configuration:** Documents synopsis (`winefile path`), Unix/Win32 path examples, WineHQ bug/docs links.
- **Dependencies:** Build-time substitution of `@PACKAGE_STRING@`.
- **Integration role:** User-facing documentation in packaged Wine tools.
- **Risks/study notes:** Dated wording (“early Microsoft Windows explorer”) but functionally accurate.

## FILE: `sources/gaming/wine/programs/winefile/winefile.manifest`
- **Purpose:** Windows assembly manifest for executable runtime behavior.
- **Important symbols/configuration:**  
  - Common controls v6 dependency (`Microsoft.Windows.Common-Controls`), enabling modern control theming.  
  - `<dpiAware>true</dpiAware>`.
- **Dependencies:** Embedded via RC as `RT_MANIFEST`.
- **Integration role:** Affects control visual style and DPI behavior at process startup.
- **Risks/study notes:** Declares DPI awareness but app uses many fixed pixel metrics; practical scaling quality may still vary.

## FILE: `sources/gaming/wine/programs/winefile/winefile.rc`
- **Purpose:** Resource script defining menus, dialogs, strings, accelerators, and embedded assets.
- **Important symbols/configuration:**
  - Main menu `IDM_WINEFILE` with File/Disk/View/Options/Window/Help command mapping.
  - Dialog templates: destination select, file-type filter, properties.
  - String tables: app labels, column names, free-space format, not-implemented text.
  - Accelerators: F1/F5/F7/F8/Delete/Enter/Alt+Enter/Ctrl+Shift+S/Ctrl+`+`.
  - Embeds manifest/icon/bitmaps (`winefile.manifest`, `winefile.ico`, `toolbar.bmp`, `drivebar.bmp`, `images.bmp`).
- **Dependencies:** `resource.h` IDs; message handling in `winefile.c`.
- **Integration role:** Declarative UI + localized strings + assets consumed at runtime.
- **Risks/study notes:** Several commands are defined but still routed to “Not yet implemented” paths in code.

## FILE: `sources/gaming/wine/programs/winefile/winefile.svg`
- **Purpose:** Source artwork/sprite sheet for Winefile icon assets (multiple sizes, vector + embedded raster data).
- **Important symbols/configuration:**  
  - Inkscape-authored SVG with gradients/filters and grouped icon compositions.  
  - Includes embedded base64 PNGs for 16/32/48 variants and large rendered icon area.
- **Dependencies:** Listed as source in `Makefile.in`; likely used for asset generation/maintenance rather than direct runtime load.
- **Integration role:** Canonical editable icon design source feeding ICO/bitmap resources.
- **Risks/study notes:** Contains substantial editor metadata and embedded raster chunks; diffs can be noisy, and reproducible export settings matter.

