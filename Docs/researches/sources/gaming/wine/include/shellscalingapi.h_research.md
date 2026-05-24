# Research: sources/gaming/wine/include/shellscalingapi.h

Source group: `group-019950-8a1af6c057f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/shdeprecated.idl`
- **Purpose**: Declares older/legacy Shell/Explorer COM interfaces and structs used by browser-style shell hosting (travel log, view switching, toolbar/layout, automation glue).
- **Important symbols/config**:
  - Navigation/travel constants: `TLOG_*`, `TLMENUF_*`.
  - Browser/service flags: `BSF_*`, `HLNF_*`, secure lock enums, view priority constants.
  - Interfaces: `ITravelEntry`, `ITravelLog`, `IExpDispSupport`, `IBrowserService`, `IBrowserService2`, `IShellService`.
  - State carriers: `BASEBROWSERDATA`, `FOLDERSETDATA`, `TOOLBARITEM`.
- **Dependencies**: Imports `objidl.idl`, `ocidl.idl`, `shtypes.idl`, `shobjidl.idl`, `hlink.idl`, `exdisp.idl`; heavy dependency on COM/OLE, PIDL types, shell view interfaces.
- **Integration role**: Compatibility contract for Wine components emulating IE-era Explorer hosting behavior and shell browser internals.
- **Risks**:
  - Large, stateful interfaces (especially `IBrowserService2`) are prone to partial-implementation mismatches.
  - Many undocumented/underscored methods imply behavioral coupling to Windows quirks.
  - Struct layout and pointer ownership (`PIDL`, view pointers, strings) is fragile.
- **Study notes**:
  - Start from `IBrowserService` navigation lifecycle (`NavigateToPidl`, state flags, history object methods).
  - Track how `BASEBROWSERDATA` fields map to transitions between current/pending shell views.

---

### `sources/gaming/wine/include/shdispid.h`
- **Purpose**: Centralizes DISPIDs for shell folder view automation event dispatch.
- **Important symbols**: `DISPID_SELECTIONCHANGED`, `DISPID_FILELISTENUMDONE`, `DISPID_VERBINVOKED`, `DISPID_DEFAULTVERBINVOKED`, `DISPID_BEGINDRAG`.
- **Dependencies**: Used by automation IDL (`shldisp.idl`) dispinterfaces.
- **Integration role**: Keeps event ID values stable across dispatch producers/consumers (scripts/automation clients).
- **Risks**: Numeric drift would silently break event binding.
- **Study notes**: Cross-check with `DShellFolderViewEvents` IDs in `shldisp.idl`.

---

### `sources/gaming/wine/include/shellapi.h`
- **Purpose**: Public Shell32 API header for file ops, shell execute, tray icons, appbar, icon extraction, recycle bin, notification state, stock icons, and misc shell helpers.
- **Important symbols/config**:
  - Drag/drop: `HDROP`, `DragQueryFile*`, `DROPFILES`-related workflows.
  - File ops: `SHFileOperation*`, `FO_*`, `FOF_*`, mapping structs.
  - Execute APIs: `ShellExecute*`, `ShellExecuteEx*`, `SHELLEXECUTEINFO*`, `SEE_MASK_*`.
  - Tray APIs: `Shell_NotifyIcon*`, `NOTIFYICONDATA*`, `NIM_*`, `NIF_*`.
  - Modern-ish helpers: `SHGetImageList`, `SHGetStockIconInfo`, `SHQueryUserNotificationState`.
- **Dependencies**: Win32 core types, registry handles, COM-ish types, and `WINELIB_NAME_AW` A/W mapping macros.
- **Integration role**: Major ABI boundary for apps calling shell functionality; Wine must keep signatures/layouts exact.
- **Risks**:
  - Structure size/version handling (`NOTIFYICONDATA*_V1/V2/V3_SIZE`) is compatibility-critical.
  - A/W macro aliasing mistakes can route to wrong entrypoints.
  - Flag combinatorics in `SEE_MASK_*`/`FOF_*` can produce subtle behavioral divergence.
- **Study notes**:
  - Prioritize testing for `ShellExecuteEx`, tray APIs, and `SHFileOperation` due to broad app usage.
  - Verify packed/union layout assumptions per architecture.

---

### `sources/gaming/wine/include/shellscalingapi.h`
- **Purpose**: Declares DPI-awareness and monitor/device scaling APIs.
- **Important symbols**:
  - Enums: `MONITOR_DPI_TYPE`, `PROCESS_DPI_AWARENESS`, `DISPLAY_DEVICE_TYPE`.
  - APIs: `GetDpiForMonitor`, `GetProcessDpiAwareness`, `SetProcessDpiAwareness`, scale-factor getters/notification registration.
- **Dependencies**: `shtypes.h` for `DEVICE_SCALE_FACTOR`; monitor/window handles.
- **Integration role**: Connects shell/UI scaling behavior with process DPI mode and per-monitor DPI querying.
- **Risks**: DPI behavior differences are user-visible and regression-prone (mixed-monitor setups).
- **Study notes**: Validate interaction with per-monitor DPI aware mode transitions and monitor-change notifications.

---

### `sources/gaming/wine/include/sherrors.h`
- **Purpose**: Defines Shell copy engine `HRESULT` success/error codes.
- **Important symbols**: Extensive `COPYENGINE_S_*` and `COPYENGINE_E_*` constants via `_HRESULT_TYPEDEF_`.
- **Dependencies**: `winerror.h`.
- **Integration role**: Shared error vocabulary for copy/move/delete UX and policy/security outcomes (EDP/DLP-related outcomes included).
- **Risks**:
  - Wrong numeric values break app-level error handling and retry/ignore flows.
  - Newer policy-related codes imply modern behavior expectations even if functionality is partial.
- **Study notes**: Map these codes to actual return sites in copy engine implementations and UI prompts.

---

### `sources/gaming/wine/include/shimgdata.idl`
- **Purpose**: COM contracts for shell image decode/edit/render abstraction.
- **Important symbols**:
  - Interfaces: `IShellImageDataAbort`, `IShellImageData`, `IShellImageDataFactory`.
  - Decode flags: `SHIMGDEC_*`.
  - Methods span decode/draw/frame/page ops, metadata/properties, scale/rotate/edit, abort registration.
- **Dependencies**: `unknwn.idl`, `propidl.idl`; placeholder typedefs for GDI+/imaging types (`PixelFormat`, `InterpolationMode`, `EncoderParameters`, `Image`).
- **Integration role**: Potential bridge between shell thumbnailing/viewing and image codec/edit pipeline.
- **Risks**:
  - Uses opaque typedef stand-ins; real behavior depends on backend mapping.
  - Memory ownership for returned buffers/frames/encoder params must match COM expectations.
- **Study notes**: Trace factory creation path and how `GetProperties`/`CloneFrame` are materialized in Wine modules.

---

### `sources/gaming/wine/include/shldisp.idl`
- **Purpose**: Defines shell automation COM model (`Shell.Application`-style object graph), folder/item collections, shell dispatch generations, and related events/autocomplete interfaces.
- **Important symbols/config**:
  - Autocomplete: `IEnumACString`, `IAutoComplete`, `IAutoComplete2` + option enums.
  - Automation hierarchy: `Folder`, `Folder2/3`, `FolderItem/2`, `FolderItems2/3`, `FolderItemVerb(s)`.
  - Dispatch roots: `IShellDispatch` through `IShellDispatch6`, coclasses `Shell`, `ShellFolderView`.
  - Events: `DShellFolderViewEvents` uses DISPIDs from `shdispid.h`.
  - Extra async contract: `IAsyncOperation`.
- **Dependencies**: `ocidl.idl`, `stdole2.tlb`, `shdispid.h`, plus many COM automation types.
- **Integration role**: Scripting/automation surface for Explorer shell behavior (VBScript/JScript/COM clients).
- **Risks**:
  - Dual interfaces + dispatch IDs are version-sensitive and hard to change safely.
  - Optional `VARIANT` params increase edge-case matrix.
- **Study notes**: Validate DISPIDs/method ordering against Windows type library behavior; automation compatibility depends on exact dispatch contract.

---

### `sources/gaming/wine/include/shlguid.h`
- **Purpose**: Central GUID/IID/CLSID/FMTID/BHID catalog for shell subsystems.
- **Important symbols**:
  - Category IDs, command group IDs, shell service IDs (`SID_*`), class IDs (`CLSID_*`), interface IDs (`IID_*`).
  - Folder type IDs (`FOLDERTYPEID_*`), Explorer pane IDs (`EP_*`), bind handler IDs (`BHID_*`).
- **Dependencies**: Optional includes (`isguids.h`, `exdisp.h`, `shldisp.h`, `knownfolders.h`) with macro guards.
- **Integration role**: Identity backbone for COM activation, `QueryInterface`, service lookup, known shell extension binding points.
- **Risks**:
  - Any incorrect GUID literal causes silent activation/QI failures.
  - Conditional include paths (`NO_SHDOCVW_GUIDS`, `GUID_DEFS_ONLY`) can create build/config skew.
- **Study notes**: Cross-check duplicate/legacy GUID comments and ensure no conflicting definitions across headers/IDL outputs.

---

### `sources/gaming/wine/include/shlobj.h`
- **Purpose**: Very broad shell object/API header covering PIDL utilities, folder/location APIs, shell view contracts, notifications, restrictions/policies, drag/drop, context menus, and many legacy structs/constants.
- **Important symbols/config**:
  - Core APIs: `SHGetKnownFolder*`, `SHGetFolderPath*`, `SHParseDisplayName`, `SHChangeNotify*`, `SHBrowseForFolder*`, `SHCreateShellFolderView*`.
  - COM interfaces declared in C style: `IShellDetails`, `IQueryInfo`, `IInputObject`, `IACList*`, `IShellFolderView`, `IProgressDialog`, etc.
  - Large constant sets: `CSIDL_*`, `REST_*`, `SHCNE_*`, `SFVM_*`, clipboard format strings `CFSTR_*`.
  - Layout-sensitive structs: `SHELLSTATE`, `CABINETSTATE`, `SHFOLDERCUSTOMSETTINGS`, `DEFCONTEXTMENU`, link datablocks.
- **Dependencies**: `ole2.h`, `commctrl.h`, `prsht.h`, `shlguid.h`, `shtypes.h`, `shobjidl.h`; tight coupling with COM/PIDL and Win32 shell UI.
- **Integration role**: Primary Shell32 SDK surface and compatibility anchor for many native applications.
- **Risks**:
  - Extensive packing pragmas/bitfields make ABI/layout correctness critical.
  - Mixture of documented and undocumented message IDs/flags increases behavior ambiguity.
  - Huge API area increases chance of partially implemented stubs affecting app flows.
- **Study notes**:
  - Segment study by domains: known folders, PIDL helpers, change notifications, shell view hosting.
  - Verify struct packing/bitfield layout with ABI tests before behavioral debugging.

---

### `sources/gaming/wine/include/shlwapi.h`
- **Purpose**: Declares SHLWAPI helper APIs for registry, path/url manipulation, string utilities, stream helpers, thread helpers, shell COM utility wrappers, version/platform checks.
- **Important symbols/config**:
  - Registry helpers: `SHReg*`, `SHDeleteKey*`, `SHRegGetValue*`, association APIs (`AssocQuery*`, `IQueryAssociations`).
  - Path/URL APIs: `Path*`, `Url*`, `ParseURL*`, scheme/flag enums.
  - String helpers: `Str*`, `SHStrDup`, formatting/time helpers.
  - Streams/COM helpers: `SHCreateStreamOnFile*`, `SHOpenRegStream*`, `IUnknown_*`, `QISearch`.
  - Thread helpers: `SHCreateThread*`, `CTF_*`.
- **Dependencies**: `objbase.h`, `shtypes.h`, heavy use of Win32/COM typedefs and A/W macro pairing.
- **Integration role**: Utility layer used by shell and non-shell components; many apps directly import these functions.
- **Risks**:
  - A/W macro alias issues (e.g., macro target typos can break symbol mapping).
  - Path/URL normalization differences vs Windows are common compatibility pitfalls.
  - Registry-association behavior is policy/user-hive sensitive and hard to emulate precisely.
- **Study notes**:
  - Focus on high-impact compatibility paths: `PathCanonicalize/Combine`, `UrlCanonicalize/Combine`, `AssocQueryString`, stream creation helpers.
  - Audit macro aliases around `WINELIB_NAME_AW` for potential naming inconsistencies.

