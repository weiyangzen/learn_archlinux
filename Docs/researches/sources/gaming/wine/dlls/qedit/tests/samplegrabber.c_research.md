# Research: sources/gaming/wine/dlls/qedit/tests/samplegrabber.c

Source group: `group-019349-f90b5f86d518`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/qedit/tests/Makefile.in`
- **Purpose**: Defines the Wine test module for `qedit.dll` and lists compiled test sources.
- **Important symbols/config**: `TESTDLL = qedit.dll`; `IMPORTS = strmbase strmiids uuid oleaut32 ole32`; `SOURCES` includes `mediadet.c`, `nullrenderer.c`, `qedit.rc`, `samplegrabber.c`, `timeline.c`.
- **Dependencies**: DirectShow base classes/utilities (`strmbase`), COM/media GUID libraries (`strmiids`, `uuid`), OLE automation/COM runtime.
- **Integration role**: Build-system entry point wiring all qedit test cases and resource embedding into one test binary.
- **Risks**: Import drift if qedit implementation starts using APIs not covered here; resource source omission would silently reduce media test coverage.
- **Study notes**: Good index for test surface; use it first to map which COM classes/interfaces are actively validated.

## `sources/gaming/wine/dlls/qedit/tests/mediadet.c`
- **Purpose**: End-to-end and behavioral tests for `CLSID_MediaDet` plus some `CLSID_SampleGrabber` behavior colocated here.
- **Important symbols/config**:
  - Aggregation harness: `test_outer`, `outer_QueryInterface()`, `test_aggregation()`.
  - Custom fake source filter: `struct testfilter` with `strmbase_filter/source` and `IMediaSeeking`.
  - Resource/file setup: `unpack_avi_file()`, `init_tests()`, temporary `test_avi_filename` and `test_sound_avi_filename`.
  - Core suites: `test_mediadet()`, `test_put_filter()`, `test_samplegrabber()`, `test_COM_sg_enumpins()`.
- **Dependencies**: COM (`CoCreateInstance`, `IUnknown`), DirectShow (`IMediaDet`, `IBaseFilter`, `IPin`, `IEnumPins`, `IMemInputPin`), Wine strmbase helpers, embedded AVI resources from `qedit.rc`.
- **Integration role**: Validates MediaDet contract details (return codes, stream selection, media type reporting, frame rate, filter exposure), and ensures behavior remains compatible with Windows quirks.
- **Risks**:
  - Heavy reliance on exact HRESULT/refcount semantics; small implementation differences can break tests.
  - Uses temporary files extracted from resources; filesystem/temp-path issues can cause false negatives.
  - Mixed concerns (MediaDet + SampleGrabber checks) increase maintenance coupling.
- **Study notes**: High-value for understanding expected MediaDet edge cases (e.g., pre-filename behavior, stream index defaults, `S_FALSE` vs `E_INVALIDARG`).

## `sources/gaming/wine/dlls/qedit/tests/nullrenderer.c`
- **Purpose**: Comprehensive COM/graph-state tests for `CLSID_NullRenderer`.
- **Important symbols/config**:
  - Factory helpers: `create_null_renderer()`, `create_graph()`.
  - Interface and pin contract checks: `test_interfaces()`, `test_enum_pins()`, `test_find_pin()`, `test_pin_info()`, `test_media_types()`, `test_enum_media_types()`.
  - Aggregation check: `test_aggregation()`.
  - Streaming/state logic: `test_connect_pin()`, `test_filter_state()`, `test_flushing()`, `test_unconnected_eos()`.
  - Threaded frame injection: `send_frame_time()`, `frame_thread()`, `join_thread()`.
- **Dependencies**: DirectShow graph/control/event APIs, memory allocator APIs, Wine `strmbase` for fake source filter, Win32 threading primitives.
- **Integration role**: Ensures null renderer behaves correctly in graph lifecycle transitions (pause/run/stop), flushing, allocator handling, and event emission (`EC_COMPLETE`).
- **Risks**:
  - Timing/thread assumptions (`WaitForSingleObject` timeouts) can be flaky under load.
  - Several `todo_wine` expectations indicate known divergence and evolving compatibility targets.
- **Study notes**: Strong reference for expected receive-blocking behavior during paused/intermediate state and for flush semantics.

## `sources/gaming/wine/dlls/qedit/tests/qedit.rc`
- **Purpose**: Embeds media fixtures as test resources.
- **Important symbols/config**: `TEST_AVI_RES AVI_RES_TYPE test.avi`; `TEST_SOUND_AVI_RES AVI_RES_TYPE test_sound.avi`; `@makedep` comments enforce build dependency tracking.
- **Dependencies**: `rc.h` for IDs/type constants; resource compiler pipeline.
- **Integration role**: Supplies deterministic in-binary media inputs used by `mediadet.c` runtime extraction.
- **Risks**: If resource IDs/types drift from `rc.h`, tests will fail at runtime resource lookup.
- **Study notes**: Key to reproducibility; avoids external fixture path dependencies.

## `sources/gaming/wine/dlls/qedit/tests/rc.h`
- **Purpose**: Shared resource ID/type definitions for qedit tests.
- **Important symbols/config**: `TEST_AVI_RES=1`, `TEST_SOUND_AVI_RES=2`, `AVI_RES_TYPE=256`, include guard.
- **Dependencies**: Consumed by `qedit.rc` and C tests (`mediadet.c` includes `rc.h`).
- **Integration role**: Keeps resource lookup constants centralized across compile/runtime boundaries.
- **Risks**: Numeric collisions are low risk here but would be hard to diagnose if changed without synchronized updates.
- **Study notes**: Small but critical glue between resource script and test logic.

## `sources/gaming/wine/dlls/qedit/tests/samplegrabber.c`
- **Purpose**: Dedicated behavioral tests for `CLSID_SampleGrabber` as a transform filter (input/output pins, type negotiation, streaming event forwarding).
- **Important symbols/config**:
  - Interface/refcount probes: `check_interface_()`, `test_interfaces()`.
  - Pin enumeration/find/info tests: `test_enum_pins()`, `test_find_pin()`, `test_pin_info()`.
  - Aggregation check: `test_aggregation()`.
  - Media matching logic: `test_media_types()`, `ISampleGrabber_SetMediaType()` + `IPin_QueryAccept()`.
  - Full graph/connect tests: `test_connect_pin()` with custom `strmbase` source/sink filter.
  - Data-path verification: `test_sample_processing()` validates payload, timestamps, flags.
  - Event propagation checks: `test_streaming_events()` for `NewSegment`, `EndOfStream`, flush.
- **Dependencies**: `dshow.h`, `qedit.h`, Wine `strmbase`, COM filter graph APIs, allocator/sample APIs.
- **Integration role**: Defines expected interop behavior for sample grabber in realistic graph topology and wildcard media-type negotiation.
- **Risks**:
  - Complex wildcard matching cases (`GUID_NULL`/`FORMAT_None`) are easy to regress.
  - `todo_wine` markers indicate known mismatch areas, especially allocator and EOS/flush edge behavior.
- **Study notes**: Best source for understanding how Wine expects SampleGrabber to preserve/forward sample metadata and stream-control signals.

## `sources/gaming/wine/dlls/qedit/tests/test.avi`
- **Purpose**: Binary fixture representing a simple AVI used by MediaDet tests.
- **Important symbols/config (observable from blob text)**: RIFF/AVI container; one `vids` stream appears present; metadata hints at small frame size and fixed sample.
- **Dependencies**: Embedded via `qedit.rc`, extracted by `mediadet.c`.
- **Integration role**: Baseline single-stream video input for checks like stream count/type/frame rate.
- **Risks**: Binary corruption or unintended re-encoding would invalidate many expected constants (stream count, frame rate, type GUID checks).
- **Study notes**: Treat as golden test vector; do not “clean up” binary content.

## `sources/gaming/wine/dlls/qedit/tests/test_sound.avi`
- **Purpose**: Binary fixture with both video and audio streams for multi-stream MediaDet coverage.
- **Important symbols/config (observable from blob text)**: RIFF/AVI with `vids` and `auds` chunks visible in textual dump.
- **Dependencies**: Embedded through `qedit.rc`, consumed by `mediadet.c`.
- **Integration role**: Enables assertions around stream enumeration, mixed media types, and audio-specific behavior (e.g., frame-rate invalid media type path).
- **Risks**: Any fixture drift can break deterministic assumptions about having exactly two streams and one audio track.
- **Study notes**: Companion fixture to `test.avi`; together they cover single-stream and mixed-stream paths.

## `sources/gaming/wine/dlls/qedit/tests/timeline.c`
- **Purpose**: COM conformance tests for `CLSID_AMTimeline` and timeline node interfaces.
- **Important symbols/config**:
  - Aggregation harness: `test_outer`, `test_aggregation()`.
  - Core API checks: `test_timeline()` covering `CreateEmptyNode`, `Get/SetTimelineType`, `GetTimelineNoRef`, QI behaviors and error codes.
  - Interface relationship test: `test_timelineobj_interfaces()` validates `IAMTimelineObj` <-> `IAMTimelineGroup` identity.
- **Dependencies**: `qedit.h` timeline interfaces (`IAMTimeline`, `IAMTimelineObj`, `IAMTimelineGroup`), COM object activation.
- **Integration role**: Guards expected object model/typing rules for timeline editing subsystem and catches class-registration gaps (`REGDB_E_CLASSNOTREG` tolerated as broken case).
- **Risks**:
  - Tests iterate `type` values `0..255`; assumes enum bounds-compatible behavior and may expose undefined implementation branches.
  - Some checks depend on Windows quirks around unsupported QI paths returning `E_NOINTERFACE`.
- **Study notes**: Useful for quickly extracting accepted timeline major node types and expected invalid-argument behavior for all others.

