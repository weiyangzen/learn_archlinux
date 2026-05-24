# Research: sources/gaming/wine/dlls/mfreadwrite/tests/resource.rc

Source group: `group-019022-417d621203f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/mfreadwrite/tests/Makefile.in`
- **Purpose**: Build definition for Wine’s `mfreadwrite` test DLL.
- **Important symbols/configuration**:
  - `TESTDLL = mfreadwrite.dll`
  - `IMPORTS = ole32 user32 d3d11 d3d9 dxva2 mfplat mf mfreadwrite mfuuid propsys`
  - `SOURCES = mfplat.c resource.rc`
- **Dependencies**: Pulls COM, Media Foundation, and D3D9/D3D11 stacks into the test binary.
- **Integration role**: Connects core test logic (`mfplat.c`) with embedded media fixtures (`resource.rc`).
- **Risks**: Broad import surface means runtime behavior depends on multimedia/GPU backend availability.
- **Study notes**: This file confirms tests are integration-heavy (MF + graphics interop), not pure unit tests.

---

### FILE: `sources/gaming/wine/dlls/mfreadwrite/tests/mfplat.c`
- **Purpose**: End-to-end behavioral test suite for Wine’s `mfreadwrite` implementation, especially `IMFSourceReader`, transform chains, and `IMFSinkWriter`.
- **Important symbols/configuration**:
  - Test helpers: `check_interface`, `check_service_interface`, `check_attributes_`, `init_attributes_`, `create_sample`.
  - Custom media source stack:
    - `struct test_media_stream` + `IMFMediaStreamVtbl`
    - `struct test_source` + `IMFMediaSourceVtbl`
    - `create_test_source()`, `create_test_stream()`
  - Dynamic API probing:
    - `pMFCreateMFByteStreamOnStream`
    - `pMFCreateDXGIDeviceManager`
  - Custom decoder MFT mock:
    - `struct test_decoder` + full `IMFTransformVtbl`
    - local registration via `MFTRegisterLocal()` and `test_mft_factory`
  - Global behavior toggles:
    - `fail_request_sample`
    - `test_decoder_d3d_aware`, `test_decoder_d3d11_aware`, `test_decoder_allocate_samples`
- **Dependencies**:
  - Media Foundation APIs (`mfapi`, `mfidl`, `mfreadwrite`, `propvarutil`)
  - COM and Win32 resource/file APIs
  - D3D9 + DXVA2 and D3D11 + DXGI manager paths
  - Wine test framework (`ok`, `todo_wine`, `broken`, `win_skip`)
- **Integration role**:
  - Validates reader creation from byte stream and custom media source.
  - Validates stream selection, media type negotiation, read/drain/flush semantics, async mode argument rules.
  - Validates transform exposure via `GetServiceForStream` and `IMFSourceReaderEx_GetTransformForStream`.
  - Validates sink writer creation, stream/input setup, writing samples, finalize behavior.
  - Validates D3D manager propagation into decoders and buffer interface/service expectations.
- **Risks**:
  - High platform variance is explicitly encoded (`broken(...)`, Win7 skips, `todo_wine`), so expectations are OS/backend sensitive.
  - Requires optional components (e.g., decoder backend such as GStreamer in Wine environments) or tests skip.
  - GPU/device availability affects D3D9/D3D11 paths and media-type acceptance.
  - Several `todo_wine` expectations indicate known Wine/Windows deltas that can flip as implementation evolves.
- **Study notes**:
  - Read in layers: helpers → fake source/stream → reader tests → transform tests → D3D interop → sink writer tests.
  - The fake source emits deterministic samples (timestamp/duration behavior) to test scheduler/selection logic.
  - Transform tests are the core conformance harness for topology and format-conversion behavior, including stream-change signaling (`MF_E_TRANSFORM_STREAM_CHANGE`).

---

### FILE: `sources/gaming/wine/dlls/mfreadwrite/tests/resource.rc`
- **Purpose**: Embeds media fixtures as `RCDATA` resources into the test binary.
- **Important symbols/configuration**:
  - `test.wav RCDATA test.wav`
  - `test.mp4 RCDATA test.mp4`
  - `@makedep` comments ensure build-time dependency tracking.
  - Comments document exact ffmpeg commands used to generate fixtures.
- **Dependencies**: Windows resource compiler + local fixture files.
- **Integration role**: `mfplat.c` loads these via `FindResourceA`/`LoadResource` and wraps them into `IMFByteStream` for source-reader tests.
- **Risks**: Fixture regeneration with different encoder/library versions can subtly change demux/decoder behavior.
- **Study notes**: The generation comments are authoritative provenance for fixture intent and parameters.

---

### FILE: `sources/gaming/wine/dlls/mfreadwrite/tests/test.mp4`
- **Purpose**: Binary MP4 fixture for audio+video source-reader and transform tests.
- **Important symbols/configuration (from embedded metadata + RC comments)**:
  - Container: MP4 (`isom/mp41`).
  - Video: H.264/AVC (`avc1`), scaled to `160x120`, 25 fps.
  - Audio: AAC (`mp4a`).
  - Duration target: ~1.0s.
  - Encoder strings indicate x264/Lavf generation.
- **Dependencies**: Decoding path availability in MF/Wine backend.
- **Integration role**: Exercises mixed-stream handling, video stream selection, media type conversion (e.g., RGB/NV12/YUY2), and transform exposure.
- **Risks**:
  - Codec/backend differences can affect media-type details and transform chain composition.
  - Fixture contains both streams, so stream-index assumptions are sensitive and heavily asserted in tests.
- **Study notes**: This is the “video-capable” fixture counterpart to `test.wav`; many `video=true` branches in `test_source_reader()` depend on it.

---

### FILE: `sources/gaming/wine/dlls/mfreadwrite/tests/test.wav`
- **Purpose**: Minimal WAV fixture for audio-only source-reader paths.
- **Important symbols/configuration (from header + RC comments)**:
  - RIFF/WAVE PCM, mono, 8-bit, `44100 Hz`.
  - Generated as a short (~0.1s) sine tone.
  - Contains simple `LIST/INFO` metadata.
- **Dependencies**: Basic PCM demux/reader support.
- **Integration role**: Baseline audio stream tests (selection, read/drain/flush, refcount/release behavior) without video complexity.
- **Risks**: Low-risk fixture; mainly susceptible to accidental regeneration changing duration or format fields.
- **Study notes**: Serves as deterministic “known simple input” for control-path validation before video/transform-heavy scenarios.

