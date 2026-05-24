# Research: sources/gaming/wine/dlls/ole32/tests/hglobalstream.c

Source group: `group-019293-e7054ce80718`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ole32/tests/dragdrop.c`

- **Purpose:** Validates OLE drag-and-drop behavior (`RegisterDragDrop`, `RevokeDragDrop`, `DoDragDrop`) including call ordering, effect propagation, cancellation/drop outcomes, and cleanup behavior.
- **Important symbols/configuration:** `method` enum + `method_call` + `call_lists` drive an expected call-sequence state machine via `check_expect()`. `test_reentrance` toggles message-loop reentrancy stress inside `DropSource_QueryContinueDrag`.
- **Key dependencies:** Win32/OLE COM APIs (`OleInitialize`, `DoDragDrop`, `IDropTarget`, `IDropSource`, `IDataObject`, `IEnumFORMATETC`), Wine test macros (`ok`, `todo_wine`, `broken`), window/message APIs.
- **Integration role:** Serves as behavioral spec for `ole32` drag-drop internals by simulating source/target/data-object vtables and checking exact callback contracts across multiple OS-compat scenarios.
- **Risks/fragility:** Sequence-driven assertions are brittle to benign callback-order changes; several OS-version branches (`broken`, comments for NT4/Win8) indicate portability variance; reentrancy test relies on message timing/capture state.
- **Study notes:** Start with `call_lists` to understand expected flows, then map to mock vtable methods and `test_DoDragDrop()` loop; `test_mismatched_cleanup()` is isolated in child process to avoid apartment-state contamination.

## `sources/gaming/wine/dlls/ole32/tests/errorinfo.c`

- **Purpose:** Tests COM error-info lifecycle (`CreateErrorInfo`, `SetErrorInfo`, `GetErrorInfo`) and argument validation behavior.
- **Important symbols/configuration:** `CLSID_WineTest` and fixed wide strings for description/help/source; single `test_error_info()` sequence verifies set/get/consume semantics and invalid reserved-arg handling.
- **Key dependencies:** `ICreateErrorInfo`, `IErrorInfo`, core OLE functions from `objbase.h`, Wine test assertions.
- **Integration role:** Defines expected thread-local error object behavior for `ole32` implementation consistency.
- **Risks/fragility:** Small surface; primary risk is API behavior differences on edge validation paths, but expectations here are straightforward.
- **Study notes:** Focus on “first `GetErrorInfo` succeeds, second returns `S_FALSE` and NULL” as the key consumption contract.

## `sources/gaming/wine/dlls/ole32/tests/hglobalstream.c`

- **Purpose:** Exercises `CreateStreamOnHGlobal` stream semantics: seek/setsize bounds, read/write behavior, cloning, copy semantics, and invalid/freed backing memory behavior.
- **Important symbols/configuration:** `CHECK_EXPECTED_METHOD` validates `IStream_CopyTo` call path using `Test_Stream`; `stream_info()` centralizes handle/size/position introspection via `GetHGlobalFromStream` + `Stat` + `Seek`.
- **Key dependencies:** COM `IStream`, global memory APIs (`GlobalAlloc/Free/Lock`), storage constants (`STG_E_SEEKERROR`, `STGTY_STREAM`), Wine `broken` checks for platform differences.
- **Integration role:** Acts as regression suite for stream-on-memory implementation details and compatibility quirks (32-bit style limit behavior, overflow handling, clone handle sharing).
- **Risks/fragility:** Many boundary-value checks depend on legacy/native quirks; tests intentionally encode oddities (ignoring high parts, overflow wrap differences on Win8+), so behavior can diverge by platform/version.
- **Study notes:** Read by theme: `test_streamonhglobal` (core semantics), `test_copyto` (delegation contract), `test_freed_hglobal` (robustness after external free), `test_IStream_Clone` (shared backing + lifetime).

## `sources/gaming/wine/dlls/ole32/tests/marshal.c`

- **Purpose:** Comprehensive marshalling/lifetime/apartment test suite for COM in `ole32`, covering in-proc proxies/stubs, cross-thread marshal/unmarshal, table-weak/strong semantics, free-threaded marshaler, message filter/reentrancy, local-server registration, GIT, channel hooks, and related primitives.
- **Important symbols/configuration:**  
  - `cLocks`, `external_connections`, `with_external_conn`, `last_release_closes` track object/stub/proxy lifetime behavior.  
  - `start_host_object*`, `release_host_object`, `end_host_object` orchestrate host apartments and marshal-data ownership rules.  
  - Custom wrappers (`ProxyBufferWrapper`, `StubBufferWrapper`, `PSFactoryBuffer`) intercept proxy/stub connect/invoke/disconnect and verify channel context.  
  - Large test matrix loops once with and once without `IExternalConnection` (`do { ...; with_external_conn = !with_external_conn; } while (with_external_conn);`).
- **Key dependencies:** Core COM and RPC-marshalling APIs (`CoMarshalInterface`, `CoUnmarshalInterface`, `CoReleaseMarshalData`, `IMarshal`, `IPSFactoryBuffer`, `IRpc*Buffer`), threading/events/windows message loop, registry APIs for handler tests, optional exports (`CoIncrementMTAUsage`, `CoGetApartmentType`, etc.).
- **Integration role:** This is effectively a behavioral contract suite for `ole32` marshalling internals, apartment transitions, proxy correctness, and shutdown/disconnect edge cases.
- **Risks/fragility:**  
  - Heavy reliance on timing (`WaitForSingleObject` timeouts) and message pumping can be flaky under load.  
  - Many `todo_wine`/`broken` expectations reflect known divergences across Windows versions.  
  - Global mutable state and apartment transitions mean ordering matters; leakage between tests is a risk if setup/teardown regresses.
- **Study notes:**  
  - First learn shared harness pieces (`LockModule`, host thread helpers, custom class factories).  
  - Then study thematic clusters: basic marshal lifecycle, weak/strong table semantics, apartment shutdown/wrong-thread behavior, custom marshaler/object-ref format, UI/message reentrancy, and local-server/GIT utilities.  
  - `test_channel_hook()` is intentionally last because channel hooks are not unregistered.

