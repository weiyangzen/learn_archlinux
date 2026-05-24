## `sources/gaming/wine/dlls/mshtml/tests/events.c` (chunk `00001/00002`)

### Purpose
Large Wine conformance test module for `mshtml` event behavior, focused on IE-compat semantics across document modes (legacy vs IE9+).  
This chunk builds most of the test harness and many event test cases (click/focus/load/message/storage/unload/timeout/etc.), plus mock host/browser COM infrastructure.

### Important symbols and configuration
- Expectation framework:
  - `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED`, `CLEAR_CALLED`
  - Drives strict event ordering/call-presence assertions.
- Global test state:
  - `window`, `view`, `container_hwnd`, `document_mode`, `is_ie9plus`, `doc_complete`, `in_fire_event`.
- Mode-sensitive behavior:
  - Repeated `document_mode < 9` vs `>= 9` branches (argument shape, interface exposure, event object type, sync/async behavior).
- Core helpers:
  - COM/QI wrappers (`get_doc3_iface`, `get_elem*_iface`, `get_iframe_iface`).
  - Event inspectors (`test_event_args`, `test_attached_event_args`, `test_event_obj`, `test_storage_event`).
  - Event wiring (`elem_attach_event`, `add_event_listener`, `doc_attach_event`, CP `Advise/Unadvise` helpers).
- Event handler objects:
  - Built via `EVENT_HANDLER_FUNC_OBJ(...)` with custom `IDispatchExVtbl`.
  - Many handlers assert event source/type/ordering and return-value/cancel behavior.
- Host/container emulation:
  - In-place site/client site/doc site (`IOleInPlaceSite`, `IOleClientSite`, `IOleDocumentSite`).
  - Browser services (`IBrowserService`, `IShellBrowser`, `IDocObjectService`, `IWebBrowser2`, `IWebBrowserPriv`) mostly stubs.
  - `ITravelLog` mock returns fixed history length (`42`), used in window/history tests.
- Custom protocol stack:
  - `ProtocolHandler` implementing `IInternetProtocolEx` + `IWinInetHttpInfo`.
  - Supports delayed/asynchronous switching (`?delay_with_signal`) to test navigation/XHR event timing.

### Dependencies
- Heavy COM/Win32 + MSHTML surface:
  - `IHTMLDocument2/3/6`, `IHTMLWindow2/3/5/6/7`, `IHTMLElement*`, `IEventTarget`, DOM event interfaces, storage/XHR factories.
- Wine test infra:
  - `<wine/test.h>` (`ok`, `todo_wine`, `win_skip`, `trace`).
- URLMon/WinINet/Active Scripting hosting paths:
  - `IInternetSession`, `IInternetProtocolEx`, `IHttpNegotiate`, `IServiceProvider`, `IID_IActiveScriptSite`, `CGID_ScriptSite`.

### Integration role
- Acts as a high-value regression and compatibility suite for Wine’s `mshtml` implementation.
- Verifies:
  - Event dispatch signatures and interface types.
  - Capture/bubble + legacy `attachEvent` interplay.
  - `postMessage` caller/source plumbing through host service-provider chains.
  - Lifecycle ordering (`beforeunload`/`pagehide`/`unload`) including iframe sequencing.
  - Object identity/lifetime across navigation and mode switches.
  - Storage and XHR event semantics under async timing stress.

### Risks and fragility points
- Timing-sensitive loops (`pump_msgs`, worker-thread protocol delays) can be flaky.
- External URL references in tests increase environmental dependence.
- Extensive mode-conditional behavior can hide regressions in one branch.
- Many `todo_wine`/`broken(...)` expectations encode known divergence; can mask newly introduced regressions if not revisited.
- Host mocks are intentionally partial (`E_NOTIMPL` for many methods); tests may pass while real-host integration still has gaps.

### Study notes
- This chunk ends mid-function in `test_sync_xhr_events` (`IHTMLXMLHttpRequest_send(xhr[0], ...)`), so completion of async/sync XHR assertions is in chunk 2.
- For future edits, safest entry points are:
  - expectation macros,
  - event argument validators,
  - mode-gated branches (`document_mode` checks),
  - protocol-delay machinery (`delay_with_signal_handler` path).
