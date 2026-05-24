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
