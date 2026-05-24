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
