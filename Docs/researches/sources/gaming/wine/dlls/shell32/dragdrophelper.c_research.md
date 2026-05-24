# Research: sources/gaming/wine/dlls/shell32/dragdrophelper.c

Source group: `group-019438-299bfa9ee0a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/dialogs.c`
- **Purpose:** Implements classic Shell32 dialogs and related entry points: Run dialog (`RunFileDlgAW`), restart/shutdown confirmation (`RestartDialog*`, `ExitWindowsDialog`), plus stubs (`PickIconDlg`, `SHOpenWithDialog`).
- **Important symbols/config:** `RFF_*` Run dialog flags; `RUNFILEDLGPARAMS`; `RunDlgProc`; `RunDlg_GetParentDir`; MRU handler `FillList` using `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\RunMRU`.
- **Dependencies:** Win32 dialog/resource APIs (`FindResourceW`, `DialogBoxIndirectParamW`), Shell execution (`ShellExecuteExW`), registry APIs, common dialog `GetOpenFileNameW`, shell resources (`IDS_*`, `IDC_RUNDLG_*`).
- **Integration role:** User-facing launcher path for apps/commands; persists run history; wires UI resources to shell execution semantics.
- **Risks / gaps:** Significant ANSI/Wide split (`FillList` is ANSI only); `FillList` shows message boxes from low-level code and does not close `hkey`; parser in `RunDlg_GetParentDir` is simplistic; notifications mentioned in comments (`WM_NOTIFY`) are not implemented; multiple exports are stubs or ignore parameters (`lpwstrReason`, `uFlags`).

## `sources/gaming/wine/dlls/shell32/dragdrophelper.c`
- **Purpose:** COM class implementing `IDropTargetHelper` and `IDragSourceHelper2` for drag/drop visuals.
- **Important symbols/config:** `dragdrophelper` dual-interface object; shared `QueryInterface`/refcount; constructor `IDropTargetHelper_Constructor`.
- **Dependencies:** OLE/COM (`IUnknown`, `IDataObject`), Shell drag-drop interfaces (`IDropTargetHelper`, `IDragSourceHelper2`), Wine debug helpers.
- **Integration role:** Exposes CLSID-backed helper object expected by apps using shell drag image helpers.
- **Risks / gaps:** Core operations (`DragEnter/Over/Drop`, `InitializeFromBitmap/Window`) return `E_NOTIMPL`; behavior compatibility is minimal; only lifetime/interface plumbing is real.

## `sources/gaming/wine/dlls/shell32/ebrowser.c`
- **Purpose:** Main implementation of ExplorerBrowser control (`IExplorerBrowser`) with hosting/windowing, navigation pane, shell view creation, events, and travel log.
- **Important symbols/config:** `ExplorerBrowserImpl`; options (`EBO_*`), folder settings (`FOLDERSETTINGS`), nav pane sizing constants (`NP_*`, `SV_*`, `SPLITTER_WIDTH`), event client list and travel log cursor/history.
- **Dependencies:** Shell COM stack (`IShellFolder`, `IShellView`, `IShellItem`, `INameSpaceTreeControl2`, `ICommDlgBrowser*`, `IObjectWithSite`), custom PIDL helpers, Win32 window classes/procs.
- **Integration role:** Reusable embedded explorer surface; bridges host site services and shell views; propagates navigation/view lifecycle events.
- **Risks / gaps:** Large surface still stubbed (`SetEmptyText`, `FillFromObject`, `RemoveAll`, many `IShellBrowser`/`IInputObject` methods); travel log and menu forwarding are partial; some sequencing is fragile (pane state/layout updates, async nav TODO); limited error guards around allocations/cookies.

## `sources/gaming/wine/dlls/shell32/enumidlist.c`
- **Purpose:** Implements `IEnumIDList` and helpers to build folder item enumerations from filesystem scans.
- **Important symbols/config:** `IEnumIDListImpl`; list nodes `pidl_enum_entry`; helpers `AddToEnumList`, `CreateFolderEnumList`; vtable `eidlvt`.
- **Dependencies:** Filesystem enumeration (`FindFirstFileW/FindNextFileW`), PIDL construction (`_ILCreateFromFindDataW`), Wine list/allocator helpers.
- **Integration role:** Backend enumerator used by shell folders for item traversal.
- **Risks / gaps:** `Next()` always returns `S_OK` even short fetch (COM callers often expect `S_FALSE`); potential PIDL leak if `AddToEnumList` fails after create; `Clone()` unimplemented; path building uses fixed `MAX_PATH` buffers.

## `sources/gaming/wine/dlls/shell32/enumobjects.c`
- **Purpose:** Skeleton for `EnumerableObjectCollection` implementing both `IEnumObjects` and `IObjectCollection/IObjectArray`.
- **Important symbols/config:** `struct enum_objects`; dual-interface `QueryInterface`; constructor `EnumerableObjectCollection_Constructor`.
- **Dependencies:** COM base + shell object-array interfaces.
- **Integration role:** Intended generic object collection/enumerator for shell APIs that consume `IObjectArray`/`IObjectCollection`.
- **Risks / gaps:** No backing storage at all; almost every functional method is stub (`Next`, `GetCount`, `GetAt`, mutation APIs), so object is mostly a non-functional compatibility placeholder.

## `sources/gaming/wine/dlls/shell32/folders.c`
- **Purpose:** Implements `IExtractIconW/A` (and `IPersistFile` exposure) for folder/file PIDLs: icon location resolution and icon extraction.
- **Important symbols/config:** `IExtractIconWImpl`; `getIconLocationForFolder`; constructors `IExtractIconW_Constructor` / `IExtractIconA_Constructor`; global `swShell32Name`.
- **Dependencies:** PIDL type helpers, registry class/icon mapping (`HCR_*`), custom folder attributes (`.ShellClassInfo`), shell image lists (`SIC_GetIconIndex`, `Shell_GetImageLists`), control panel icon helper.
- **Integration role:** Core icon-resolution path used by shell views/image list mapping for files, folders, drives, and shell namespace objects.
- **Risks / gaps:** `IPersistFile` is mostly fake/stub (vtable has placeholder entries), can break callers expecting full persistence behavior; many fallback branches rely on legacy assumptions; ANSI/Wide conversion paths can truncate.

## `sources/gaming/wine/dlls/shell32/iconcache.c`
- **Purpose:** System icon cache (SIC) and shell image-list management, including default icons, shortcut overlay composition, and lookup APIs.
- **Important symbols/config:** `SIC_ENTRY`; global `sic_hdpa`; `shell_imagelists[SHIL_*]`; init-once `SIC_Initialize`; lock `SHELL32_SicCS`; APIs `SIC_GetIconIndex`, `Shell_GetImageLists`, `SHGetImageList`, `SHGetStockIconInfo`.
- **Dependencies:** Win32 imagelist/icon APIs, registry (`Shell Icon Size`, `Shell Icons` override), PIDL/icon extraction paths, shell resources (`IDI_SHELL_*`).
- **Integration role:** Shared icon index authority for shell UI; maps PIDLs/resources to consistent imagelist entries across sizes.
- **Risks / gaps:** Many public APIs are semi-stubbed (`SHMapIDListToImageListIndexAsync`, overlay index APIs, partial stock icon coverage); resource coverage gaps trigger missing-icon paths; lifetime/thread correctness depends on global init/destroy ordering.

## `sources/gaming/wine/dlls/shell32/new_menu.c`
- **Purpose:** Implements “New” context menu shell extension via `IShellExtInit + IContextMenu3 + IObjectWithSite`.
- **Important symbols/config:** `struct new_menu`; registry-driven item loading (`ShellNew`, `ItemName`, `MenuText`); command handler creates new directories.
- **Dependencies:** Shell extension interfaces, PIDL helpers (`_ILIsFolder`, `_ILIsDrive`, `ILFindLastID`), registry MUI strings (`RegLoadMUIStringW`), menu APIs.
- **Integration role:** Adds context-menu “New” submenu for folder/drive targets and executes creation actions.
- **Risks / gaps:** Current implementation is intentionally narrow (only “Folder” path); `IObjectWithSite` methods are stubbed; menu ID handling is simplistic; path composition uses slash formatting and unique-name loop only for directory creation.

## `sources/gaming/wine/dlls/shell32/pidl.c`
- **Purpose:** Central PIDL utility layer: creation, cloning, comparison, parsing, binding, name/path retrieval, serialization, and attribute extraction.
- **Important symbols/config:** Core exported helpers (`ILClone`, `ILCombine`, `ILFindLastID`, `ILGetSize`, `SHBindToParent`, `SHParseDisplayName`, `SHGetIDListFromObject`), internal constructors (`_ILCreate*`), type tests (`_ILIs*`), metadata getters (`_ILGetFile*`).
- **Dependencies:** `pidl.h` binary layout helpers, shell folder COM APIs, bind context/filesystem bind data, class/registry mapping helpers (`HCR_*`), path/parsing APIs.
- **Integration role:** Foundational glue for nearly all shell32 namespace operations and cross-component PIDL exchange.
- **Risks / gaps:** Mixed legacy semantics (ANSI+Unicode, textual comparisons) can diverge from native behavior; several APIs are stubs/partial (`SHLogILFromFSIL`, some formats); many operations depend on undocumented PIDL internals and careful allocator pairing (`SHAlloc/SHFree`, `Alloc/Free`).

## `sources/gaming/wine/dlls/shell32/pidl.h`
- **Purpose:** Internal-only PIDL schema and helper declarations for shell32 implementation.
- **Important symbols/config:** PIDL type constants (`PT_*`), packed structs (`PIDLDATA`, `FileStruct`, `FileStructW`, `GUIDStruct`, etc.), internal helper prototypes (`_ILCreate*`, `_ILGet*`, `_ILIs*`, conversion/copy helpers).
- **Dependencies:** Win32 shell base types (`ITEMIDLIST`, `shlobj.h`) and matching implementation in `pidl.c`.
- **Integration role:** Contract between shell32 modules for interpreting and constructing Wine’s PIDL binary format.
- **Risks / gaps:** Explicitly depends on undocumented/compat binary layouts; any layout drift or packing mismatch can break cross-module behavior; header warns it must not be used outside `shell32.dll`.

