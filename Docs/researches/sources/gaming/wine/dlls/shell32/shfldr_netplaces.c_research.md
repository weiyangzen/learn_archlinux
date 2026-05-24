# Research: sources/gaming/wine/dlls/shell32/shfldr_netplaces.c

Source group: `group-019442-9af3c6f9822e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/shfldr_fs.c`
- **Purpose:** Core filesystem-backed shell folder implementation used by multiple CLSIDs (`ShellFSFolder`, `UnixFolder`, `UnixDosFolder`, `FolderShortcut`, `MyDocuments`), exposing `IShellFolder2` plus persistence, drag-drop, and helper interfaces.
- **Important symbols/config:** `IGenericSFImpl` (state: `pidlRoot`, `sPathTarget`, `pclsid`, `drop_effects_mask`), interface vtables (`sfvt`, `pfvt`, `ppbvt`, `dtvt`, `shvt`), `GenericSFHeader` column schema, `cfShellIDList` clipboard format registration.
- **Key behavior:** Path/PIDL parsing (`IShellFolder_fnParseDisplayName`) supports bind-context fake entries via `IFileSystemBindData`, Unix namespace special handling (`\\?\unix\` and `/`), display-name shaping with extension hiding (`HideFileExt`, `NeverShowExt`), rename/create/delete via filesystem + `SHChangeNotify`.
- **Dependencies:** Heavy use of PIDL helpers (`_IL*`, `ILCombine`, `SHBindToParent`), shell32 helpers (`SHELL32_*`), registry APIs for extension UI handlers (`ShellEx`) and extension-hiding policy, COM (`CoCreateInstance`, `IPersistFile`), file APIs, drag/drop (`IDataObject`, `IDropTarget`).
- **Integration role:** Acts as the default concrete folder engine for filesystem navigation; child binding routes to filesystem folders; UI objects (context menu/data object/icon/shell link) are surfaced for Explorer-like views.
- **Risks/gaps:** Many `E_NOTIMPL` paths (`BindToStorage`, search/default-column/details-ex), drop target `Drop` is effectively logging-only for move/copy/link, several fixed `MAX_PATH` buffers with truncation risk, manual notify after delete suggests incomplete event propagation parity.
- **Study notes:** Follow call chains `ParseDisplayName -> SHELL32_ParseNextElement`, `GetUIObjectOf -> extension probe -> built-ins`, and `IPersistFolder3_InitializeEx` target selection precedence (`csidl` vs parsing name vs PIDL).

### `sources/gaming/wine/dlls/shell32/shfldr_mycomp.c`
- **Purpose:** Virtual “My Computer” namespace folder (`CLSID_MyComputer`) with drive and namespace-extension enumeration.
- **Important symbols/config:** `IMyComputerFolderImpl`, `mycomputer_header` columns, `get_drive_map()` policy mask cache from `...\Policies\Explorer\NoDrives`.
- **Key behavior:** Parses `::{CLSID}` and drive roots (`C:\`), enumerates visible drives + HKLM/HKCU `...\Explorer\MyComputer\Namespace` entries, delegates child binding to `CLSID_ShellFSFolder`, returns drive display names including volume label for non-parsing view.
- **Dependencies:** Registry (`NoDrives`, namespace keys, `WantsForParsing` lookup under `CLSID\...\shellfolder`), volume APIs (`GetVolumeInformationW`, `GetDiskFreeSpaceExW`), generic shell helpers (`SHELL32_*`, PIDL routines).
- **Integration role:** Bridge between top-level virtual namespace and filesystem-backed child folders; provides custom display/columns for drive-centric Explorer views.
- **Risks/gaps:** `IDropTarget` creation is not implemented, `SetNameOf` and several `IShellFolder2` extensions are stubs, `get_drive_map()` is static-cached and won’t reflect runtime policy changes until process restart.

### `sources/gaming/wine/dlls/shell32/shfldr_netplaces.c`
- **Purpose:** Skeleton implementation of the virtual “Network Places/Neighborhood” folder (`CLSID_NetworkPlaces`).
- **Important symbols/config:** `IGenericSFImpl` (local to file), `networkplaces_header` (2 columns), `vt_ShellFolder2`, `vt_NP_PersistFolder2`.
- **Key behavior:** Minimal parsing only recognizes `"EntireNetwork"` token; supports generic UI object creation for context menu/data object/extract icon when items are supplied; persistence returns class ID and current PIDL.
- **Dependencies:** PIDL constructors (`_ILCreateNetHood`, `_ILCreateEntireNetwork`), shell helpers (`SHELL32_BindToChild`, `SHELL32_GetItemAttributes`, `shellfolder_map_column_to_scid`), COM shell interfaces.
- **Integration role:** Placeholder virtual folder so namespace can exist and be bound, while most network-specific semantics are deferred/unimplemented.
- **Risks/gaps:** Enumeration currently creates an empty enum list, display-name/details/set-name mostly `E_NOTIMPL`/`E_FAIL`, `IDropTarget` unsupported, so user-visible behavior is largely incomplete.

### `sources/gaming/wine/dlls/shell32/shfldr_printers.c`
- **Purpose:** Early-stage virtual “Printers” folder implementation with basic COM shell folder scaffolding.
- **Important symbols/config:** `IPrintersFolderImpl`, `printers_header` (printer-specific columns: documents/status/comment/location/model), `vtbl_ShellFolder2`, `vtbl_PersistFolder2`.
- **Key behavior:** Supports `QueryInterface` for `IShellFolder2`/`IPersistFolder2`, refcount lifecycle, shell view creation (`IID_IShellView`), column metadata queries, and persistence initialize/get-current-folder.
- **Dependencies:** Generic shell view constructor and column mapping helpers; PIDL clone/free.
- **Integration role:** Registers a shell namespace node contractually, but functional folder operations are mostly absent.
- **Risks/gaps:** Core operations are stubbed (`ParseDisplayName`, `EnumObjects`, binding, compare, attributes, UI objects, display name, rename, details), `IPersistFolder2_GetClassID` returns `E_NOTIMPL`; practical printer browsing/interaction is not implemented.

### `sources/gaming/wine/dlls/shell32/shlexec.c`
- **Purpose:** Main ShellExecute/FindExecutable engine for command resolution, file-class/verb dispatch, DDE fallback, and process launch.
- **Important symbols/config:** `SHELL_ArgifyW` (registry template expansion for `%1`, `%L`, `%*`, `%I`, env vars), `SHELL_FindExecutable*`, `execute_from_key`, `dde_connect`, `SHELL_execute` orchestrator, exported APIs (`ShellExecuteEx[A/W]`, `ShellExecute[A/W]`, `FindExecutable[A/W]`, `ShellExec_RunDLL*`).
- **Key behavior:** Resolves command via App Paths, PATH/current-dir search, extension/class lookup under HKCR, `win.ini` fallbacks, URL protocol command execution, context-menu handler execution path (`shellex\ContextMenuHandlers`), optional `runas` token elevation path (`CreateProcessAsUserW` with linked token), quoting wrapper to avoid unquoted-path hijack.
- **Dependencies:** Registry (`HKCR`, App Paths), DDEML, COM shell extension interfaces (`IShellExtInit`, `IContextMenu`, `IObjectWithSite`), path/url helpers (`shlwapi`), process/token APIs, PIDL translation utilities.
- **Integration role:** Central execution backend for shell-launch APIs across the shell32 subsystem and callers expecting Windows ShellExecute semantics.
- **Risks/gaps:** Large legacy surface with many fixed-size buffers and truncation warnings, DDE behavior is fragile/legacy-dependent, some flags are ignored, semantic drift risk versus Windows in edge cases (association fallback order, class handling, URL/protocol nuance), and security-sensitive paths rely on registry-driven commands/handlers.

