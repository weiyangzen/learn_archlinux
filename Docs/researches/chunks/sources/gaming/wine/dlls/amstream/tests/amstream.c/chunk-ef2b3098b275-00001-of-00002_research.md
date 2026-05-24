## CHUNK Notes: `sources/gaming/wine/dlls/amstream/tests/amstream.c` (bytes 0-262144)

### Purpose
This chunk is a large Wine conformance test suite for `amstream`/DirectShow multimedia streaming COM components.  
It validates behavior parity with native Windows across object model, graph integration, pin/media negotiation, stream state transitions, and audio/video sample handling.

### Important Symbols and Configuration
- Static media fixtures:
  - `audio_format`, `audio_mt` for PCM audio.
  - Multiple `VIDEOINFO` + `AM_MEDIA_TYPE` variants: `rgb8_mt`, `rgb555_mt`, `rgb565_mt`, `rgb24_mt`, `rgb32_mt`.
  - `DDSURFACEDESC` format fixtures: RGB/ARGB/YUY2/YV12.
- Pin IDs:
  - `primary_video_sink_id`, `primary_audio_sink_id`.
- Core helpers:
  - `create_ammultimediastream()`, `check_interface()`, `EXPECT_REF()`, `check_enum_stream()`, `check_get_stream()`.
  - `load_resource()/unload_resource()` for test assets from resources.
- Mock/test doubles:
  - `struct teststream` implements `IAMMediaStream` + `IPin`.
  - `struct testfilter` built on `wine/strmbase` with controllable behavior (`init_stream_hr`, `query_accept_hr`, seeking/qc hooks, allocator strategy).
  - `struct graph` wrapper around real `CLSID_FilterGraph` to intercept `AddFilter` and `IMediaEventSink::Notify`.
  - `struct testclock` mock `IReferenceClock`.
- Behavioral knobs:
  - Extensive use of HRESULT injection and flags (`AMMSF_*`, `SSUPDATE_ASYNC`, `STREAMSTATE_*`) to force edge paths.

### Dependencies
- COM/DirectShow stack: `dshow.h`, `amstream.h`, `IBaseFilter`, `IMediaStreamFilter`, `IMediaControl`, `IMediaSeeking`, `IQualityControl`.
- DirectDraw: `IDirectDraw*`, `IDirectDrawMediaStream`, `DDSURFACEDESC`.
- Audio format stack: `mmreg.h`, `ks.h`, `ksmedia.h`, `WAVEFORMATEX/WAVEFORMATEXTENSIBLE`.
- Wine internals/testing:
  - `wine/test.h` assertion framework.
  - `wine/strmbase.h` for in-proc fake filter/source pins.

### Integration Role
This file is a contract test bed for Wine’s `amstream` implementation:
- Verifies API/ABI and COM identity/refcount semantics.
- Exercises filter graph lifecycle and cross-interface consistency (`IAMMultiMediaStream` vs `IMediaStreamFilter` views).
- Validates pin enumeration, find/query info, media type acceptance/rejection, and reconnection behavior.
- Covers real-time stream operations: receive, EOS, flush, new segment, sample update/completion timing.
- Confirms `AMAudioData`, `IAudioMediaStream`, and `IDirectDrawMediaStream` behavior under both normal and adversarial inputs.

### Risks and Fragility
- Timing/thread sensitivity:
  - Many tests rely on `Sleep`, `CreateThread`, waits, and async updates; prone to intermittent failures.
- Platform/environment variance:
  - Audio hardware-dependent branches (`VFW_E_NO_AUDIO_HARDWARE`).
- Strict refcount and HRESULT expectations:
  - Small implementation differences can fail tests.
- Known native instability:
  - Several checks guarded by `if (0)` (“crashes on native”), indicating undefined/unsafe edge behavior.
- Partial TODO tolerance:
  - `todo_wine_if(...)` marks known divergence (e.g., RGB8 palette format block comparisons).

### Study Notes
- Best read by subsystem:
  1. Object model/interface/refcount tests.
  2. Graph init/open/state tests.
  3. Pin and media-type negotiation matrix.
  4. Audio sample lifecycle (`IAudioStreamSample`, `IAudioData`).
  5. DirectDraw stream format/reconnect/sample behavior.
- `testfilter` and `graph` are key harness abstractions; understanding them explains most advanced test paths.
- This is chunk `1/2`; the file ends mid-function (`check_ammediastream_end_of_stream`), so remaining tests and likely `START_TEST` dispatcher are not visible here.
