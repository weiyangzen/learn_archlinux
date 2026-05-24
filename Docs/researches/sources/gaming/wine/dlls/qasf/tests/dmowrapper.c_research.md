# Research: sources/gaming/wine/dlls/qasf/tests/dmowrapper.c

Source group: `group-019342-3a82ad025eb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/qasf/tests/Makefile.in`

- **Purpose**: Defines the Wine test DLL build for `qasf` tests.
- **Important config/symbols**:
  - `TESTDLL = qasf.dll`
  - `IMPORTS = strmbase dmoguids strmiids uuid msdmo ole32`
  - `SOURCES = asfreader.c dmowrapper.c resource.rc`
- **Dependencies**: Pulls DirectShow/DMO-related import libs and common COM/UUID libs used by both test sources.
- **Integration role**: Build entrypoint that binds ASF reader and DMO wrapper tests plus media resource embedding into one test module.
- **Risks**: Missing import entries or source list drift will cause link/runtime failures in COM-heavy tests.
- **Study notes**: Start here to confirm what test code is actually compiled and which helper libs are expected.

## FILE: `sources/gaming/wine/dlls/qasf/tests/asfreader.c`

- **Purpose**: Unit/integration tests for `CLSID_WMAsfReader` behavior in Wine (interfaces, aggregation, file loading, pin/media type exposure, state/seeking, threading).
- **Important symbols/configuration**:
  - `create_asf_reader()`, `load_resource()`, `check_interface()`, `check_pin()`.
  - Test blocks: `test_interfaces`, `test_aggregation`, `test_filesourcefilter`, `test_filter_state`, `test_seeking`, `test_threading`.
  - Custom test sink/filter built with `wine/strmbase.h` (`strmbase_sink`, `strmbase_filter`) and custom `IMemInputPin` vtbl to capture receive thread behavior.
  - Uses embedded `test.wmv` fixture via `resource.rc`.
- **Dependencies**:
  - DirectShow COM interfaces (`IBaseFilter`, `IPin`, `IFileSourceFilter`, `IFilterGraph`/`2`, `IMediaSeeking`).
  - WM SDK GUIDs/interfaces (`wmsdk.h`, `wmcodecdsp.h`).
  - Wine test framework (`ok`, `todo_wine`, `broken`) and strmbase helpers.
- **Integration role**:
  - Validates qasf reader contract at COM boundary and graph integration boundary.
  - Encodes expected Windows/Wine deltas through `todo_wine` and legacy exceptions.
- **Risks**:
  - Heavy `todo_wine` usage means behavior is intentionally divergent; passing/failing interpretation requires context.
  - Timing/thread tests (`WaitForSingleObject(500)`) can be flaky on slow/loaded environments.
  - Static temp-path handling and fixture file lifecycle (`load_resource`/`DeleteFileW`) can interfere under parallel runs.
- **Study notes**:
  - Read `test_filesourcefilter()` first for object lifecycle and pin creation sequencing.
  - Then `test_threading()` for scheduler/worker-thread expectations (`ReceiveCanBlock` branch behavior).
  - Treat `todo_wine` blocks as roadmap for implementation gaps.

## FILE: `sources/gaming/wine/dlls/qasf/tests/dmowrapper.c`

- **Purpose**: Exhaustive tests for `CLSID_DMOWrapperFilter` behavior, using a fully mocked `IMediaObject` (test DMO) and graph-level source/sink scaffolding.
- **Important symbols/configuration**:
  - Mock DMO core: `testdmo`, `dmo_vtbl`, counters (`got_*`), mutable controls (`testmode`, `process_output_hr`, `sink_receive_hr`).
  - Factory/registration path: `DMORegister`, `CoRegisterClassObject`, test class factory `testdmo_cf`.
  - Wrapper construction: `create_dmo_wrapper()` + `IDMOWrapperFilter_Init(..., DMOCATEGORY_AUDIO_DECODER)`.
  - Major suites: interface/aggregation/enumerator/pin/media type tests plus deep connection, allocator, sample-processing, and streaming-event tests (`test_connect_pin` umbrella).
  - Custom `testfilter` includes wrapped `IMemAllocator` and `IMediaSample` shims to force edge-case paths.
- **Dependencies**:
  - DirectShow + DMO APIs (`dshow.h`, `dmo.h`, `dmodshow.h`) and MF error codes (`mferror.h`).
  - Wine `strmbase` infrastructure for synthetic filters/pins.
  - COM registration runtime behavior.
- **Integration role**:
  - Acts as behavioral spec for wrapper’s translation layer between DirectShow pins and DMO `ProcessInput/ProcessOutput`.
  - Validates allocator negotiation, flush/segment/EOS semantics, and error propagation under many state transitions.
- **Risks**:
  - Stateful globals (`testmode`, counters, mutable HRESULT knobs) make ordering/reset correctness critical.
  - Multithread stop/receive race tests can be non-deterministic on some runtimes.
  - Several `todo_wine` assertions mark known incompatibilities; future implementation changes can shift many expectations simultaneously.
- **Study notes**:
  - Understand the mock DMO callbacks first (`dmo_ProcessInput`, `dmo_ProcessOutput`), then follow `test_sample_processing()`.
  - `test_connect_pin()` is the central integration scenario; most other helpers feed into it.
  - Counter variables are the quickest way to trace expected call sequences.

## FILE: `sources/gaming/wine/dlls/qasf/tests/resource.rc`

- **Purpose**: Embeds `test.wmv` as an `RCDATA` resource for deterministic local test input.
- **Important symbols/configuration**:
  - `test.wmv RCDATA test.wmv`
  - Build hint comment with `ffmpeg` command that generated fixture.
  - `@makedep: test.wmv` ensures build dependency tracking.
- **Dependencies**: Windows resource compiler flow (`windef.h`) and presence of `test.wmv`.
- **Integration role**: Enables `asfreader.c` to extract fixture into temp file via `FindResource/LoadResource`.
- **Risks**: Fixture regeneration without stable encoding params can invalidate media-type/threading expectations.
- **Study notes**: Treat the ffmpeg line as provenance and reproducibility metadata.

## FILE: `sources/gaming/wine/dlls/qasf/tests/test.wmv`

- **Purpose**: Binary WMV/ASF test fixture used by ASF reader tests.
- **Important symbols/configuration**: Not source code; content is embedded and then written to temp file during tests.
- **Dependencies**: Coupled to `resource.rc` embedding and `asfreader.c` extraction/loading flow.
- **Integration role**: Provides real container/stream data needed for pin enumeration, media-type checks, seeking/state tests, and threading behavior.
- **Risks**:
  - Binary blob is opaque in review diffs; accidental corruption is hard to spot.
  - Any fixture change can cascade into many assertions (pin names/types/timing behavior).
- **Study notes**: Validate by behavior (test outcomes/media properties), not manual byte inspection.

