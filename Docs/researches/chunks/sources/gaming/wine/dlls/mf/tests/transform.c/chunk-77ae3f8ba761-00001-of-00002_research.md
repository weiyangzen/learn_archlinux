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
