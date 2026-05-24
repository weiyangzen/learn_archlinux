# Research: sources/gaming/wine/dlls/mshtml/tests/htmldoc.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/mshtml/tests/htmldoc.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/mshtml/tests/htmldoc.c/chunk-8b18ff9634a5-00001-of-00002_research.md` |
| 2 | 262144-318939 | `Docs/researches/chunks/sources/gaming/wine/dlls/mshtml/tests/htmldoc.c/chunk-8b18ff9634a5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8b18ff9634a5-00001-of-00002`

## `sources/gaming/wine/dlls/mshtml/tests/htmldoc.c` (CHUNK `chunk-8b18ff9634a5-00001-of-00002`)

### Purpose
This chunk is the core host-simulation test harness for Wine `mshtml` document behavior. It emulates an embedders’ COM environment and validates `mshtml` navigation/lifecycle semantics (activation, binding, readyState transitions, command routing, events, and history).

### Important Symbols / Configuration
- **Expectation framework**: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`, `todo_wine`, `broken` patterns drive strict call-order assertions.
- **Global state machine**:
  - `load_state` enum (`LD_DOLOAD`, `LD_LOADING`, `LD_INTERACTIVE`, `LD_COMPLETE`, etc.).
  - Flags like `is_ie9plus`, `support_wbapp`, `asynchronous_binding`, `editmode`, `is_mhtml`, `loading_js`, `loading_hash`, `is_refresh`, `is_from_hist`.
- **Synthetic content/URLs**: `html_page`, `mhtml_page`, `css_data`, `doc_url`, `http_urlW`.
- **Host/service mocks**:
  - UI/container: `ClientSite`, `InPlaceSiteWindowless`, `InPlaceFrame`, `DocumentSite`, `DocHostUIHandler`.
  - Navigation/binding: `Moniker`, `Binding`, `Protocol`, `ClassFactory`, `Stream`, `WinInetHttpInfo`.
  - Browser integration: `ShellBrowser`, `BrowserService`, `DocObjectService`, `TravelLog`, `NewWindowManager`.
  - Script/event surfaces: ambient `IDispatch`, `EventDispatch`, `WBE2Sink`, connection-point mocks.
- **Key test drivers**: `test_Load`, `test_download`, `test_put_href`, `test_super_navigate`, `test_refresh`, `test_reload`, `test_open_window`, `test_window_close`, `test_OleCommandTarget`, `test_exec_editmode`, etc.

### Dependencies
- Heavy Win32/COM/MSHTML surface: `ole2`, `mshtml.h`, `docobj`, `docobjectservice`, `wininet`, `hlink`, `exdisp`, `shobjidl`, `perhist`, `dispex`, etc.
- Uses message pump (`GetMessage/DispatchMessage`) and custom `WM_CONTINUE_BINDING` for async binding simulation.
- Registry and shell association access in `get_mime_type_display_name()` (`HKCR\MIME\Database\Content Type`, `AssocQueryStringW`).

### Integration Role
This file acts as an end-to-end contract test for how `mshtml` interacts with a real container:
- COM `QueryInterface` matrix coverage for host/document/browser interfaces.
- Protocol/bind callback flow (`BindToStorage` → `OnStartBinding` → `OnDataAvailable` → `OnStopBinding`).
- Command group behavior (`CGID_MSHTML`, `CGID_ShellDocView`, `CGID_Explorer`, `CGID_DocHostCmdPriv`, etc.).
- Navigation APIs (location changes, `SuperNavigate`, refresh/reload/history restoration).
- Event propagation (`readyState`, property notify, document/webbrowser events, window closing).

### Risks / Fragility
- Extremely stateful globals; tests are order-sensitive and can fail from minor timing/order changes.
- Async/message-loop behavior introduces race potential.
- Strong IE-version branching (`todo_wine`, `broken`) means behavior is intentionally non-uniform across environments.
- Locale/OS variability (English UI checks, MIME registry expectations) can affect outcomes.
- Many mock methods intentionally `ok(0, "unexpected call")` + `E_NOTIMPL`; newly introduced engine calls may break tests immediately.

### Study Notes
- Read this as a **host contract specification** rather than business logic.
- Track these primary flows first: `test_Load()` → `Moniker_BindToStorage()` → `continue_binding()` → `OleCommandTarget_Exec()` + `PropertyNotifySink_OnChanged()`.
- Focus on transitions around `load_state`, `readystate_set_loading`, and command/event expectations; that is where most behavioral assertions concentrate.
- Chunk is partial and ends mid-function (`test_StreamInitNew`), so final cleanup/assertion behavior continues in chunk 2.

### Chunk 2: `chunk-8b18ff9634a5-00002-of-00002`

## `sources/gaming/wine/dlls/mshtml/tests/htmldoc.c` (chunk `8b18ff9634a5-00002-of-00002`)

### Purpose
This chunk is the main scenario matrix for `mshtml` document behavior tests. It validates COM interface exposure, navigation/loading modes, host integration callbacks, editing/UI activation, protocol handling, service-provider behavior, and aggregation semantics across multiple IE-version behaviors.

### Important Symbols / Configuration
- Core orchestrators:
  - `test_HTMLDocument`, `test_MHTMLDocument`, `test_HTMLDocument_http`, `test_HTMLDocument_hlink`
  - `test_HTMLDocument_StreamLoad`, `test_HTMLDocument_StreamInitNew`
  - `test_editing_mode`, `test_UIActivate`, `test_iframes`, `test_submit`
- Interface/COM coverage:
  - `test_QueryInterface`, `test_QueryService`, `test_ServiceProvider`, `test_com_aggregation`, `test_HTMLDoc_ISupportErrorInfo`
- Markup/document internals:
  - `test_MarkupContainer`, `test_MarkupServices_ParseString`, `test_MarkupServices`
- State/config globals toggled per scenario:
  - `support_wbapp`, `ipsex`, `ipsw`, `load_from_stream`, `call_UIActivate`, `editmode`, `is_mhtml`, `documents_to_load`, `testing_submit`, `asynchronous_binding`
- Version gating and compatibility:
  - `check_ie()` sets `is_ie9plus`
  - `todo_wine`, `CHECK_CALLED_BROKEN`, and explicit IE-version comments capture known divergence
- Event expectation framework:
  - heavy use of `SET_EXPECT*`, `CHECK_CALLED*`, `CLEAR_CALLED` to verify callback/event ordering
  - `test_iframe_download` includes a message-pump wait loop with `timeout_ms = 3000`

### Dependencies
- COM/OLE/MSHTML interfaces: `IHTMLDocument2+`, `IOleObject`, `IOleDocumentView`, `IServiceProvider`, `IMarkupServices`, `IHTMLWindow2`, `IHTMLFormElement`, `IClassFactory`, etc.
- URL moniker/protocol stack: `CreateURLMoniker`, `CoInternetGetSession`, `IInternetSession_RegisterNameSpace`
- WinINet cookie API: `InternetGetCookieW`
- Test harness helpers/macros defined elsewhere in file/project (`create_document`, `test_Persist`, `test_download`, etc.).

### Integration Role
- This is effectively the execution tail and top-level test driver (`START_TEST(htmldoc)`).
- It stitches together host/container mock behavior with `mshtml` object lifecycle and navigation flows.
- It exercises both synthetic protocol (`winetest:`) and HTTP paths, then verifies state transitions (`readyState`, moniker, close/deactivate behavior) and host callback contracts.

### Risks / Fragility
- Global mutable state shared across tests increases order-dependency risk.
- Timing-sensitive async checks (`GetMessage` loop + fixed timeout) can be flaky under load/slow environments.
- Version-specific expectations are numerous; regressions may be false positives/negatives if IE behavior assumptions shift.
- Some tests require interactive/non-hardened IE conditions; environment-dependent skips alter coverage.

### Study Notes
- Read `START_TEST(htmldoc)` first to understand scenario order and prerequisites.
- Track `init_test()` reset semantics before each scenario; many behaviors depend on flag combinations.
- For failures, inspect expectation macro mismatches first (often sequencing/host-callback issues).
- `test_HTMLDocument_http()` and `test_editing_mode()` are high-density paths that cover many integration surfaces in one flow.
