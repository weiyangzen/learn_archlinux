# Research: sources/gaming/wine/dlls/mshtml/tests/events.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/mshtml/tests/events.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/mshtml/tests/events.c/chunk-a123a69bf713-00001-of-00002_research.md` |
| 2 | 262144-267058 | `Docs/researches/chunks/sources/gaming/wine/dlls/mshtml/tests/events.c/chunk-a123a69bf713-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a123a69bf713-00001-of-00002`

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

### Chunk 2: `chunk-a123a69bf713-00002-of-00002`

## CHUNK Research Notes: `sources/gaming/wine/dlls/mshtml/tests/events.c` (bytes 262144-267058)

### Purpose in this chunk
This tail section is the test runner/orchestration end of `events.c`, plus a focused regression-style test (`test_navigation_during_notif`) and IE capability probing (`check_ie`). It wires together many event tests and controls version-gated coverage (notably IE9+ paths).

### Important symbols and configuration
- `test_navigation_during_notif()`
  - Creates a document, sets client site, advises `IPropertyNotifySink`, loads `about:setting` via `IPersistMoniker_Load`, then pumps messages until expected notification state transitions.
  - Uses globals/state flags:
    - `notif_doc`
    - `doc_complete`
    - `in_nav_notif_test`
    - `nav_notif_test_depth`
- `check_ie()`
  - Creates a doc and probes `IID_IHTMLDocument7` and `IID_IHTMLDocument5`.
  - Sets `is_ie9plus` if `IHTMLDocument7` is available.
  - Returns whether `IHTMLDocument5` is supported (minimum capability gate for running suite).
- `START_TEST(events)`
  - COM lifecycle: `CoInitialize` / `CoUninitialize`.
  - Initializes `main_thread_id`, creates `container_hwnd`, optionally shows it if `winetest_interactive`.
  - Executes many `run_test(...)` / `run_test_from_res(...)` cases, with conditional IE9+ extensions.
  - Runs non-`run_test` helpers (`test_empty_document`, `test_storage_events`, `test_sync_xhr_events`, `test_navigation_during_notif`, `test_document_close`).
  - Destroys window and skips on too-old IE (`win_skip("Too old IE\n")`).

### Dependencies
- COM/MSHTML interfaces: `IHTMLDocument2`, `IHTMLDocument5`, `IHTMLDocument7`, `IPersistMoniker`, `IPropertyNotifySink`, `IHTMLXMLHttpRequest`.
- URL moniker APIs: `CreateURLMoniker`, `IMoniker`.
- Win32 messaging/windowing: `GetMessageA`, `TranslateMessage`, `DispatchMessageA`, `ShowWindow`, `DestroyWindow`.
- Winetest framework macros/helpers: `ok`, `trace`, `SET_EXPECT`, `CHECK_CALLED`, `todo_wine`, `win_skip`, `run_test`, `run_test_from_res`.

### Integration role
This chunk is effectively the suite entrypoint control flow for this file: feature-detect engine level, run baseline + version-specific event tests, then cleanup. It is the integration hub connecting many per-feature test functions defined earlier in the file.

### Risks and edge cases
- Message pump loops in `test_navigation_during_notif` can stall if expected state (`in_nav_notif_test` transition / `doc_complete`) is not reached.
- Heavy reliance on global mutable flags can cause inter-test coupling if setup/teardown is incomplete.
- Version probing by interface availability may behave differently across host/compat layers.
- Comment indicates `test_document_close()` leaves view state dirty, so ordering is fragile (must run last).

### Study notes
- If investigating failures, prioritize:
  1. Capability gate outcome (`check_ie`, `is_ie9plus`).
  2. Message-loop exit conditions in navigation notification test.
  3. Cleanup ordering (`set_client_site(FALSE)`, interface `Release`, window destroy).
- Because this is a partial chunk, definitions of helper functions/globals are outside scope and should be read from earlier parts of `events.c` before changing behavior.
