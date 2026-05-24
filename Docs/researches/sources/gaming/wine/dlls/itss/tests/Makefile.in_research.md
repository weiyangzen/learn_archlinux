# Research: sources/gaming/wine/dlls/itss/tests/Makefile.in

Source group: `group-018929-993b03e909f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/itss/tests/Makefile.in`
- **Purpose:** Defines the Wine test DLL build for `itss` protocol tests.
- **Important symbols/configuration:**
- `TESTDLL = itss.dll` ties this test module to the `itss` component test target.
- `IMPORTS = ole32` declares COM/OLE runtime dependency required by the test code.
- `SOURCES = protocol.c rsrc.rc` compiles test logic plus embedded binary resource.
- **Dependencies:** Wine test harness/build system, `ole32`, resource compiler for `rsrc.rc`.
- **Integration role:** Entry point for including this test suite in Wine’s automated `dlls/itss` test build.
- **Risks:** Minimal logic here, but wrong imports/source list would silently drop COM/resource coverage.
- **Study notes:** This file confirms the suite is intentionally self-contained (test code + embedded CHM payload).

### FILE: `sources/gaming/wine/dlls/itss/tests/data.chm`
- **Purpose:** Binary CHM fixture consumed by protocol tests at runtime.
- **Important symbols/configuration:**
- Contains CHM/ITS structures (visible signatures like `ITSF`, `ITSP`) and compressed storage metadata.
- Includes `blank.html` content used in assertions (`<html></html>`, 13 bytes expected by tests).
- Appears to include metadata indicating old HTML Help compiler lineage (e.g., HHA version string in blob).
- **Dependencies:** Loaded via Win32 resource APIs (`FindResource`/`LoadResource`) and written to `test.chm`.
- **Integration role:** Ground-truth artifact for validating `its:` and `mk:@MSITStore:` protocol handlers.
- **Risks:** Binary fixture brittleness; any byte-level change can alter parser/progress behavior and break expectations.
- **Study notes:** Treat as immutable golden test data; regenerate only with intent and rebaseline all protocol expectations.

### FILE: `sources/gaming/wine/dlls/itss/tests/protocol.c`
- **Purpose:** End-to-end COM/protocol behavior test suite for ITSS-related URL protocols (`ITSProtocol` and `MkProtocol`).
- **Important symbols/configuration:**
- Expectation framework macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED` enforce callback order/occurrence.
- `CLSID_ITSProtocol` defined locally; also tests `CLSID_MkProtocol`.
- URL matrix (`blank_url1..9`, `wrong_url1..5`) exercises scheme variants, slash styles, encoding, traversal-like paths, malformed protocol names.
- `combine_tests[]` validates `IInternetProtocolInfo::CombineUrl` semantics and edge cases.
- Global knobs: `test_protocol`, `bindf`, `cache_file`, `expect_hrResult`, `read_protocol`.
- Stub COM sinks:
- `IInternetProtocolSink` implementation asserts status callbacks/data/result contract.
- `IInternetBindInfo` implementation controls returned bind flags.
- Core test helpers:
- `test_protocol_fail`, `protocol_start`, `test_protocol_url` verify start/read/lock/unlock/terminate behavior and stream semantics.
- `test_its_protocol_info` checks `ParseUrl` defaults and `CombineUrl` outputs/errors.
- `test_com_aggregation` validates COM aggregation forwarding and `CLASS_E_NOAGGREGATION` case.
- Lifecycle: `create_chm` writes resource `60` to `test.chm`; `delete_chm` cleanup; `START_TEST(protocol)` orchestrates setup/run/teardown with `OleInitialize`.
- **Dependencies:** `wine/test.h`, Win32 (`winbase`, `windef`), COM/OLE (`ole2`), URLMON (`urlmon`), Shlwapi, resource APIs, filesystem.
- **Integration role:** Regression guard for protocol handler compatibility, callback contract fidelity, URL-combine behavior, and COM aggregation correctness in Wine’s `itss` implementation.
- **Risks:**
- High sensitivity to callback ordering/status text differences across native/Wine versions.
- Contains `todo_wine` around `BINDSTATUS_CACHEFILENAMEAVAILABLE` for MK path, signaling known divergence.
- Uses exact HRESULT/code expectations; environment/platform differences can cause fragile failures.
- Global mutable test state means helper misuse can cause cross-test contamination.
- **Study notes:** Start from `test_protocol_url` for behavior flow, then `ProtocolSink_ReportProgress` for expected status contract; `combine_tests[]` is the URL semantics spec surrogate.

### FILE: `sources/gaming/wine/dlls/itss/tests/rsrc.rc`
- **Purpose:** Resource script embedding `data.chm` into the test binary.
- **Important symbols/configuration:**
- Resource entry `60 60 data.chm`.
- `@makedep: data.chm` ensures build dependency tracking for fixture changes.
- Comment documents fixture provenance: CHM built from project including `blank.html` with `<html></html>`.
- **Dependencies:** Win32 resource toolchain; headers `winbase.h`, `windef.h`.
- **Integration role:** Enables `protocol.c` to extract fixture without external runtime file dependencies.
- **Risks:** Resource ID/type coupling is hardcoded in `create_chm`; changing IDs breaks fixture extraction.
- **Study notes:** This is the bridge that makes the binary fixture reproducible in test runs without shipping loose test files.

