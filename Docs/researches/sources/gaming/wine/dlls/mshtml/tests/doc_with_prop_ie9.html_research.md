# Research: sources/gaming/wine/dlls/mshtml/tests/doc_with_prop_ie9.html

Source group: `group-019091-943cb8c1b2f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mshtml/tests/Makefile.in`
- **Purpose**: Build manifest for the `mshtml` test DLL (`mshtml.dll`) in Wine’s test harness.
- **Important symbols/configuration**:
  - `TESTDLL = mshtml.dll`
  - `IMPORTS` links COM/UI/network-related Win32 DLLs (`ole32`, `oleaut32`, `urlmon`, `wininet`, `user32`, etc.).
  - `SOURCES` enumerates all test units and resources (`activex.c`, `script.c`, `test_tlb.idl`, `rsrc.rc`, etc.).
- **Dependencies**: Wine test build system + imported system DLL interfaces.
- **Integration role**: Declares the full mshtml test module composition; controls which test sources get compiled into the same test binary.
- **Risks**: Missing/extra source entry or import causes link/runtime failures and silent test coverage drift.
- **Study notes**: Use this file first to map test surface area and cross-reference source names with behavior domains (DOM, script, protocol, ActiveX).

### `sources/gaming/wine/dlls/mshtml/tests/activex.c`
- **Purpose**: High-fidelity COM/ActiveX integration test for mshtml object hosting, activation, scripting dispatch, connection points, and lifecycle behavior.
- **Important symbols/configuration**:
  - Expectation framework macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED` to validate exact call sequences.
  - Test modes: `TEST_FLASH`, `TEST_NOQUICKACT`, `TEST_DISPONLY` control exposed interfaces/behavior.
  - Core fake control identity: `CLSID_TestActiveX`, `IID_ITestActiveX`, registration string `TESTACTIVEX_CLSID`.
  - Embedded HTML fixtures: `object_ax_str`, `event_binding_str`.
  - Major COM stubs/vtables:
    - Control side: `IOleControl`, `IQuickActivate`, `IPersistPropertyBag`, `IDispatch`, `IProvideClassInfo`, `IConnectionPointContainer`, `IViewObjectEx`, `IOleObject`, `IOleInPlaceObjectWindowless`.
    - Host side: `IOleClientSite`, `IOleInPlaceSite`, `IOleDocumentSite`, `IServiceProvider`, `IPropertyNotifySink`.
  - Critical helpers: `ax_qi`, `create_doc`, `release_doc`, `register_activex`, `test_*` functions.
- **Dependencies**:
  - COM/OLE/mshtml headers (`mshtml.h`, `docobj.h`, `mshtmhst.h`, `objsafe.h`, etc.).
  - Test type library (`test_tlb.idl`/`test_tlb.h`) and GUID init.
  - Win32 windowing (container/plugin HWND creation) and registry APIs for class registration.
- **Integration role**:
  - Simulates both ActiveX control and host/container to verify mshtml’s orchestration path.
  - Exercises multiple activation paths: QuickActivate present/absent, dispatch-only object, event binding, dynamic `createElement('object')`.
  - Validates dispatch/property semantics (`DISPID_READYSTATE`, script calls/props), connection point advise/unadvise, and wrapper behavior (see comments referencing `ifacewrap.c`).
- **Risks**:
  - Highly order-sensitive; expectation failures can cascade and obscure root cause.
  - Global mutable state (`client_site`, `plugin_hwnd`, `sink_disp`, `activex_refcnt`) makes tests fragile under concurrency/reentrancy.
  - Intentional `todo_wine`/IE-version divergences indicate known behavioral gaps; brittle against engine behavior changes.
  - Registry mutation under `HKCR` for test control can fail due to permissions/environment hardening.
- **Study notes**:
  - Read top-down by lifecycle: class registration -> doc creation -> object activation -> script/event interaction -> teardown.
  - Track interface exposure through `ax_qi` to understand each mode’s behavior delta.
  - `test_flash_ax`, `test_noquickact_ax`, `test_event_binding`, `test_create_element` are the main scenario anchors.

### `sources/gaming/wine/dlls/mshtml/tests/asyncscriptload.js`
- **Purpose**: Async script-loading behavior tests for dynamically created `<script>` elements and load/onreadystatechange ordering.
- **Important symbols/configuration**:
  - Shared harness globals: `async_test`, `guard`, `ok`, `next_test`, `external.writeStream`.
  - Cases:
    - `detached_script_elem`: src set before attachment; verifies execution/readyState transition semantics.
    - `attached_script_elem`: two attached dynamic scripts; verifies immediate evaluation on load independent of DOM order.
    - `append_script`: append then set `src`; records readyState flow.
    - final guarded block: ensures `window.load` isn’t fired before blocking script execution finishes.
- **Dependencies**:
  - Browser test harness (nonstandard `external.writeStream` stream injector).
  - `jsstream.php?...` endpoint contract for deferred script body delivery.
- **Integration role**: Complements C-side mshtml tests with in-document JS timing semantics and event ordering checks.
- **Risks**:
  - Timing-sensitive (`setTimeout`, readyState callbacks) and susceptible to flakiness under scheduling variance.
  - Relies on host-provided streaming API and endpoint naming conventions.
- **Study notes**:
  - Focus on readyState assertions vs execution flags; these encode expected IE-like semantics.
  - Map each `writeStream(key, code)` to the matching `src` query key.

### `sources/gaming/wine/dlls/mshtml/tests/blank.html`
- **Purpose**: Minimal empty HTML fixture.
- **Important symbols/configuration**: Plain `<html></html>`.
- **Dependencies**: None beyond loader.
- **Integration role**: Baseline document for tests that need no script/meta/environment directives.
- **Risks**: Very low; mainly ensures predictable empty DOM.
- **Study notes**: Useful control fixture when isolating side effects from compatibility/meta headers.

### `sources/gaming/wine/dlls/mshtml/tests/blank_ie10.html`
- **Purpose**: Minimal fixture forcing IE10 document mode.
- **Important symbols/configuration**: `<meta http-equiv="x-ua-compatible" content="IE=10" />`.
- **Dependencies**: mshtml support for X-UA-Compatible parsing.
- **Integration role**: Enables mode-specific behavior checks without extra page complexity.
- **Risks**: Behavior can differ if host ignores/overrides compatibility mode policy.
- **Study notes**: Compare with `blank.html` when investigating doc-mode-gated regressions.

### `sources/gaming/wine/dlls/mshtml/tests/doc_with_prop.html`
- **Purpose**: Fixture that sets a custom `document` property via inline JS.
- **Important symbols/configuration**: `document.prop = 137;`.
- **Dependencies**: Script execution during parse.
- **Integration role**: Simple probe for script execution timing and document object mutability in default mode.
- **Risks**: Depends on script execution being enabled and synchronous enough for tests expecting immediate state.
- **Study notes**: Pair with IE9 variant to compare mode-specific object model behavior.

### `sources/gaming/wine/dlls/mshtml/tests/doc_with_prop_ie9.html`
- **Purpose**: IE9-mode version of `doc_with_prop.html`.
- **Important symbols/configuration**:
  - X-UA-Compatible meta: `IE=9`.
  - Same script payload: `document.prop = 137;`.
- **Dependencies**: Compatibility mode handling + parser script execution.
- **Integration role**: Isolates IE9 document-mode differences while keeping content constant.
- **Risks**: Same as above plus mode-forcing reliability in host environment.
- **Study notes**: Best used for A/B checks against non-IE9 fixture to detect regressions tied to legacy mode semantics.

