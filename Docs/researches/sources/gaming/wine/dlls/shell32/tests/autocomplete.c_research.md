# Research: sources/gaming/wine/dlls/shell32/tests/autocomplete.c

Source group: `group-019463-07ca6dc6ef22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/tests/Makefile.in`
- **Purpose:** Build manifest for the `shell32` test DLL in Wine’s test framework.
- **Key configuration:** `TESTDLL = shell32.dll`; imports `shell32 ole32 oleaut32 user32 gdi32 advapi32 shlwapi`.
- **Important symbols/files:** `SOURCES` enumerates scenario-focused test units (`appbar.c`, `assoc.c`, `autocomplete.c`, `ebrowser.c`, etc.) plus `rsrc.rc`.
- **Dependencies:** Mix of Shell, COM/OLE, Win32 UI, registry, and utility APIs implied by import list.
- **Integration role:** Acts as the aggregation point ensuring all shell32 conformance tests compile/link into one test module.
- **Risks:** Missing import or source ordering/omission can silently reduce coverage or cause unresolved symbols.
- **Study notes:** Use this file as the coverage index for shell32 behaviors; each source file maps to a feature family.

### `sources/gaming/wine/dlls/shell32/tests/appbar.c`
- **Purpose:** Verifies appbar behavior (`SHAppBarMessage`) including registration, positioning arbitration, movement, removal, and related shell APIs.
- **Important symbols/configuration:** `MSG_APPBAR`, `testwindow_info windows[3]`, `testwindow_setpos()`, `do_events_until()`, `test_setpos()`, `test_appbarget()`.
- **Optional API probes:** Late-bound `MonitorFromWindow`, `GetCurrentProcessExplicitAppUserModelID`, `SHGetPropertyStoreForWindow` with graceful `win_skip` on absence.
- **Dependencies:** Win32 window/message loop, shell appbar protocol (`ABM_NEW/QUERYPOS/SETPOS/REMOVE`), COM property-store interfaces.
- **Integration role:** Encodes expected shell taskbar/appbar arbitration semantics Wine must match across edge docking and monitor contexts.
- **Risks:** Timing-sensitive message pumping (`WaitMessage`, timers), environment-dependent behavior (`broken()`/`win_skip` for legacy/broken Windows), global mutable state.
- **Study notes:** Core invariant is non-overlap of allocated rectangles after any appbar mutation; removal should trigger reflow of remaining bars.

### `sources/gaming/wine/dlls/shell32/tests/assoc.c`
- **Purpose:** Tests shell association COM objects (`IQueryAssociations`, `IApplicationAssociationRegistration`) for interface contracts and association lookups.
- **Important symbols/configuration:** `getstring_tests[]`, `getstring_test()`, `test_IQueryAssociations_*`, `test_IApplicationAssociationRegistration_QueryCurrentDefault()`.
- **Dependencies:** COM activation (`CoCreateInstance`), shell GUIDs/interfaces, registry manipulation under `HKEY_CLASSES_ROOT`.
- **Integration role:** Defines expected behavior for association initialization, string retrieval buffer semantics, and default app resolution paths.
- **Risks:** Registry write/delete side effects (permission-dependent, potential leftover keys on interrupted runs), OS-version divergence (`broken()` paths).
- **Behavioral focus:** Validates HRESULT correctness (`E_INVALIDARG`, `S_FALSE`, `ERROR_NO_ASSOCIATION` mappings), null-termination and length behavior under truncation flags.
- **Study notes:** This is a conformance contract for both success and failure surfaces, not just happy-path association queries.

### `sources/gaming/wine/dlls/shell32/tests/autocomplete.c`
- **Purpose:** End-to-end tests for `IAutoComplete`/`IAutoComplete2`/`IAutoCompleteDropDown` behavior with real edit controls and custom suggestion sources.
- **Important symbols/configuration:** `test_invalid_init()`, `test_init()`, `test_custom_source()`, `test_prefix_filtering()`, `test_string_enumerator()`, custom `string_enumerator` implementing `IEnumString` + `IACList`.
- **Dependencies:** COM class registration (`CLSID_AutoComplete`, `CLSID_ACLMulti`), Win32 edit control messaging, dropdown status APIs.
- **Integration role:** Captures nuanced UX/logic expectations: initialization rules, refcount behavior, prefix filtering, append/suggest interaction, reset/expand semantics.
- **Risks:** Highly event/timing sensitive (`Sleep`, message dispatch), focus/cursor-state dependency, behavior variance across legacy Windows.
- **Notable edge coverage:** WndProc hijacking tests robustness against modified `WM_GETTEXT`/`WM_SETTEXT`/`EM_SETSEL`; enumerator HRESULT semantics show which suggestions are ignored.
- **Study notes:** Best read as a behavioral spec for autocomplete state machine transitions triggered by user edits and source enumerator responses.

### `sources/gaming/wine/dlls/shell32/tests/brsfolder.c`
- **Purpose:** Validates `SHBrowseForFolder` dialog behavior, especially “Make New Folder” flow and `BFFM_SETSELECTION` message handling.
- **Important symbols/configuration:** `create_new_folder_callback`, timer-driven `make_new_folder_timer_callback`, `test_click_make_new_folder_button()`, `test_selection()`.
- **Dependencies:** COM init for `BIF_NEWDIALOGSTYLE`, filesystem operations, PIDL parsing via desktop `IShellFolder`, dialog command/message automation.
- **Integration role:** Ensures Wine matches shell folder-browser UX semantics and return-value behavior (new folder creation, selected PIDL).
- **Risks:** UI automation brittle to focus/timing (`SetTimer`, `keybd_event`), current-directory side effects, cleanup dependent on `SHFileOperation`.
- **Version-compat handling:** Explicit `broken()` allowances for older systems (Win9x/XP/2003 differences).
- **Study notes:** Test documents historical UX regression context (XP/2003 naming flow) and codifies expected modern behavior.

### `sources/gaming/wine/dlls/shell32/tests/ebrowser.c`
- **Purpose:** Comprehensive conformance suite for `IExplorerBrowser` and related interfaces/events/navigation/site integration.
- **Important symbols/configuration:** helpers (`ebrowser_instantiate`, `ebrowser_initialize`), custom interface mocks (`IExplorerBrowserEventsImpl`, `IExplorerPaneVisibilityImpl`, `ICommDlgBrowser3Impl`, `IServiceProviderImpl`), large scenario tests (`test_navigation`, `test_SetSite`, `test_folder_settings`, etc.).
- **Dependencies:** OLE/COM, shell PIDL and folder APIs, ExplorerBrowser control class, optional `SHCreateShellItem` function pointer.
- **Integration role:** Defines expected API surface, HRESULTs, event counts/order, window style/parenting, options persistence, browsing history semantics, and view capabilities.
- **Risks:** Message pump/timing sensitivity, many platform-specific `todo_wine`/`if(0)` crash guards, shared global event counters could hide cross-test coupling.
- **Behavioral depth:** Tests pre/post-initialize states, destroy semantics, advise/unadvise lifetime effects, `IShellBrowser` bridge behavior, and keyboard accelerator handling via `IInputObject`.
- **Study notes:** This file is effectively the highest-value behavioral contract for Wine’s ExplorerBrowser implementation; prioritize it when debugging navigation/event regressions.

