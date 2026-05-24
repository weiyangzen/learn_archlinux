# Research: sources/gaming/wine/dlls/shell32/autocomplete.c

Source group: `group-019437-3069d901897e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/Makefile.in`
- **Purpose:** Build definition for `shell32.dll` in Wine.
- **Important symbols/configuration:** `MODULE=shell32.dll`, `IMPORTLIB=shell32`, `EXTRADEFS=-D_SHELL32_`, version metadata (`6,0,2900,6242`), OLE self-register enabled.
- **Dependencies:** Direct imports (`uuid`, `shlwapi`, `user32`, `gdi32`, `advapi32`) plus delay-load imports (`ole32`, `oleaut32`, `shdocvw`, `comctl32`, etc.).
- **Integration role:** Central assembly point for core shell behavior plus resources (`.svg`, `.rc`, `.idl`) and many shell namespace/UX components.
- **Risks/study notes:** Delay imports can hide runtime dependency issues until feature paths execute; broad source list makes this file the quickest index for subsystem ownership.

### `sources/gaming/wine/dlls/shell32/appbar.c`
- **Purpose:** Implements `SHAppBarMessage` by forwarding appbar operations to Wine’s appbar window.
- **Important symbols/configuration:** `struct appbar_cmd`, `struct appbar_response`, `FindWindowW(L"WineAppBar")`, `WM_COPYDATA`, shared memory mapping for return payload.
- **Dependencies:** `shellapi.h`, `winuser.h`, file mapping APIs, `SendMessageTimeoutW`.
- **Integration role:** IPC bridge between caller process and central appbar manager process/window.
- **Risks/study notes:** Uses `INFINITE` timeout and does not inspect send result; handle/value packing via `ULONG` may be fragile on 64-bit boundaries; unknown message paths only log `FIXME`.

### `sources/gaming/wine/dlls/shell32/assoc.c`
- **Purpose:** Implements association querying (`IQueryAssociations`) and partial application association registration APIs.
- **Important symbols/configuration:** `IQueryAssociationsImpl`, `ASSOC_GetCommand`, `ASSOC_GetExecutable`, `IQueryAssociations_fnGetString`, `ApplicationAssociationRegistration_QueryCurrentDefault`, `SHAssocEnumHandlers`.
- **Dependencies:** Registry (`HKEY_CLASSES_ROOT`, `HKCU`), version resource APIs (`GetFileVersionInfo*`), COM interfaces in `shobjidl.h`.
- **Integration role:** Backend for shell file association lookups (verb, executable, friendly names, icons, shell extension GUIDs).
- **Risks/study notes:** Many methods are stubs (`GetKey`, `GetEnum`, several app-reg methods, handler enumeration); unsupported flags mostly ignored/logged; `Init` intentionally returns `S_OK` on some lookup failures to match Windows behavior, which can mask errors.

### `sources/gaming/wine/dlls/shell32/autocomplete.c`
- **Purpose:** Full `IAutoComplete2` + `IAutoCompleteDropDown` implementation with edit subclassing, autosuggest listbox, and autoappend logic.
- **Important symbols/configuration:** `IAutoCompleteImpl`, prefix filtering modes (`protocol/www`), `enumerate_strings`, `autocomplete_text`, listbox owner-draw/subclass procs, options like `ACO_AUTOSUGGEST`, `ACO_AUTOAPPEND`.
- **Dependencies:** `IEnumString`, optional `IACList::Expand`, user32 controls/messages, shell32 globals (`shell32_hInstance`).
- **Integration role:** Reusable shell autocomplete behavior for edit controls across shell/common UI.
- **Risks/study notes:** Explicit TODO/`FIXME` for `ACO_SEARCH`, `ACO_RTLREADING`, `ACO_WORD_FILTER`; heavy manual window/message state management can regress easily under focus/keyboard edge cases.

### `sources/gaming/wine/dlls/shell32/brsfolder.c`
- **Purpose:** `SHBrowseForFolderA/W` dialog implementation (tree population, selection, new-folder, rename, notifications).
- **Important symbols/configuration:** `browse_info`, `TV_ITEMDATA`, `SUPPORTEDFLAGS`, `BrsFolderDlgProc`, `InitializeTreeView`, `BrsFolder_NewFolder`, `BFFM_*` handlers.
- **Dependencies:** `IShellFolder`, `IEnumIDList`, PIDL helpers, treeview/common controls, shell change notification registration.
- **Integration role:** Core folder-picker UI path used by legacy and newer dialog styles.
- **Risks/study notes:** File header already flags memory leaks and partial flag support; several advanced behaviors gated to `BIF_NEWDIALOGSTYLE`; correctness depends on careful PIDL ownership and tree item lifecycle.

### `sources/gaming/wine/dlls/shell32/changenotify.c`
- **Purpose:** Registration, dispatch, and lock/unlock support for shell change notifications.
- **Important symbols/configuration:** global `notifications` list, `NOTIFICATIONLIST`, `SHChangeNotifyRegister/Deregister`, `SHChangeNotify`, `SHChangeNotification_Lock/Unlock`, `SHCNRF_NewDelivery`.
- **Dependencies:** PIDL helpers, shared-memory helpers (`SHAllocShared`/`SHLockShared`), window messaging.
- **Integration role:** Event fan-out mechanism to interested shell clients/windows.
- **Risks/study notes:** Synchronous `SendMessageA` can block; minimal parameter validation in register path; event-routing branch structure should be reviewed for two-item events behavior; several NT-style wrappers are semi-stubbed.

### `sources/gaming/wine/dlls/shell32/classes.c`
- **Purpose:** Registry-driven class/type helpers (extension mapping, verb/command/icon/class-name lookup, folder attributes).
- **Important symbols/configuration:** `HCR_MapTypeToValue*`, `HCR_GetDefaultVerbW`, `HCR_GetExecuteCommandW`, `HCR_GetDefaultIcon*`, `HCR_GetClassName*`, `HCR_GetFolderAttributes`.
- **Dependencies:** `HKEY_CLASSES_ROOT`, `SHGetValueW`, GUID/class registry paths, shell folder binding for dynamic attributes.
- **Integration role:** Utility layer consumed by shell execution, icon extraction, and debug/metadata paths.
- **Risks/study notes:** Fixed `MAX_EXTENSION_LENGTH` may truncate uncommon extensions; mixed old/new registry APIs; attribute query may invoke shell folder object when `CallForAttributes` is set.

### `sources/gaming/wine/dlls/shell32/clipboard.c`
- **Purpose:** Build clipboard payloads for shell copy/paste and drag-drop formats.
- **Important symbols/configuration:** `RenderHDROP`, `RenderSHELLIDLIST`, `RenderFILENAMEA`, `RenderFILENAMEW`.
- **Dependencies:** PIDL composition/text helpers, `GlobalAlloc/Lock`, `DROPFILES`, `CIDA`.
- **Integration role:** Data producer used by `IDataObject` and shell clipboard flows.
- **Risks/study notes:** `RenderFILENAME*` only serializes first selected item; path assembly relies on `MAX_PATH`; allocation failures propagate as null globals.

### `sources/gaming/wine/dlls/shell32/control.c`
- **Purpose:** Control Panel applet loading/execution and standalone control panel window UI.
- **Important symbols/configuration:** `Control_LoadApplet`, `Control_UnloadApplet`, `Control_RunDLLA/W`, listview/status bar window proc logic, applet command parsing in `Control_DoLaunch`.
- **Dependencies:** `cpl.h` applet protocol (`CPL_INIT`, `CPL_INQUIRE`, `CPL_NEWINQUIRE`, etc.), activation contexts, shell execute, common controls, registry (`...Control Panel\\Cpls`).
- **Integration role:** Executes specific `.cpl` entries and hosts aggregated Control Panel UI view.
- **Risks/study notes:** Manual command-line parsing is complex and fragile; some exports are stubs (`Control_FillCache_RunDLL*`, `CallCPLEntry16`); must carefully balance dynamic/new inquire fallbacks for broken applets.

### `sources/gaming/wine/dlls/shell32/cpanel.h`
- **Purpose:** Shared type definitions for Control Panel subsystem.
- **Important symbols/configuration:** `struct applet_info`, `CPlApplet`, `CPanel`, `CPlItem`, declarations for load/unload helpers.
- **Dependencies:** `wine/list.h`, `cpl.h`, Win32 handle/icon types.
- **Integration role:** Contract between control panel loader/UI (`control.c`) and namespace folder bridge (`cpanelfolder.c`).
- **Risks/study notes:** `info[1]` flexible-array style usage requires careful reallocation and bounds correctness.

### `sources/gaming/wine/dlls/shell32/cpanelfolder.c`
- **Purpose:** Implements Control Panel as a shell namespace folder (`IShellFolder2`, `IPersistFolder2`, `IShellExecuteHookA/W`).
- **Important symbols/configuration:** `ICPanelImpl`, custom `PT_CPLAPPLET` PIDL construction, `CreateCPanelEnumList`, `SHELL_RegisterCPanelApp`, `ISF_ControlPanel_fnEnumObjects/GetUIObjectOf/GetDetailsOf`.
- **Dependencies:** Control panel loader (`Control_LoadApplet`), PIDL helpers, shell view/dataobject/context menu constructors, registry namespace key.
- **Integration role:** Exposes applets/folders to shell browsing and execution via PIDLs and standard shell interfaces.
- **Risks/study notes:** Multiple methods are stubs or partial (`ParseDisplayName`, `BindToStorage`, many `IShellFolder2` extras); custom PIDL binary layout is tightly coupled and error-prone; heavy ANSI/Wide conversions.

### `sources/gaming/wine/dlls/shell32/dataobject.c`
- **Purpose:** Implements `IEnumFORMATETC` and a simple `IDataObject` storing clipboard formats as `HGLOBAL`.
- **Important symbols/configuration:** `IDataObjectImpl` with dynamic `{cf,global}` array, `IDataObject_Constructor`, `GetData`, `SetData`, `EnumFormatEtc`.
- **Dependencies:** Clipboard render helpers from `clipboard.c`, OLE data transfer contracts (`FORMATETC`, `STGMEDIUM`).
- **Integration role:** Transfer object for shell selections in clipboard/drag-drop operations.
- **Risks/study notes:** Many methods intentionally unimplemented (`DAdvise`, canonical format, etc.); only `TYMED_HGLOBAL` path supported; `EnumFormatEtc` does not differentiate direction semantics.

### `sources/gaming/wine/dlls/shell32/dde.c`
- **Purpose:** Shell DDE service initialization and command handling (`Progman`/`Shell` topics).
- **Important symbols/configuration:** `ShellDDEInit`, `DdeCallback`, `parse_dde_command`, `PROGMAN_OnExecute` commands (`CreateGroup`, `AddItem`, `DeleteGroup`, etc.).
- **Dependencies:** DDEML APIs, shell link COM (`IShellLinkW`/`IPersistFile`), known folder path APIs, file operations.
- **Integration role:** Compatibility path for legacy DDE-driven shell/program-manager automation.
- **Risks/study notes:** Command parser is permissive but brittle; global `last_group` state can produce surprising behavior across command sequences; many topic/command combinations remain stubbed.

### `sources/gaming/wine/dlls/shell32/debughlp.c`
- **Purpose:** Debug utilities for PIDL inspection/validation and GUID/interface name formatting.
- **Important symbols/configuration:** `pdump`, `pcheck`, `dump_pidl_hex`, `shdebugstr_guid`, internal `_dbg_IL*` readers.
- **Dependencies:** PIDL internal layout (`PIDLDATA` types), `HCR_GetClassNameA` from `classes.c`, Wine debug channels/macros.
- **Integration role:** Diagnostic support used across shell32 to make tracing actionable.
- **Risks/study notes:** Assumes internal PIDL type taxonomy stays in sync with producers; debug-only paths but useful for quickly localizing malformed PIDLs.

### `sources/gaming/wine/dlls/shell32/debughlp.h`
- **Purpose:** Public declarations for shell32 debug helper functions.
- **Important symbols/configuration:** Exposes `pdump`, `pcheck`, `shdebugstr_guid`.
- **Dependencies:** basic Win32/shell headers (`shlobj.h`, `winuser.h`, etc.).
- **Integration role:** Lightweight interface layer for trace-oriented instrumentation in other shell32 units.
- **Risks/study notes:** Small header, but inclusion spreads dependency on debug helper semantics and PIDL validity checks.

