# Research: sources/gaming/wine/dlls/mf/tests/mf.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/mf/tests/mf.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/mf/tests/mf.c/chunk-07f169ab7f31-00001-of-00002_research.md` |
| 2 | 262144-457587 | `Docs/researches/chunks/sources/gaming/wine/dlls/mf/tests/mf.c/chunk-07f169ab7f31-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-07f169ab7f31-00001-of-00002`

## `sources/gaming/wine/dlls/mf/tests/mf.c` (chunk 1/2)

### Purpose
This chunk is the core test harness for Wine’s `mf.dll` behavior, especially Media Foundation session/clock/sink/source interactions. It builds many mock COM objects to validate sequencing, eventing, rate control, topology setup, shutdown semantics, and sample-grabber/audio-renderer behavior against Windows-compatible expectations.

### Important symbols and configuration
- Expectation framework:
  - `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED`, `CLEAR_CALLED` for call-order/assertion tracking.
- Dynamic MF entry points / feature gates:
  - `pMFCreateSampleCopierMFT`, `pMFGetTopoNodeCurrentType`, `pMFCreateDXGIDeviceManager`, etc.
  - `is_vista()` uses `pMFGetTopoNodeCurrentType` presence as version heuristic.
- State tracing:
  - `enum object_state`, `object_state_record`, `add_object_state()`, `compare_object_states*()`.
- Key test doubles:
  - `test_stub_source` (`IMFMediaSource`)
  - `test_handler` (`IMFMediaTypeHandler`)
  - `test_stream_sink` (`IMFStreamSink` + `IMFGetService`)
  - `test_media_sink` (`IMFMediaSink` + `IMFClockStateSink` + `IMFMediaSinkPreroll`)
  - `test_media_stream` (`IMFMediaStream`)
  - `test_source` (`IMFMediaSource` + `IMFGetService` + `IMFRateSupport` + `IMFRateControl`)
  - `test_callback` (`IMFAsyncCallback`)
  - sample-grabber callback and custom `presentation_clock`/`IMFTimer` mocks.
- Constants/flags used heavily:
  - `TEST_SOURCE_NUM_STREAMS`, `MAX_OBJECT_STATE`, `NUM_CHANNELS`
  - `MF_SAMPLEGRABBERSINK_IGNORE_CLOCK`, `MF_TOPONODE_CONNECT_METHOD`, `MF_TOPONODE_NOSHUTDOWN_ON_REMOVE`, rate-control services, stream-sink events.

### Dependencies
- Windows/Media Foundation COM APIs (`mfapi.h`, `mfidl.h`, `mferror.h`, `evr9.h`, audio services, clock/rate interfaces).
- Wine test framework (`wine/test.h`) and local helper layer (`mf_test.h`).
- External runtime prerequisites in tests:
  - Audio playback device availability.
  - Embedded resource media (`test.mp4` via `FindResourceW` in `create_media_source()`).

### Integration role
This file is a behavior-compatibility oracle for Wine MF components. It verifies:
- API contract details (`MFGetService`, shutdown paths, interface exposure).
- Media session topology resolution and event ordering under varied source/sink/mft setups.
- Presentation clock state transitions and timer semantics.
- Sample grabber sink behavior for clocked vs rateless (`IGNORE_CLOCK`) modes.
- SAR (audio renderer) media type constraints, rate support, and service interfaces.

### Risks and fragility points
- Async/timing sensitivity: many `WaitForSingleObject(..., 1000/4000)` checks can be flaky on slow CI.
- Platform divergence explicitly acknowledged (`todo_wine`, `broken(...)`, Win7/Win8+/Win10 comments).
- Resource lifecycle complexity: many manual COM refs/events/critical sections; leak-prone paths are noted in comments (“sometimes briefly leaking”).
- Environment coupling: some tests skip/fail when no audio device or missing codec/source support.
- This chunk ends mid-function (`test_sar_time_source`), so behavior coverage is partial by definition.

### Study notes
- Start by understanding helper patterns (`EXPECT_*`, `wait_media_event*`, topology builders), then read scenario tests (`test_media_session_events`, `test_presentation_clock`, `test_sample_grabber*`, `test_sar*`).
- The mocks encode expected MF object choreography; they are as important as the assertions.
- Treat `todo_wine` blocks as known compatibility gaps and roadmap hints.

### Chunk 2: `chunk-07f169ab7f31-00002-of-00002`

## `sources/gaming/wine/dlls/mf/tests/mf.c` (chunk `07f169ab7f31-00002-of-00002`)

### Purpose
This chunk is the second half of Wine’s Media Foundation test suite, focused on behavior-level compatibility with native Windows across sinks, topology/type handling, media session lifecycle, rate/scrubbing, device enumeration, and async transform semantics.

### Important symbols and configuration
- `test_evr()`: validates EVR activation, interfaces/services (`MR_VIDEO_*`, `MF_RATE_CONTROL_SERVICE`), stream/media type handler behavior, allocator behavior, clock/rate support, and shutdown semantics.
- `test_MFCreateSimpleTypeHandler()`: defines expected state machine and error codes for `IMFMediaTypeHandler`.
- `test_scheme_resolvers()`: verifies URL scheme resolution (`http/https/httpd/httpsd/mms`), byte-stream attributes/capabilities, and failure codes.
- `test_MFGetTopoNodeCurrentType()`: checks type resolution rules for topology node kinds (tee/source/output/transform) via `pMFGetTopoNodeCurrentType`.
- `init_functions()`: dynamic loads optional MF exports (`MFGetTopoNodeCurrentType`, DXGI/video allocator helpers), sets `has_video_processor`.
- `test_mpeg4_media_sink()`: validates `MFCreateMPEG4MediaSink` creation paths, stream topology, type handling, clock wiring, and shutdown behavior.
- `test_media_session_*()` family: extensive session behavior coverage for start/seek/close/shutdown/sink-shutdown/sample request/scrubbing/thinning.
- `struct test_transform` + COM vtables: in-test mock MFT supporting sync/async modes, event queue (`METransformNeedInput`, `METransformHaveOutput`, drain/flush), shutdown interface.
- `START_TEST(mf)`: integrates all tests into one execution entrypoint.

### Dependencies
- Heavy use of Windows Media Foundation COM APIs (`IMFMediaSession`, `IMFMediaSink`, `IMFTransform`, `IMFRateControl`, etc.).
- Uses Wine test framework macros (`ok`, `todo_wine`, `broken`, `win_skip`, `SET_EXPECT`, `CHECK_CALLED`).
- External/system dependencies: network connectivity (`INetworkListManager`), audio device stack (`MMDevice`), window creation, codecs/transforms (`CColorConvertDMO`, optional `VideoProcessorMFT`), test media files (`test.mp4`, `test-unaligned.mp4`).

### Integration role
- Acts as regression and parity contract for Wine MF implementation.
- Encodes expected HRESULTs, event order, clock/rate behavior, and shutdown lifetime contracts that MF components in Wine must satisfy.
- The custom test MFT is a harness component used to drive deterministic session/transform orchestration tests.

### Risks and fragility
- Asynchronous timing sensitivity (`Sleep`, `WaitForSingleObject`, event waits) can produce flaky outcomes.
- Environment-dependent behavior (network, codec availability, CI platform differences) causes frequent skips and conditional expectations.
- Many `todo_wine` markers indicate known divergence from native behavior; these are active compatibility gaps.
- Some tests rely on precise ordering and pointer identity, making implementation changes likely to regress subtle contracts.

### Study notes
- Key semantic contracts covered here:
  - Session seek/start behavior with valid, invalid, negative, and unseekable positions.
  - Sink shutdown policy: generally deferred to session shutdown rather than topology removal/close.
  - Scrubbing model: rate `0.0` changes preroll and start behavior.
  - Type resolution differs by topology node type and initialization state.
  - Async MFTs must expose proper event-driven pull model and shutdown semantics.
- For future implementation work, prioritize areas with dense `todo_wine` in `test_evr`, scheme resolver error mapping, MPEG4 sink shutdown/state, and media-session scrubbing/seek event ordering.
