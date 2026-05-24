# Research: sources/gaming/wine/dlls/ole32/tests/defaulthandler.c

Source group: `group-019292-14ef63d5e5e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ole32/tests/Makefile.in`
- **Purpose:** Declares the `ole32` test module build for Wine’s test harness (`TESTDLL = ole32.dll`).
- **Important configuration:**
  - `IMPORTS = oleaut32 ole32 user32 uuid gdi32 advapi32` defines runtime DLL dependencies needed by tests.
  - `SOURCES` enumerates per-feature test units (`clipboard.c`, `compobj.c`, `defaulthandler.c`, etc.) plus `testlib.c`/`testlib.spec` helper test DLL.
- **Integration role:** Central manifest for this test suite; adding/removing test files or imports happens here.
- **Risks:** Missing import or omitted source silently drops coverage area or causes unresolved symbols at link/runtime.
- **Study notes:** Treat this as the map of subsystem coverage inside `dlls/ole32/tests`.

## `sources/gaming/wine/dlls/ole32/tests/clipboard.c`
- **Purpose:** End-to-end behavioral tests for OLE clipboard/DataObject interop: format negotiation, marshaling paths, conversion behavior, ownership/refcounting, thread/apartment interactions, and message-chain edge cases.
- **Important symbols/configuration:**
  - `DataObjectImpl` and `EnumFormatImpl` implement test doubles for `IDataObject` / `IEnumFORMATETC`.
  - Instrumentation counters/flags: `DataObjectImpl_GetData_calls`, `DataObjectImpl_GetDataHere_calls`, `DataObjectImpl_EnumFormatEtc_calls`, `expect_DataObjectImpl_QueryGetData`.
  - Custom clipboard formats registered at runtime: `cf_stream`, `cf_storage`, `cf_global`, `cf_another`, `cf_onemore`.
  - Helper constructors: `DataObjectImpl_CreateText`, `DataObjectImpl_CreateComplex`, `create_storage`, `create_emf`, `create_dropped_file`.
- **Dependency surface:**
  - COM/OLE APIs (`OleSetClipboard`, `OleGetClipboard`, `OleFlushClipboard`, `IDataObject_*`, `ReleaseStgMedium`).
  - Win32 clipboard and window messaging APIs (`OpenClipboard`, `SetClipboardViewer`, `WM_DRAWCLIPBOARD`, `WM_CHANGECBCHAIN`).
  - Storage/stream APIs (`IStream`, `IStorage`, `ILockBytes`, `StgCreateDocfileOnILockBytes`).
- **Integration role:** Validates `ole32` clipboard proxy/wrapper semantics against Windows behaviors, including synthetic format handling and post-flush object behavior.
- **Risks / fragile zones:**
  - Heavy platform/version divergence (`broken(...)`, `todo_wine`, disabled crash blocks under `if (0)`).
  - Timing/thread sensitivity (`CreateThread`, waits, clipboard lock contention).
  - Global/shared state in tests (clipboard ownership, viewer chain, static counters) can make failures cascade.
- **Study notes:**
  - Start with `test_set_clipboard()` and `test_flushed_getdata()` for core lifecycle.
  - `test_nonole_clipboard()` explains OLE wrapping of raw Win32 clipboard data.
  - `test_consumer_refs()` is key for ownership/leak semantics expectations.

## `sources/gaming/wine/dlls/ole32/tests/compobj.c`
- **Purpose:** Broad conformance suite for COM/OLE core (`compobj`) behavior: initialization models, class/object activation, marshaling, registry/progid/clsid translation, activation-context redirection, threading, message pumping, allocator hooks, and newer optional APIs.
- **Important symbols/configuration:**
  - Dynamic API probes via function pointers (`pCoGetObjectContext`, `pCoGetApartmentType`, `pCoCreateInstanceFromApp`, etc.) to support cross-Windows-version coverage.
  - Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`) drive callback-order assertions.
  - In-memory class factory and interface stubs (`Test_ClassFactory`, `Test_Unknown`, `PSFactoryBuffer`, `IInitializeSpy`, `IMallocSpy`) simulate COM server behaviors.
  - Activation-context manifests (`actctx_manifest`, `actctx_manifest2`) are embedded test inputs for COM redirection/proxy-stub resolution.
- **Dependency surface:**
  - `ole32` COM activation/marshaling APIs, `advapi32` registry APIs, Win32 threading/message primitives.
  - Side-loaded resource DLL (`testlib.dll`) extracted at runtime for manifest/redirect tests.
- **Integration role:** Acts as regression net for COM runtime compatibility in Wine across legacy/new API behaviors and apartment models (STA/MTA/implicit MTA).
- **Risks / fragile zones:**
  - Very high environment sensitivity: registry permissions, IE/urlmon availability, OS-version-specific return codes.
  - Timing/message-loop dependent tests (`CoWaitForMultipleHandles`, cross-thread class object operations).
  - Many `todo_wine` and `broken(...)` expectations intentionally encode known divergence; behavior shifts can flip expected outcomes.
- **Study notes:**
  - High-value anchors: `test_CoGetClassObject`, `test_CoRegisterClassObject`, `test_CoWaitForMultipleHandles`, `test_CoGetPSClsid`, `test_IInitializeSpy`.
  - Use `init_funcs()` and manifest helpers (`activate_context`) first to understand conditional branches.
  - Distinguish tests for argument validation vs. semantic behavior vs. Windows-quirk compatibility.

## `sources/gaming/wine/dlls/ole32/tests/defaulthandler.c`
- **Purpose:** Focused tests for OLE default handler behavior, especially persistence stream initialization and runnable/class-factory activation paths.
- **Important symbols/configuration:**
  - `ole_stream_header_t` models expected `\1Ole` stream header content written by `IPersistStorage_InitNew`.
  - Test class factory (`ClassFactory`) with expectation hooks: `CF_QueryInterface_ClassFactory`, `CF_CreateInstance`, `CF_QueryInterface_IMarshal`.
  - `test_olestream()` verifies exact header fields (`version`, flags, moniker size).
  - `test_default_handler_run()` verifies `IRunnableObject_Run` behavior across in-proc vs local-server registration.
- **Dependency surface:** `OleCreateDefaultHandler`, `IPersistStorage`, `CoRegisterClassObject`/`CoRevokeClassObject`, storage APIs (`IStorage`, `ILockBytes`).
- **Integration role:** Regression checks for default handler wiring between persistence and activation/runtime class factory usage.
- **Risks / fragile zones:**
  - Gated behavior on `CoRegisterSurrogateEx` availability.
  - Multiple `todo_wine` expectations indicate known Wine/native deltas in run/activation sequence.
- **Study notes:**
  - `test_olestream()` is deterministic and good for binary format understanding.
  - `test_default_handler_run()` is better read alongside `compobj` class-object tests to connect activation semantics.

