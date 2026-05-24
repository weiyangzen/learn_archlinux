# Research: sources/gaming/wine/dlls/quartz/tests/filesource.c

Source group: `group-019358-b2bf30d37a34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/quartz/tests/filesource.c`

**Purpose**
- Comprehensive Wine unit test suite for DirectShow Quartz `CLSID_AsyncReader` (file source filter).
- Verifies COM behavior, pin/media-type negotiation, async read semantics, filter state transitions, and graph connection behavior against expected Windows contracts.

**Important symbols and configuration**
- `create_file_source()` creates `IBaseFilter` via `CoCreateInstance(CLSID_AsyncReader)`.
- `load_resource()` writes embedded RCDATA (e.g. `test.avi`) to temp path for file-based tests.
- `load_file()` drives `IFileSourceFilter_Load()`.
- `check_interface()` helper validates supported/unsupported `QueryInterface()` surface.
- `test_aggregation()` checks COM aggregation rules with custom outer unknown (`test_outer`, `outer_ref`, `test_iid`).
- `test_file_source_filter()` validates subtype sniffing from byte signatures and `GetCurFile()` / `EnumMediaTypes()` / `QueryAccept()`.
- `test_async_reader()` + helpers (`test_sync_read_aligned`, `test_request`, `test_flush`) exercise `IAsyncReader` sync/async reads, allocator negotiation, EOF handling, flush semantics.
- `testsink` (`strmbase_filter` + `strmbase_sink`) is a custom sink used to probe graph connect/disconnect and wildcard/exact media type matching in `test_connect_pin()`.

**Dependencies**
- Windows/COM + DirectShow APIs: `dshow.h`, interfaces like `IBaseFilter`, `IPin`, `IAsyncReader`, `IFilterGraph2`, `IMediaControl`.
- Wine internals/testing: `wine/test.h` (`ok`, `todo_wine`, `trace`), `wine/strmbase.h` (test sink/filter scaffolding).
- Temp file + resource APIs: `GetTempPathW`, `CreateFileW`, `FindResourceW`, `LoadResource`, `DeleteFileW`.
- Threading for async timing tests: `CreateThread`, `WaitForSingleObject`.

**Integration role**
- Acts as regression/spec conformance coverage for Wine Quartz file source behavior.
- Ensures compatibility in graph-building and media negotiation paths used by downstream DirectShow components and apps.
- Explicitly records known divergence (`todo_wine`, comment about `winegstreamer` affecting format detection).

**Risks and fragile areas**
- Timing/thread tests (`WaitForNext`, flush/thread interactions) can be flaky under slow CI/scheduler variance.
- `load_resource()` uses static path buffer and simplistic path concat; not re-entrant and assumes safe filename/resource usage.
- Some checks use whole-struct `memcmp` on media types; can be brittle if padding/allocator-specific fields differ.
- Behavior may vary by backend/plugin interception (noted `winegstreamer` subtype hijack), reducing determinism.

**Study notes**
- Key behavioral contracts covered:  
  1. Interface exposure changes after load (e.g., output pin availability).  
  2. Enumerator semantics (`Next/Skip/Reset/Clone`, count and error codes).  
  3. Media type duality on source pin (detected subtype + wildcard subtype).  
  4. `IAsyncReader` EOF and flush state machine (`S_OK`, `S_FALSE`, `VFW_E_*`, `ERROR_HANDLE_EOF`).  
  5. Graph connection rules in stopped vs paused/running states (`VFW_E_NOT_STOPPED`).  
  6. File delete-sharing expectation while source is open (`test_file_share_delete`).

