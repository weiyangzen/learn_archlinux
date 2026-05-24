# Research: sources/gaming/wine/dlls/ieframe/tests/webbrowser.c

Source group: `group-018899-1a41a0766595`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ieframe/tests/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ieframe/tests/Makefile.in)
- **Purpose:** Builds Wine test DLL `ieframe.dll` test suite for ieframe-related behaviors.
- **Important symbols/configuration:** `TESTDLL=ieframe.dll`; `IMPORTS=ole32 oleaut32 user32 gdi32 advapi32`; `SOURCES=ie.c intshcut.c webbrowser.c`.
- **Dependencies:** COM/OLE runtime plus Win32 UI/system libs declared via `IMPORTS`.
- **Integration role:** Aggregates three focused test sources into one test module in Wine’s test harness.
- **Risks:** Missing import/source updates will silently skew coverage; build wiring is minimal and easy to drift from source reality.
- **Study notes:** Use this file first to map test surface area and link-level dependencies.

### [/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ieframe/tests/ie.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ieframe/tests/ie.c)
- **Purpose:** Verifies `InternetExplorer`/`InternetExplorerManager` COM activation and core `IWebBrowser2` navigation/event semantics.
- **Important symbols/configuration:** Expectation macros (`SET_EXPECT`, `CHECK_CALLED`); event sink `Dispatch_Invoke`; `advise_cp()` for `DIID_DWebBrowserEvents2`; `test_navigate()` message-loop wait; `navigate_timeout()` fail-safe; `get_window_url()` via `SID_SHTMLWindow`.
- **Dependencies:** `exdisp`, `mshtml`, `IServiceProvider`, connection points, Win32 timer/message loop, live HTTP URLs.
- **Integration role:** Acts as a compact contract test for ieframe↔mshtml navigation callbacks, URL reporting, and object lifetime/refcount behavior.
- **Risks:** Network/timing sensitivity (`test.winehq.org`, timeout path), environment-dependent `NAVIGATEERROR` URL shape, hardcoded window class expectation (`IEFrame`), and skip-based pass paths.
- **Study notes:** Event ordering checks are the key artifact; follow `test_InternetExplorer()` then `Dispatch_Invoke()` cases to understand expected callback sequence.

### [/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ieframe/tests/intshcut.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ieframe/tests/intshcut.c)
- **Purpose:** Documents `CLSID_InternetShortcut` behavior (`IUniformResourceLocator*`, `IPersistFile`, property storage, load/save semantics).
- **Important symbols/configuration:** `test_Aggregability()`, `test_QueryInterface()`, `test_NullURLs()`, `test_SetURLFlags()`; property IDs `PID_IS_ICONFILE`/`PID_IS_ICONINDEX`; property set `FMTID_Intshcut`; URL transform helper `check_string_transform`.
- **Dependencies:** COM/OLE initialization, temp filesystem I/O, structured storage/property APIs (`IPropertySetStorage`, `IPropertyStorage`), shell URL interfaces.
- **Integration role:** Defines compatibility expectations for `.url` parsing/persistence and URL normalization behavior used by ieframe shortcut handling.
- **Risks:** Temporary filename reuse (`testshortcut.url`, `test.url`) can collide; several `todo_wine` blocks indicate known divergence (especially post-save property persistence).
- **Study notes:** The strongest behavioral spec is the write/read roundtrip in `test_ReadAndWriteProperties()` plus `IURL_SETURL_FL_GUESS_PROTOCOL` normalization cases.

### [/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ieframe/tests/webbrowser.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ieframe/tests/webbrowser.c)
- **Purpose:** Large conformance suite for the `WebBrowser` ActiveX control as an embeddable OLE/COM document host component.
- **Important symbols/configuration:** Massive expectation matrix (`DEFINE_EXPECT(...)`), host stubs (`ClientSite`, `InPlaceSite`, `InPlaceFrame`, `DocHostUIHandler`, `OleContainer`, `ServiceProvider`, `OleCommandTarget`), state flags (`is_first_load`, `use_container_olecmd`, `use_container_dochostui`, `dwl_flags`), and scenario drivers (`test_WebBrowser`, `test_download`, `test_Navigate2`, `test_Refresh`, `test_WebBrowserV1`, `test_WebBrowser_DoVerb`).
- **Dependencies:** Broad Win32/COM surface (`exdisp`, `mshtml`, OLE in-place activation, connection points, command routing), runtime `ieframe.dll` export `SetQueryNetSessionCount`, registry (`IEHarden`), window/message pump, and optional network access for HTTP navigation.
- **Integration role:** Serves as the primary behavioral contract for ieframe-hosted browser lifecycle: activation, UI hosting callbacks, event ordering, command dispatch (`ExecWB`/`QueryStatusWB`), navigation history, external automation objects, and COM aggregation.
- **Risks:** High flakiness potential from asynchronous message-driven flows and external HTTP; many `todo_wine`/`broken(...)` relaxations can hide regressions; extensive mutable globals create order coupling; locale/security mode differences change assertions.
- **Study notes:** Start with `init_test()` and `test_WebBrowser()` to see scenario composition, then trace callback plumbing via `WebBrowserEvents2_Invoke` and host interface stubs to understand expected cross-interface call chains.

