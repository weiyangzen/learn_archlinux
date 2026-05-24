# Research: sources/gaming/wine/dlls/quartz/tests/filtermapper.c

Source group: `group-019359-8c3a4b866d49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/quartz/tests/filtergraph.c`

**Purpose**
- Large end-to-end/unit test suite for Quartz `FilterGraph` behavior in Wine’s DirectShow implementation.
- Verifies COM interface exposure, graph build/connect/render logic, state transitions, seeking/time formats, event delivery, sync clock selection, window-thread behavior, source filter resolution, and cleanup/refcount correctness.

**Important symbols / configuration**
- Helpers: `create_graph()`, `load_resource()`, `create_file()`, `check_interface()`, `check_filter_state()`, `check_events()`.
- Major test groups: `test_graph_builder_render()`, `test_graph_builder_connect()`, `test_filter_state()`, `test_graph_seeking()`, `test_events()`, `test_set_notify_flags()`, `test_window_threading()`, `test_add_source_filter()`.
- In-file test doubles:
  - `struct testfilter`, `struct testpin`, `struct testenumpins`, with custom COM vtables (`IBaseFilter`, `IPin`, `IMediaSeeking`, `IMediaPosition`, `IAMFilterMiscFlags`, `IReferenceClock`, `IFileSourceFilter`, `IMemInputPin`).
  - Used to force precise behaviors and HRESULT paths (`Connect_hr`, `seek_hr`, `GetState_hr`, `require_stopped_disconnect`, etc.).
- Uses `todo_wine`/`flaky_wine` markers for known Wine/native divergences.
- Entrypoint `START_TEST(filtergraph)` runs COM init (`COINIT_MULTITHREADED`) and a long sequence of scenario tests; `test_render_with_multithread()` runs with apartment-threaded init afterward.

**Dependencies**
- DirectShow/COM interfaces from `dshow.h` and Wine test infrastructure (`wine/test.h`, `wine/strmbase.h`).
- Windows APIs: threading/events/windows/registry/file I/O (`CreateThread`, `WaitForSingleObject`, `CreateWindow`, `Reg*`, `CreateFileW`, etc.).
- Embedded media resources (`test.avi`, `test.mpg`, `test.mp3`, `test.wav`) extracted to temp files.

**Integration role**
- Acts as behavioral contract for Quartz graph manager semantics and app compatibility edge-cases.
- Encodes native quirks relied on by real titles/apps (comments mention Atelier Sophie, Hyperdevotion Noire, BURIKO engine, Media Player Classic).

**Risks / fragility**
- Timing- and scheduler-sensitive assertions (`Sleep`, clock deltas, async state transitions) can be flaky.
- Environment-sensitive branches: missing codecs/audio hardware, permission-denied registry writes, renderer window availability.
- Heavy reliance on subtle native behavior (event ordering, renderer classification heuristics, seeking cache behavior); easy to regress with refactors.
- Very large monolithic test file increases maintenance cost and cognitive load.

**Study notes**
- Best reading order: helpers/types → fake object vtables → graph build/connect tests → state/seeking/event tests.
- Focus on `todo_wine` blocks: they mark intentional behavior gaps and likely future implementation targets.
- Track when tests use real filters vs. in-file fake filters; many conclusions are specifically about graph manager policy.

---

## FILE: `sources/gaming/wine/dlls/quartz/tests/filtermapper.c`

**Purpose**
- Unit tests for `FilterMapper2/3` and legacy `FilterMapper` registration/enumeration behavior in Quartz.
- Validates interface support, matching-filter enumeration rules, legacy registry path compatibility, filter-data parsing, COM aggregation, and DMO enumeration.

**Important symbols / configuration**
- Helpers: `create_mapper()`, `check_interface()`, `enum_find_filter()`, `get_refcount()`.
- Core tests:
  - `test_fm2_enummatchingfilters()`: renderer vs non-renderer matching and legacy mapper parity.
  - `test_legacy_filter_registration()`: `IFilterMapper_Register*` writes/readability across old/new enumeration APIs.
  - `test_register_filter_with_null_clsMinorType()`: robustness for null `clsMinorType`.
  - `test_parse_filter_data()`: `IAMFilterData_ParseFilterData()` handling of serialized filter blob.
  - `test_aggregation()`: inner/outer `IUnknown` semantics.
  - `test_dmo()`: DMO registration surfaced via filter mapper monikers.
- Uses dynamic CLSIDs via `CoCreateGuid` and temporary registry/class registrations.

**Dependencies**
- COM/DirectShow + DMO headers: `dshow.h`, `mediaobj.h`, `dmo.h`, plus `wine/fil_data.h`.
- Registry and moniker/property bag APIs for category/filter discovery.
- Permission-dependent registration calls (`IFilterMapper2_RegisterFilter`, `DMORegister`).

**Integration role**
- Guards Quartz filter discovery pipeline correctness (registry metadata -> mapper enumeration -> graph builder candidate selection).
- Ensures compatibility across legacy and newer mapper interfaces used by different software stacks.

**Risks / fragility**
- Requires registry/DMO write permissions; tests skip when denied.
- `test_parse_filter_data()` explicitly notes unstable pointer behavior across Windows versions.
- Global system registration side effects require careful unregister/cleanup to avoid pollution across runs.

**Study notes**
- Compare `EnumMatchingFilters` expectations between `IFilterMapper2` (monikers) and `IFilterMapper` (regfilter structs).
- Keep track of `REGFILTER2` v1 vs v2 pin descriptor paths; both are intentionally covered.
- Aggregation checks mirror patterns in `filtergraph.c`, useful for shared COM correctness reasoning.

