# Research: sources/gaming/wine/dlls/qdvd/tests/navigator.c

Source group: `group-019347-2bf766c1d8c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/qdvd/tests/Makefile.in`
- **Purpose**: Defines the Wine test module for `qdvd.dll` and which test sources are compiled into it.
- **Important configuration**
  - `TESTDLL = qdvd.dll`: binds tests to the qdvd component.
  - `IMPORTS = strmiids uuid ole32`: links DirectShow/interface GUID libs and COM runtime.
  - `SOURCES = graph.c navigator.c`: two test entry points in this module.
- **Dependencies**: Build-time dependency on Wine test infrastructure plus COM/DirectShow-related import libs.
- **Integration role**: Acts as the test harness manifest so `graph` and `navigator` tests run under Wine’s test system.
- **Risks**
  - Missing/incorrect `IMPORTS` can cause link failures or unresolved COM/GUID symbols.
  - Source list drift (new tests not listed) silently excludes coverage.
- **Study notes**: Use this file first to identify test scope and required runtime libraries before reading individual tests.

### `sources/gaming/wine/dlls/qdvd/tests/graph.c`
- **Purpose**: Verifies COM behavior of `CLSID_DvdGraphBuilder` (`IDvdGraphBuilder`) with emphasis on interface exposure and aggregation semantics.
- **Important symbols**
  - `create_graph_builder()`: creates in-proc COM object and asserts `S_OK`.
  - `check_interface_()`: reusable `QueryInterface` expectation helper.
  - `test_interfaces()`: asserts supported vs unsupported interfaces (`IDvdGraphBuilder`, `IUnknown` supported; `IBaseFilter` not).
  - Aggregation test fixtures: `test_iid`, `outer_ref`, `outer_QueryInterface/AddRef/Release`, `test_outer`.
  - `test_aggregation()`: validates inner/outer `IUnknown` identity routing and refcount isolation.
  - `START_TEST(graph)`: COM init/uninit (`COINIT_MULTITHREADED`) and test invocation.
- **Dependencies**
  - Headers: `dshow.h`, `wine/strmbase.h`, `wine/test.h`.
  - APIs: `CoCreateInstance`, `IUnknown_*`, `Interlocked*`, GUID comparison helpers.
- **Integration role**: Guards Wine qdvd graph builder COM contract against regressions, especially non-delegating vs delegating `IUnknown` behavior under aggregation.
- **Risks**
  - Uses sentinel pointer `0xdeadbeef`; safe in test logic but tightly coupled to expected mock behavior.
  - Assumes deterministic COM class registration/availability in test environment.
  - Aggregation assertions are subtle; false positives possible if helper logic is misunderstood.
- **Study notes**
  - Focus on the two-object view in aggregation: `unk` from `IID_IUnknown` vs interface pointer from `IID_IDvdGraphBuilder`.
  - Key behavior under test: `QI` on inner `IUnknown` should not expose outer-only custom IID (`test_iid`), while interface pointer should delegate to outer.

### `sources/gaming/wine/dlls/qdvd/tests/navigator.c`
- **Purpose**: Tests COM/interface contract of `CLSID_DVDNavigator` as an `IBaseFilter`, including expected DVD control/info interfaces and aggregation behavior.
- **Important symbols**
  - `create_navigator()`: creates navigator filter via `IID_IBaseFilter`.
  - `check_interface_()` helper reused as in `graph.c`.
  - `test_interfaces()`: broad interface matrix with `todo_wine` markers for known incomplete Wine behavior (`IDvdControl`, `IDvdInfo`, `ISpecifyPropertyPages`).
  - Aggregation fixtures mirror `graph.c` (`test_outer`, `outer_ref`, `test_iid`).
  - `test_aggregation()`: same identity/delegation/refcount checks for navigator class.
  - `START_TEST(navigator)`: COM lifecycle and test execution.
- **Dependencies**
  - Same core includes and COM APIs as `graph.c`.
  - Additional interface IDs from DirectShow/DVD API set (`IDvdControl2`, `IDvdInfo2`, etc.).
- **Integration role**: Provides compatibility checks for navigator filter COM surface and tracks parity gaps via `todo_wine`.
- **Risks**
  - `todo_wine` expectations can mask regressions/improvements if not periodically revalidated.
  - Interface matrix may diverge from native behavior over time if upstream API expectations change.
  - Aggregation tests share assumptions with `graph.c`; common blind spots could propagate.
- **Study notes**
  - Read supported/unsupported interface lists as a contract snapshot for current Wine behavior.
  - `todo_wine` lines are actionable backlog indicators for qdvd feature completeness.

