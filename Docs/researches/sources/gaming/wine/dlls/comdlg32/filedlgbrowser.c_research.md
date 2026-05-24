# Research: sources/gaming/wine/dlls/comdlg32/filedlgbrowser.c

Source group: `group-018543-8e9500ea617b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/comdlg32/filedlgbrowser.c`
- **Purpose:** Implements a legacy file dialog shell host object that exposes `IShellBrowser`, `ICommDlgBrowser`, and `IServiceProvider` for Wine’s Explorer-style Open/Save dialogs.
- **Important symbols/configuration:**  
  - `IShellBrowserImpl` (shared COM object + refcount + owner `HWND`).  
  - Navigation core: `IShellBrowserImpl_BrowseObject()` handles `SBSP_RELATIVE`, `SBSP_PARENT`, absolute PIDLs, view replacement, folder state updates, and focus restoration.  
  - Selection/default action hooks: `IShellBrowserImpl_ICommDlgBrowser_OnDefaultCommand`, `_OnStateChange`, `_IncludeObject`.  
  - Service bridge: `IServiceProvider::QueryService` supports `SID_STopLevelBrowser` as a compatibility path.
- **Dependencies:** Shell COM interfaces (`IShellFolder`, `IShellView`, `IDataObject`), PIDL helpers (`IL*`), dialog internals from `filedlgbrowser.h`/`cdlg.h` (`FileOpenDlgInfos`, `FILEDLG95_*`, `SendCustomDlgNotificationMessage`), Win32 window APIs.
- **Integration role:** Sits between shell view and old common dialog UI controls (`Look in`, filename box, toolbar), driving folder changes, filtering, and CDN notifications.
- **Risks:** Many `E_NOTIMPL` methods; behavior gaps vs native shell browser contracts. State transitions are delicate (view/folder/pidl replacement order). Service provider path is marked as hacky.
- **Study notes:** Trace `BrowseObject()` lifecycle first, then `OnStateChange(CDBOSC_SELCHANGE)` and `IncludeObject()` for filtering/selection semantics.

## `sources/gaming/wine/dlls/comdlg32/filedlgbrowser.h`
- **Purpose:** Internal header for legacy file dialog browser implementation and shared dialog state.
- **Important symbols/configuration:**  
  - `FileOpenDlgInfos` central struct (OFN pointers, shell objects, current PIDL/filter, UI handles, hook message IDs, places list).  
  - Dialog property flags: `FODPROP_SAVEDLG`, `FODPROP_USEVIEW`.  
  - Control/resource IDs (`IDC_*`, `IDS_*`) used by comdlg32 dialog code.
- **Dependencies:** Win32 + shell headers (`shlobj.h`, `commdlg.h`, COM base), and external helper functions declared for cross-file linkage.
- **Integration role:** Contract layer between `filedlgbrowser.c` and other `comdlg32` modules.
- **Risks:** Shared mutable state is broad; misuse can cause UI/shell desync or lifetime bugs.
- **Study notes:** Map which fields are owned/released by which module before modifying lifetime or navigation behavior.

## `sources/gaming/wine/dlls/comdlg32/finddlg.c`
- **Purpose:** Implements `FindTextA/W` and `ReplaceTextA/W` modeless dialogs.
- **Important symbols/configuration:**  
  - Global registered messages: `FindReplaceMessage`, `HelpMessage`.  
  - Validation path: `COMDLG32_FR_CheckPartial()` sets extended common-dialog errors.  
  - UI/event handling: `COMDLG32_FindReplaceDlgProc`, `COMDLG32_FR_HandleWMCommand()`.  
  - Internal state bridge: `COMDLG32_FR_Data` copy enables A/W interop while preserving caller struct pointer.
- **Dependencies:** `commdlg.h`, `cderr.h`, dialog resources (`FINDDLGORD`, `REPLACEDLGORD`), owner-window messaging.
- **Integration role:** Sends `FINDMSGSTRING`/`HELPMSGSTRING` notifications to app owner; relies on host app to perform search/replace actions.
- **Risks:** ANSI/Wide conversion edges and buffer-length assumptions; modeless lifetime tied to window prop cleanup on `WM_DESTROY`.
- **Study notes:** Verify flag propagation (`FR_MASK`) and hook behavior (`FR_ENABLEHOOK`) before changing command flow.

## `sources/gaming/wine/dlls/comdlg32/floppy.ico`
- **Purpose:** ICO asset for floppy/drive visuals in dialog UI.
- **Important symbols/configuration:** 16x16, 4bpp icon data.
- **Dependencies:** Loaded by resource system, likely used in places/navigation visuals.
- **Integration role:** Pure presentation resource.
- **Risks:** None in logic; only visual regressions/resource ID mismatch risk.
- **Study notes:** Keep binary format and resource bindings intact when replacing.

## `sources/gaming/wine/dlls/comdlg32/folder.ico`
- **Purpose:** Folder icon asset for comdlg32 UI.
- **Important symbols/configuration:** 16x16, 4bpp icon payload.
- **Dependencies:** Resource compiler/runtime lookup.
- **Integration role:** Visual indicator for folder-related UI elements.
- **Risks:** Resource mismatch can silently degrade icon rendering.
- **Study notes:** Validate `.rc` references when touching icon sets.

## `sources/gaming/wine/dlls/comdlg32/folder2.ico`
- **Purpose:** Alternate folder icon asset variant.
- **Important symbols/configuration:** 16x16, 4bpp icon payload.
- **Dependencies:** Resource mapping in comdlg32 resources.
- **Integration role:** Additional folder-state visual (theme/state specific).
- **Risks:** Same as other icon assets; no code risk.
- **Study notes:** Track exact usage site before deduplicating/replacing.

## `sources/gaming/wine/dlls/comdlg32/fontdlg.c`
- **Purpose:** Implements `ChooseFontA/W` dialog behavior, font enumeration, style/size/charset selection, preview rendering, and hook integration.
- **Important symbols/configuration:**  
  - Entry points: `ChooseFontA`, `ChooseFontW`.  
  - Dialog procs: `FormatCharDlgProcA/W`.  
  - Enumeration and population: `AddFontFamily`, `FontFamilyEnumProc`, `AddFontStyle`, `SetFontSizesToCombo3`.  
  - Charset sample system: `sample_lang_text[]`, `CHARSET_ORDER[256]`.  
  - Owner-draw UI: `CFn_WMMeasureItem`, `CFn_WMDrawItem`, preview paint `CFn_WMPaint`.
- **Dependencies:** GDI font APIs (`EnumFontFamiliesExW`, `CreateFontIndirectW`, metrics), common dialog resources/strings, ANSI<->Unicode conversions.
- **Integration role:** Core font chooser for Win32 apps, including callback hook semantics and result marshaling.
- **Risks:** Complex state transitions in `WM_COMMAND`; many UI paths depend on correct combo item data. A-path alloc/free conversion lifecycle (`CFn_WMDestroy`) is easy to break.
- **Study notes:** Test matrix should include `CF_LIMITSIZE`, `CF_EFFECTS`, `CF_USESTYLE`, ANSI hooks, and invalid size input handling.

## `sources/gaming/wine/dlls/comdlg32/fontpics.bmp`
- **Purpose:** Bitmap strip containing glyph/icon images used by font dialog UI (e.g., TrueType/OpenType markers).
- **Important symbols/configuration:** Loaded into `himlTT` via `ImageList_LoadImageW(..., resource 38, ...)`.
- **Dependencies:** GDI/image list + dialog draw code in `fontdlg.c`.
- **Integration role:** Visual metadata in font-family combo owner-draw entries.
- **Risks:** Resource index/layout changes break icon mapping logic (`idx` selection in draw path).
- **Study notes:** Keep frame order consistent with `CFn_WMDrawItem` expectations.

## `sources/gaming/wine/dlls/comdlg32/hdisk.ico`
- **Purpose:** Hard-disk icon asset for dialog shell UI.
- **Important symbols/configuration:** 16x16, 4bpp icon.
- **Dependencies:** Resource system.
- **Integration role:** Drive visualization in file navigation contexts.
- **Risks:** Visual-only unless resource IDs drift.
- **Study notes:** Coordinate with other drive icons (`floppy`, `network`) for consistent style.

## `sources/gaming/wine/dlls/comdlg32/itemdlg.c`
- **Purpose:** Large implementation of Vista+ Common Item Dialog (`IFileDialog2`, `IFileOpenDialog`, `IFileSaveDialog`) with ExplorerBrowser hosting, event sink forwarding, filtering, validation, and `IFileDialogCustomize` custom controls.
- **Important symbols/configuration:**  
  - Core object: `FileDialogImpl` (interfaces, options, filters, selections/results, UI handles, custom controls, event clients, actctx).  
  - Dialog flow: `create_dialog`, `itemdlg_dlgproc`, `on_default_action`.  
  - Event fan-out wrappers: `events_OnFileOk`, `_OnFolderChanging`, `_OnSelectionChange`, `_OnTypeChange`, `_OnOverwrite`.  
  - Explorer integration: `init_explorerbrowser`, `IExplorerBrowserEvents_*`, `ICommDlgBrowser3_*`.  
  - Custom control subsystem: `customctrl`, `cctrl_item`, container/sink window classes, `IFileDialogCustomize_*`.
- **Dependencies:** COM shell stack (`IExplorerBrowser`, `IShellItem*`, `IShellView`, `IServiceProvider`), shlwapi path helpers, common controls (toolbar/combobox), dialog resources and internal `FILEDLG95_*` helpers.
- **Integration role:** Modern file dialog backend replacing legacy OFN behavior for newer COM-based APIs while still sharing comdlg32 internals/resources.
- **Risks:**  
  - Large surface with partial stubs (`E_NOTIMPL`) in save/property/filter/customization edges.  
  - Memory ownership spans `LocalFree`, `CoTaskMemFree`, `free` across many paths.  
  - Layout/custom control logic is DPI-sensitive and easy to regress.  
  - Option validation and filename canonicalization/extension-appending paths are complex.
- **Study notes:** Start with `on_default_action()` and `IFileDialog2` vtable methods; then map event/callback order during navigation and selection changes; finally review custom control state machines (`SetControlItemState`, open dropdown behavior).

## `sources/gaming/wine/dlls/comdlg32/network.ico`
- **Purpose:** Network icon asset for shell/file dialog visuals.
- **Important symbols/configuration:** 16x16, 4bpp icon.
- **Dependencies:** Resource loading pipeline.
- **Integration role:** Visual representation for network locations.
- **Risks:** Visual regressions only, barring resource ID mismatch.
- **Study notes:** Treat as binary resource; update alongside other icon set assets for coherent UI.

