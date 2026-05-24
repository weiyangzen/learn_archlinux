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
