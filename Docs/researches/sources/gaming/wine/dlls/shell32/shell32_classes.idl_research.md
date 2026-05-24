# Research: sources/gaming/wine/dlls/shell32/shell32_classes.idl

Source group: `group-019439-71cbb7c8d7b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/recyclebin.c`

- **Purpose**: Implements Wine’s Recycle Bin (`Trash`) virtual folder behavior, including trashing files, enumerating trash contents, restore/erase operations, shell view columns, and context menu actions.
- **Important symbols/config**: `trash_dir`, `trash_info_dir`, `init_trash_dirs()`, `trash_file()`, `enum_trash_items()`, `restore_trash_item()`, `erase_trash_item()`, `SHQueryRecycleBinW()`, `SHEmptyRecycleBinW()`, `RecycleBin_Constructor()`, `RecycleBinMenu_*`; column model via `RecycleBinColumns` and `COLUMNS_COUNT`.
- **Dependencies**: Win32 file APIs (`CreateFileW`, `MoveFileW`, `DeleteFileW`), shell/PIDL APIs (`IShellFolder2`, `IPersistFolder2`, `IEnumIDList`, `SHChangeNotify`), path helpers (`PathFindFileNameW`, `PathRemoveFileSpecW`), Wine Unix path bridging (`wine_get_unix_file_name`, `wine_get_dos_file_name`), environment vars (`WINEHOMEDIR`, `WINE_HOST_XDG_DATA_HOME`).
- **Integration role**: Bridges Windows shell semantics onto host trash layouts (`~/.local/share/Trash/{files,info}` or macOS `.Trash`), and exposes COM folder interfaces so Explorer-like views and shell APIs can treat trash as a normal shell folder.
- **Risks/limitations**: Many COM methods are stubbed (`E_NOTIMPL`); `FormatDateTime()` return logic appears inverted (`ret!=0 ? E_FAIL : S_OK`); restore requires original path in metadata and may fail for collisions; uses random suffix retry loops capped at 1000.
- **Study notes**: Key flow is `trash_file()` writing `.trashinfo` then moving payload; enumeration packs `WIN32_FIND_DATAW` into PIDLs; context menu commands map to `IDM_RECYCLEBIN_RESTORE/ERASE`; delete/restore sends shell change notifications.

## `sources/gaming/wine/dlls/shell32/shell32.manifest`

- **Purpose**: Minimal assembly manifest for `shell32`.
- **Important symbols/config**: `<assemblyIdentity name="Microsoft.Windows.Shell.Shell32" version="5.1.0.0">`.
- **Dependencies**: Consumed by resource compiler and loader as RT_MANIFEST.
- **Integration role**: Provides module identity metadata used by Windows-side manifest mechanisms.
- **Risks/limitations**: Very sparse; no side-by-side policy or dependency declarations.
- **Study notes**: Tied into resources by `shell32.rc` (`124 RT_MANIFEST shell32.manifest`).

## `sources/gaming/wine/dlls/shell32/shell32.rc`

- **Purpose**: Central resource script for menus, dialogs, strings, icons/bitmaps/AVI, registry script embedding, and manifest embedding.
- **Important symbols/config**: `MENU_RECYCLEBIN` and recycle-bin strings (`IDS_RECYCLEBIN_*`), shell view menus (`MENU_001`, `MENU_002`), large string tables (`IDS_SHV_*`, folder names, prompts), dialog templates (`SHELL_ABOUT_MSGBOX`, `SHELL_RUN_DLG`, properties dialogs), `1 WINE_REGISTRY shell32.rgs`, `124 RT_MANIFEST shell32.manifest`.
- **Dependencies**: `shresdef.h` IDs; many external asset files in `resources/`; consumed by shell32 UI code and command handlers.
- **Integration role**: Defines visible shell UX text/menus used by `recyclebin.c`, `shell32_main.c`, and other shell folder/view implementations.
- **Risks/limitations**: Numerous `FIXME` placeholders indicate icon resource substitutions, so visual parity with Windows is incomplete.
- **Study notes**: Recycle Bin menu IDs must match command handling in `RecycleBinMenu_InvokeCommand()`.

## `sources/gaming/wine/dlls/shell32/shell32.rgs`

- **Purpose**: Registry script for COM class metadata and shell namespace wiring.
- **Important symbols/config**: CLSID registrations with `LocalizedString`; Recycle Bin CLSID `{645FF040-5081-101B-9F08-00AA002F954E}` has `DefaultIcon`; Desktop namespace entries include `My Documents`, `Trash`, and Unix root folder CLSID.
- **Dependencies**: Applied via Wine resource registration (`__wine_register_resources` path).
- **Integration role**: Makes shell namespace objects discoverable in Explorer tree and via COM lookup.
- **Risks/limitations**: Hardcoded namespace labels (e.g., `'Trash'`, `'/'`) may diverge from localized behavior.
- **Study notes**: This is the registration-side counterpart to constructors in `shell32_main.h`/class factory logic.

## `sources/gaming/wine/dlls/shell32/shell32.spec`

- **Purpose**: Export map for `shell32.dll`, preserving ordinals/signatures and forwarders/stubs.
- **Important symbols/config**: Exports include `SHEmptyRecycleBinA/W`, `SHQueryRecycleBinA/W`, `SHUpdateRecycleBinIcon`; huge ordinal compatibility table; many APIs forwarded to `shlwapi`, `shcore`, `kernel32`, `user32`.
- **Dependencies**: Wine build/link machinery and DLL loader ABI compatibility.
- **Integration role**: Contract surface for app compatibility, especially ordinal-based imports from legacy binaries.
- **Risks/limitations**: Many entries are `stub`, so callers may observe partial behavior despite symbol presence.
- **Study notes**: Cross-check real implementations in `shell32_main.c`, `recyclebin.c`, `shelldispatch.c` when debugging runtime behavior.

## `sources/gaming/wine/dlls/shell32/shell32_classes.idl`

- **Purpose**: Declares shell32 COM coclasses and primary interface bindings.
- **Important symbols/config**: `RecycleBin` coclass UUID `645ff040-...` mapped to `IShellFolder2`; includes `Shell`, `ShellDesktop`, `MyComputer`, `ControlPanel`, `ShellLink`, `UnixFolder`, `UnixDosFolder`, etc.
- **Dependencies**: MIDL/WIDL generation and COM class factory registration.
- **Integration role**: Formal class/interface declarations aligned with runtime constructors and registry entries.
- **Risks/limitations**: Declaration completeness does not imply implementation completeness; many interfaces are only partially implemented in C.
- **Study notes**: Helpful map for tracing CLSID -> constructor path and expected interface surface.

## `sources/gaming/wine/dlls/shell32/shell32_main.c`

- **Purpose**: Core `shell32` runtime entry points and shared glue (file info/icon extraction, about dialog, registration, process attach/detach lifecycle, several exported APIs).
- **Important symbols/config**: `SHGetFileInfoW/A`, `shgfi_get_exe_type()`, `SHELL_IsShortcut()`, `DllMain`, `DllRegisterServer`, `DllUnregisterServer`, `shell32_hInstance`, `swShell32Name`; many stub exports (`SHGetLocalizedName`, `SHCreateDataObject`, etc.).
- **Dependencies**: Registry helpers (`HCR_*`), icon cache (`SIC_*`), shell folders/PIDL helpers, UI resources/dialog templates, COM (`CoCreateInstance`).
- **Integration role**: Shared engine used by many higher-level shell components; also coordinates registration and shutdown cleanup (`release_desktop_folder`, `release_typelib`, notification teardown).
- **Risks/limitations**: Significant stub surface; behavior gaps are silent in some code paths; mixed return conventions and compatibility hacks (e.g., `SHGetFileInfoA` return expectations).
- **Study notes**: `SHGetFileInfoW` is a critical compatibility function with many flag-dependent branches; tracing flags first is essential during debugging.

## `sources/gaming/wine/dlls/shell32/shell32_main.h`

- **Purpose**: Internal shell32 header aggregating shared declarations, constructors, helper APIs, globals, and utility macros.
- **Important symbols/config**: Constructor prototypes (`RecycleBin_Constructor`, `IShellDispatch_Constructor`, etc.), icon cache API (`SIC_*`), registry class helpers (`HCR_*`), change notification init/free, enum list types (`IEnumIDListImpl`), message constants (`CWM_*`), `ASK_*` dialog constants.
- **Dependencies**: Pulls core Win32/shell headers and Wine list utilities.
- **Integration role**: Primary internal contract connecting separate shell32 compilation units.
- **Risks/limitations**: Broad header surface increases coupling; correctness depends on consistent ownership/refcount conventions across modules.
- **Study notes**: Good index for locating implementation files by constructor/function name.

## `sources/gaming/wine/dlls/shell32/shell32_tlb.idl`

- **Purpose**: Type library build wrapper for shell dispatch interfaces.
- **Important symbols/config**: `#pragma makedep regtypelib`; includes `shldisp.idl`.
- **Dependencies**: Type library generation/registration pipeline.
- **Integration role**: Supplies COM automation metadata consumed by `shelldispatch.c` (`LoadRegTypeLib`, `ITypeInfo` dispatch).
- **Risks/limitations**: If typelib registration/load fails, automation invoke paths degrade.
- **Study notes**: Minimal file but central to late-binding (`IDispatch`) support quality.

## `sources/gaming/wine/dlls/shell32/shelldispatch.c`

- **Purpose**: Implements `IShellDispatch6` automation plus `Folder3`, `FolderItems3`, `FolderItem2`, `FolderItemVerbs`, and partial `IShellLinkDual2`.
- **Important symbols/config**: Typelib cache (`typelib`, `typeinfos`, `get_typeinfo()`), constructors (`IShellDispatch_Constructor`, `Folder_Constructor`, `FolderItems_Constructor`, `FolderItem_Constructor`), automation methods (`NameSpace`, `BrowseForFolder`, `ShellExecute`, `IsServiceRunning`), numerous `E_NOTIMPL` methods.
- **Dependencies**: COM/IDispatch, type library registration (`LIBID_Shell32`), shell folder APIs (`SHParseDisplayName`, `IShellFolder2_EnumObjects`, `CompareIDs`), service control manager APIs.
- **Integration role**: Exposes scriptable shell automation (`Shell.Application`) expected by VBScript/COM clients; bridges automation objects to real shell folder/PIDL operations.
- **Risks/limitations**: Large unimplemented surface (verbs execution, many folder mutations, window management); behavior can diverge from Windows automation expectations.
- **Study notes**: Implemented paths are mostly read/query-oriented; mutation and advanced UI control methods are typically stubs.

## `sources/gaming/wine/dlls/shell32/shellfolder.h`

- **Purpose**: Defines internal `ISFHelper` interface used by shell folder implementations for helper operations.
- **Important symbols/config**: `IID_ISFHelper`; methods `GetUniqueName`, `AddFolder`, `DeleteItems`; COBJMACROS wrappers.
- **Dependencies**: `IUnknown`/COM conventions and `LPITEMIDLIST` shell types.
- **Integration role**: Extension interface used by folder-specific code (e.g., Recycle Bin) to expose deletion semantics to context menu/action handlers.
- **Risks/limitations**: Non-standard/internal interface; portability depends on consistent in-tree usage.
- **Study notes**: In this batch, `recyclebin.c` uses `ISFHelper_DeleteItems()` through folder QueryInterface to implement permanent erase.

