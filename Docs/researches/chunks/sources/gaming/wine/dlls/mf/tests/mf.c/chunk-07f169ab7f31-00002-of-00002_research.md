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
