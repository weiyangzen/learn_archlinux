# Research: sources/gaming/wine/dlls/hlink/tests/browse_ctx.c

Source group: `group-018878-a1df3266c878`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/hlink/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for `hlink.dll`.
- **Important configuration**:
  - `TESTDLL = hlink.dll` binds this test suite to the `hlink` DLL target.
  - `IMPORTS = hlink ole32` links against hyperlink APIs and COM base services.
  - `SOURCES = browse_ctx.c hlink.c` splits coverage into browse-context behavior and broader hyperlink API behavior.
- **Dependencies**: Wine test harness build system, `hlink` implementation, `ole32` COM runtime.
- **Integration role**: Entry point for compiling and running these tests inside Wine’s DLL conformance test pipeline.
- **Risks**:
  - Missing/changed imports can silently shift failures from behavior to load/link time.
  - Test coverage is only as complete as the two listed source files.
- **Study notes**:
  - Start here to confirm test composition and runtime dependencies before debugging failures in individual tests.

## `sources/gaming/wine/dlls/hlink/tests/browse_ctx.c`
- **Purpose**: Focused conformance tests for `IHlinkBrowseContext` creation, initialization semantics, browse window info, object registration/retrieval, and interface negotiation.
- **Important symbols/configuration**:
  - `test_SetInitialHlink`: verifies one-time initialization and stack navigation IDs (`HLID_CURRENT/NEXT/PREVIOUS`).
  - `test_BrowseWindowInfo`: validates `Get/SetBrowseWindowInfo` argument handling and full struct round-trip.
  - Stub `IUnknown` (`UnknownVtbl` + `Unknown`) used to test `Register/GetObject/Revoke`.
  - `test_interfaces`: confirms `HlinkCreateBrowseContext` rejects unsupported requested interfaces.
- **Dependencies**:
  - COM APIs (`CoInitialize`, `CreateBindCtx`, moniker APIs).
  - `hlink.h` interfaces (`IHlinkBrowseContext`, `IHlink`).
  - Wine assertions (`ok`, `wine_dbgstr_w`).
- **Integration role**:
  - Acts as a narrow behavioral contract for browse-context state machine and object table behavior used by navigation flows elsewhere.
- **Risks**:
  - Heavy reliance on exact HRESULT values (`CO_E_ALREADYINITIALIZED`, `MK_E_UNAVAILABLE`, `E_FAIL`) can break with subtle upstream behavioral changes.
  - Stub object refcount methods are synthetic and only validate routing, not lifetime correctness under real ownership patterns.
- **Study notes**:
  - Useful baseline when debugging failures in stack handling or browse context object lookup during hyperlink navigation.

## `sources/gaming/wine/dlls/hlink/tests/hlink.c`
- **Purpose**: Large integration-style conformance suite for `hlink.dll`, covering object creation, reference mutation, persistence format, navigation flows (sync/async), extension services, site integration, cloning, and stack updates.
- **Important symbols/configuration**:
  - Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`) implement call-order/call-occurrence assertions for COM callback choreography.
  - Extensive static byte arrays (`expected_hlink_data*`) validate `IPersistStream_Save` binary output, including alternate IE7/Win10 variants.
  - Custom stub COM objects:
    - `Moniker`, `HlinkTarget`, `HlinkBrowseContext`, `BindStatusCallback`, `HlinkSite`, `IHlinkFrame` test specific interaction paths and callback contracts.
  - `todo_wine` and `broken(...)` annotations explicitly track known Wine-vs-Windows behavior gaps.
- **Dependencies**:
  - Core COM/OLE (`ole32`, monikers, bind contexts, streams, persistence).
  - Hyperlink interfaces (`IHlink`, `IHlinkTarget`, `IHlinkSite`, `IHlinkBrowseContext`, `IHlinkFrame`).
  - URL/binding-related interfaces (`IBindStatusCallback`, `IAuthenticate`, `IHttpNegotiate`, `IServiceProvider`).
- **Integration role**:
  - Primary behavioral spec for Wine’s `hlink` implementation across API surface and cross-component interactions.
  - Exercises both standalone APIs (`HlinkCreateFromString`, `HlinkParseDisplayName`, `HlinkGetSpecialReference`) and end-to-end navigation orchestration.
- **Risks**:
  - Some tests are intentionally non-deterministic across Windows versions (alternate serialized blobs, Win10 byte exceptions), so regression triage must separate real breakage from platform variance.
  - Interactive navigation branches (`winetest_interactive`) can open browser windows and are skipped in non-interactive CI, leaving partial coverage.
  - Async binding state (`async_bind`, stored callback pointers, refcount checks) is sensitive to lifecycle mistakes and may fail with timing/ownership changes.
  - Disabled crash-prone/undefined-behavior probes (`if (0)` blocks) document edge behavior but remain unexecuted.
- **Study notes**:
  - Read in layers: helper stubs/macros first, then targeted tests (`test_Hlink*`), then full navigation path (`test_Hlink_Navigate`).
  - For persistence or navigation regressions, map failures back to corresponding expected-call block or expected-byte array before touching implementation.

