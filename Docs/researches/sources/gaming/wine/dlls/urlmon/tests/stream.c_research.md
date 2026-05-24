# Research: sources/gaming/wine/dlls/urlmon/tests/stream.c

Source group: `group-019537-0a945cdc1ab4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/urlmon/tests/stream.c`

- **Purpose**: Focused regression tests for `URLOpenBlockingStreamW` and `URLOpenStreamW`, validating callback sequencing, argument validation, and stream content for a local `file:///.../index.html` URL.
- **Core test scaffolding**: `DEFINE_EXPECT` + `SET_EXPECT`/`CHECK_CALLED` macros implement strict call-order/assertion tracking for `IBindStatusCallback` methods.
- **Important symbols**:
  - `BindStatusCallbackVtbl` / `BindStatusCallback`: custom `IBindStatusCallback` implementation.
  - `statusclb_OnProgress`, `statusclb_OnDataAvailable`, `statusclb_OnStopBinding`: verify protocol progress events and payload behavior.
  - `test_URLOpenBlockingStreamW`, `test_URLOpenStreamW`: primary API tests.
  - `create_file`, `set_file_url`, `INDEX_HTML`: local test fixture generation.
- **Configuration/behavior checks**:
  - Expects `GetBindInfo` to set `BINDF_ASYNCHRONOUS | BINDF_ASYNCSTORAGE | BINDF_PULLDATA`.
  - Validates `E_INVALIDARG` for null URL/output args.
  - Verifies progress notifications (`SENDINGREQUEST`, MIME available, begin/end download) and eventual `OnStopBinding`.
  - Includes `todo_wine` around `QueryInterface_IServiceProvider`, documenting current Wine/native divergence.
- **Dependencies**: COM/urlmon/wininet APIs (`IBindStatusCallback`, `IBinding`, `IStream`, `URLOpen*`), Wine test framework (`wine/test.h`).
- **Integration role**: Acts as a narrow contract test for stream-opening APIs and callback semantics, guarding compatibility of Wine `urlmon` behavior with Windows.
- **Risks/fragility**:
  - Event-code expectations are strict; platform/version differences can break tests.
  - Some checks are intentionally disabled (`if (0)` block in `OnDataAvailable`) pending internal hack removal.
  - Local filesystem assumptions (`CreateFileA`, cwd path shaping) can affect reproducibility.
- **Study notes**:
  - Read callback methods in this order: `GetBindInfo` → `OnStartBinding` → `OnProgress` → `OnDataAvailable`/`OnStopBinding`.
  - Compare `URLOpenBlockingStreamW` vs `URLOpenStreamW` to understand synchronous-return vs callback-driven data flow expectations.

## `sources/gaming/wine/dlls/urlmon/tests/url.c`

- **Purpose**: Large, protocol-spanning behavior suite for URLMon monikers/binding pipeline (`CreateURLMoniker`, `BindToStorage`, `BindToObject`, `URLDownloadToFileW`, async bind contexts, callback/service negotiation, protocol emulation).
- **Core architecture**:
  - Extensive expectation macros + many global state flags to script expected COM callback/interfacing sequences.
  - Implements multiple COM stubs/mocks: `IInternetProtocol`, `IHttpNegotiate2`, `IHttpSecurity`, `IServiceProvider`, `IPersistMoniker`, `IMonikerProp`, class factories.
  - Emulated protocol mode (`BINDTEST_EMULATE`) lets tests validate URLMon host behavior independent of real network stack timing/content.
- **Important symbols/configuration**:
  - `init_bind_test(...)` centralizes per-case protocol/flags/state setup.
  - `BINDTEST_*` flags drive scenarios: emulate protocol, bind-to-object, redirects, cache mode, no-callback, abort-at-start/progress, async switch, invalid cert CN handling.
  - `test_BindToStorage`, `test_BindToObject`, `test_URLDownloadToFile`, `test_URLDownloadToFile_abort`: primary scenario runners.
  - `Protocol_Start/Continue/Read/Abort/Terminate`: simulated protocol state machine (`prot_state`) for async/evented sequencing.
  - `statusclb_*` callback methods validate binding lifecycle, progress codes, MIME/format data, stream/file medium behavior, and bind results CLSID mapping.
- **Dependencies**:
  - URLMon/WinINet/MSHTML/SHLWAPI COM interfaces and GUIDs.
  - Wine test harness and compatibility annotations (`todo_wine`, `broken`, `win_skip`).
  - Network reachability and HTTPS certificate behavior for real HTTP/HTTPS/FTP paths.
- **Integration role**:
  - This is a high-value compatibility contract suite for Wine `urlmon`, covering interaction boundaries between bind context, protocol handlers, UI/security services, and data delivery semantics.
  - Also captures cross-IE-version quirks, preserving expected deviations and preventing regressions during reimplementation.
- **Risks/fragility**:
  - Heavy global mutable state and async event coordination (`complete_event`, `complete_event2`, message loop) can cause flakiness if sequence assumptions drift.
  - Live network and proxy/environment dependence (`proxy_active`, DNS, TLS, `can_do_https`) introduces nondeterminism.
  - Many version-conditional expectations (`todo_wine`, `broken`) can hide real regressions if not periodically re-baselined.
  - Test breadth makes local reasoning hard; a small change in one callback can cascade across many scenarios.
- **Study notes**:
  - Start with `START_TEST(url)` execution order, then trace `init_bind_test` and a single runner (`test_BindToStorage`) through callback expectations.
  - Treat emulated protocol path as the clearest model of URLMon contract; then compare native-path branches for observed WinINet/IE variability.
  - Map `BINDSTATUS_*` transitions to state variables (`download_state`, `prot_state`) to understand why specific assertions trigger.

