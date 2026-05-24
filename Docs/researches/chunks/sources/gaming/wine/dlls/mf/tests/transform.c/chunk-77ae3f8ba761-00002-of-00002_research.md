### `sources/gaming/wine/dlls/mf/tests/transform.c` (chunk `77ae3f8ba761-00002-of-00002`)

**Purpose**
- This chunk is the large Media Foundation/DMO conformance matrix for Wine’s `transform` tests, covering codec behavior, media-type negotiation, stream-info contracts, sample I/O semantics, timestamp behavior, stride/cropping rules, and D3D11/DXGI-backed sample paths.
- It validates parity against Windows across multiple components: audio resampler tail, WMV encoder/decoder, color converter, video processor, MP3 decoder, H.264 decoder with DXGI manager, and video processor with DXGI manager.

**Important symbols/configuration**
- Major test entrypoints in this chunk:
  - `test_wmv_encoder()`
  - `test_wmv_decoder(BOOL use_2d_buffer)`
  - `test_wmv_decoder_timestamps()`
  - `test_wmv_decoder_dmo_input_type()`
  - `test_wmv_decoder_dmo_output_type()`
  - `test_wmv_decoder_dmo_get_size_info()`
  - `test_wmv_decoder_media_object()`
  - `test_color_convert(BOOL use_2d_buffer)`
  - `test_video_processor(BOOL use_2d_buffer)`
  - `test_mp3_decoder()`
  - `test_h264_with_dxgi_manager()`
  - `test_video_processor_with_dxgi_manager()`
- Static expectation tables drive most assertions:
  - `transform_info`, `media_type_desc`, `attribute_desc`, `sample_desc`, `buffer_desc`, `MFT_*_STREAM_INFO`.
  - Extensive subtype lists (NV12/RGB variants/WMV variants/etc.) and per-test deltas for image-diff tolerance.
- Behavior toggles:
  - `use_2d_buffer` controls 1D vs 2D sample paths.
  - `has_video_processor` gates unstable/unsupported platform paths.
  - many `todo_wine`, `broken(...)`, `flaky_wine_if(...)` encode known Wine-vs-Windows divergences.
- Hardware path setup:
  - DXGI/D3D11 via `MFCreateDXGIDeviceManager`, `MFCreateVideoSampleAllocatorEx`, `MFT_MESSAGE_SET_D3D_MANAGER`.
  - Verifies output buffers are DXGI-backed (`IMFDXGIBuffer`, `IMF2DBuffer2`, texture descriptors).

**Dependencies**
- COM + MF/DMO APIs: `IMFTransform`, `IMFSample`, `IMFMediaType`, `IMediaObject`, `IMFDXGIDeviceManager`, `IMFVideoSampleAllocator`, D3D11 interfaces.
- Test harness/helpers (defined elsewhere in file/chunk 1): `check_mft_*`, `check_dmo_*`, `create_sample/_`, `check_mf_sample_collection`, `load_resource`, image/audio compare/dump helpers.
- Binary fixtures/resources: `wmvencdata.bin`, `nv12frame.bmp`, `rgb32frame*.bmp`, `mp3encdata.bin`, `h264data.bin`, etc.

**Integration role**
- `START_TEST(transform)` orchestrates full suite execution order and runs both software and hardware-backed scenarios.
- This file acts as a regression lock for Wine MF/DMO implementations and compatibility behavior expected by media-heavy applications/games.

**Risks / fragility**
- Highly platform-sensitive:
  - Different Windows versions, GPU drivers, and hardware decode availability change behavior.
- Many assertions depend on exact timestamps/sizes/flags and image-diff thresholds; small implementation changes can cause broad failures.
- Resource-coupled tests (external fixture blobs) can fail noisily if fixtures drift or decode path changes.
- Some paths intentionally accept variant outcomes (`broken`, `todo_wine`, skipped subtype checks), so signal quality depends on maintaining these annotations.

**Study notes**
- Read this as a spec-by-example for MF/DMO edge behavior (type ordering, stream-change handling, negative stride, aperture crop, output allocator semantics).
- The `transform_tests`/`video_processor_tests` tables are the core: each row is effectively a scenario contract.
- For implementation work, prioritize:
  1. Stream-info/type negotiation correctness,
  2. Timestamp propagation rules,
  3. 2D/DXGI sample semantics and stride handling,
  4. Exact status code transitions (`MF_E_*`, `DMO_E_*`).
