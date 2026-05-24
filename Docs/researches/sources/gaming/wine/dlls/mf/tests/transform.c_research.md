# Research: sources/gaming/wine/dlls/mf/tests/transform.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/mf/tests/transform.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/mf/tests/transform.c/chunk-77ae3f8ba761-00001-of-00002_research.md` |
| 2 | 262144-514365 | `Docs/researches/chunks/sources/gaming/wine/dlls/mf/tests/transform.c/chunk-77ae3f8ba761-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-77ae3f8ba761-00001-of-00002`

## Chunk Research Notes: `sources/gaming/wine/dlls/mf/tests/transform.c` (bytes 0–262144)

### Purpose
This file is a large Wine conformance test suite for Media Foundation/DMO transforms.  
It verifies codec and transform behavior (type negotiation, stream info, buffer semantics, timestamps, output content, COM/interface shape) against Windows behavior, including version-specific quirks (`todo_wine`, `broken`, `flaky_wine`).

### Important symbols and configuration
- Media subtype/format helpers:
  - `is_dmo_subtype()`, `get_mf_subtype_for_am_subtype()`, `is_compressed_subtype()`
  - `subtype_to_tag()`, `subtype_to_bpp()`, `subtype_to_extra_bytes()`
- Test IMediaBuffer implementation:
  - `struct media_buffer`, `media_buffer_create()`, `IMediaBuffer` vtbl methods
- Generic MF/MFT assertion helpers:
  - `check_mft_*` family (`check_mft_optional_methods`, `check_mft_get_attributes`, `check_mft_set_*_type`, `check_mft_process_output`, stream info checks)
  - `check_attributes_()`, `debugstr_propvariant()`
- Sample/buffer verification and dump pipeline:
  - `check_mf_sample_collection_()`, `check_mf_sample_()`, `check_mf_media_buffer_()`, `check_mf_2d_buffer_()`
  - Comparators: `compare_nv12`, `compare_i420`, `compare_rgb*`, `compare_pcm16`, `compare_bytes`
  - Dump helpers: `dump_nv12`, `dump_i420`, `dump_rgb*`
- DMO-specific validation:
  - `init_dmo_media_type_video/audio()`, `check_dmo_media_type_()`, `check_dmo_get_info()`
- Key test blocks present in this chunk:
  - `test_sample_copier()`, `test_sample_copier_output_processing()`
  - AAC encoder/decoder tests (`test_aac_encoder`, `test_aac_decoder_*`)
  - WMA encoder/decoder + DMO API behavior tests
  - H264 encoder/decoder tests including:
    - stream-change handling,
    - 1D vs 2D buffers,
    - frame alignment behavior,
    - timestamp propagation scenarios,
    - concatenated-stream behavior.
- Chunk ends mid-function (`test_audio_convert`), so that test is incomplete in this view.

### Dependencies
- Heavy COM + Media Foundation headers: `mfidl.h`, `mftransform.h`, `wmcodecdsp.h`, `codecapi.h`, `icodecapi.h`, `d3d11_4.h`, DMO/KS/VFW headers.
- Wine test framework: `wine/test.h`, `mf_test.h` macros/descriptors.
- Runtime codec presence via COM CLSIDs (AAC/WMA/H264 transforms).
- Embedded test resources loaded by `FindResourceW`:
  - e.g. `audiodata.bin`, `aacencdata.bin`, `wmaencdata.bin`, `h264data.bin`, `nv12frame.bmp`, etc.

### Integration role
This is a central regression/conformance harness for Wine’s MF transform layer and its backend codecs (often ffmpeg/gstreamer-backed).  
It documents expected Windows-visible behavior and protects against behavioral drift in:
- type negotiation rules,
- stream metadata/timestamp behavior,
- output buffer sizes/flags,
- interface exposure and COM aggregation behavior.

### Risks and fragility points
- High environment sensitivity:
  - explicit Win7/Win8/Win10 differences,
  - backend-dependent decode variations (ffmpeg/gstreamer/VA-API).
- Resource-coupled golden-output checks can fail with small codec output shifts.
- Many hard-coded expected sizes/timestamps make tests brittle to implementation detail changes.
- 2D buffer path and alignment logic are easy regression points.
- Chunk is partial; full intent for `test_audio_convert` and later tests is not visible here.

### Study notes
- Read this file as two layers:
  1. reusable verification infrastructure (`check_*`, `compare_*`, `dump_*`),
  2. per-transform scenario tests.
- When extending tests, reuse `attribute_desc`, `sample_desc`, and collection helpers to keep assertions consistent.
- Pay attention to `todo_wine`/`broken` markers; they encode known compatibility gaps and version exceptions.
- For debugging failures, the dump helpers and `% diff` comparators are the key observability path.

### Chunk 2: `chunk-77ae3f8ba761-00002-of-00002`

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
