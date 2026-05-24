# Research: sources/gaming/wine/programs/view/view.manifest

Source group: `group-020438-992cbb4e67f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/view/Makefile.in`
- **Purpose**: Build definition for Wine `view.exe` (metafile viewer utility).
- **Important symbols/configuration**:
  - `MODULE = view.exe`
  - `IMPORTS = comdlg32 user32 gdi32 comctl32`
  - `EXTRADLLFLAGS = -mwindows -municode` (GUI subsystem + Unicode entrypoint)
  - `SOURCES = view.c view.rc`
- **Dependencies**: Win32 UI/dialog/graphics/control DLLs via Wine import libs.
- **Integration role**: Wires source + resources into Wine programs build graph as a standalone GUI app.
- **Risks**: Minimal, but import list must stay aligned with actual API usage to avoid link/runtime drift.
- **Study notes**: Good starting point to confirm binary shape (GUI Unicode app) before tracing runtime behavior in `view.c`.

### `sources/gaming/wine/programs/view/resource.h`
- **Purpose**: Central numeric IDs for strings, icon, and menu commands shared by C and RC files.
- **Important symbols/configuration**:
  - String IDs: `IDS_DESCRIPTION`, `IDS_OPEN_META_STRING`
  - Menu command IDs: `IDM_OPEN`, `IDM_EXIT`, pan/scale commands
  - `IDI_APPICON` defined but not used in current `view.c` window class icon setup.
- **Dependencies**: Includes `windef.h`, `winuser.h`; consumed by `view.c` and `view.rc`.
- **Integration role**: Contract layer between resources and message handling (`WM_COMMAND` switch).
- **Risks**: ID collisions or stale IDs can silently misroute commands.
- **Study notes**: Map each `IDM_*` to `WndProc` branches to understand feature surface quickly.

### `sources/gaming/wine/programs/view/view.c`
- **Purpose**: Main Win32 program logic for opening and rendering WMF/EMF files, including Aldus Placeable WMF support and panning/scaling.
- **Important symbols/configuration**:
  - Globals: `hmf`, `enhmf`, `isAldus`, `isEnhanced`, `width/height`, `deltax/deltay`
  - Format detection: `FileIsEnhanced()`, `FileIsPlaceable()`
  - Placeable loader: `GetPlaceableMetaFile()` with `APMFILEHEADER` and checksum validation (`APMHEADER_KEY`)
  - UI flow: `FileOpen()`, `DoOpenFile()`, `UpdateWindowCaption()`, `WndProc()`
  - Entrypoint: `wWinMain()` + `HandleCommandLine()`
- **Dependencies**:
  - Win32 APIs from `user32/gdi32/comdlg32/comctl32/kernel32`
  - Resource IDs from `resource.h`
- **Integration role**: Implements `view.exe` behavior expected by Wine’s program set: lightweight viewer for metafile formats with menu-driven controls.
- **Risks**:
  - Resource lifetime: previous `hmf/enhmf` objects are not explicitly deleted when reopening files (potential leaks over repeated opens).
  - Command-line quote handling is simplistic (`cmdline[lstrlenW(cmdline)-1]=0` after leading quote) and assumes trailing quote exists.
  - Mixed ANSI/Unicode in checksum error path (`MessageBoxA` + `sprintf`) is inconsistent with Unicode app.
  - Uses old `InitCommonControls()` API; acceptable but legacy.
- **Study notes**:
  - Rendering path split: EMF uses `PlayEnhMetaFile` to client rect; WMF uses map mode/extents + `PlayMetaFile`.
  - Placeable WMF dimensions are converted from bbox/inch to device pixels via `LOGPIXELSX/Y`.
  - Menu panning manipulates viewport origin only; no zoom abstraction beyond “scale to window”.

### `sources/gaming/wine/programs/view/view.manifest`
- **Purpose**: Application manifest enabling Common Controls v6 and DPI awareness.
- **Important symbols/configuration**:
  - Assembly identity: `Wine.View`
  - Dependency: `Microsoft.Windows.Common-Controls` v6
  - `<dpiAware>true</dpiAware>`
- **Dependencies**: Loaded as RT_MANIFEST resource from `view.rc`.
- **Integration role**: Controls visual styles and DPI behavior at process startup without code changes.
- **Risks**: `dpiAware=true` can expose scaling/layout edge cases in apps with manual pixel math (relevant here due to viewport and size calculations).
- **Study notes**: Pair manifest DPI settings with `GetDeviceCaps`/client-rect usage in `view.c` when analyzing rendering accuracy on HiDPI.

### `sources/gaming/wine/programs/view/view.rc`
- **Purpose**: Defines UI resources (menu, strings, manifest embedding) for `view.exe`.
- **Important symbols/configuration**:
  - `VIEW MENU` with File and Pan actions mapped to `IDM_*`
  - `STRINGTABLE` entries for window caption and file filter label
  - `1 RT_MANIFEST view.manifest`
- **Dependencies**: Includes `resource.h`; consumed by `view.c` through `LoadStringW` and command IDs.
- **Integration role**: Provides user-visible command surface and localizable text for runtime logic.
- **Risks**: Hardcoded English resources only in this file; localization depends on PO pipeline (`#pragma makedep po`) and external translations.
- **Study notes**: RC confirms the app’s feature scope is intentionally narrow: open, exit, scale-to-window, and directional pan.

