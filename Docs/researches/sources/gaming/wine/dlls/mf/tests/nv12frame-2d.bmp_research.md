# Research: sources/gaming/wine/dlls/mf/tests/nv12frame-2d.bmp

Source group: `group-019003-532f8e83a3a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mf/tests/i420frame.bmp`
- **Purpose:** Binary golden image fixture for Media Foundation video tests; filename indicates it represents I420-related expected frame output.
- **Important symbols/configuration:** BMP signature (`BM`) and DIB header bytes are present; payload is raw pixel data (not source code), with visible repeated banding patterns typical of deterministic test frames.
- **Dependencies:** Consumed by test helpers that compare sample buffer content against expected frame files (see `compare_i420`, `dump_i420`, and `check_mf_sample_collection_` declarations in `mf_test.h`).
- **Integration role:** Acts as canonical expected output for format-conversion / transform path verification in `dlls/mf/tests`.
- **Risks:** Binary fixtures are fragile to accidental text-mode edits, line-ending conversion, or regeneration with a different toolchain that changes pixel layout/stride.
- **Study notes:** Validate with binary-safe tooling (`file`, image metadata reader, hex diff) and cross-check where this filename is referenced in `mf.c`/`transform.c`.

### `sources/gaming/wine/dlls/mf/tests/mf_test.h`
- **Purpose:** Shared test support header for `mf.dll` tests; centralizes function pointers, fixture metadata schemas, and sample/buffer comparison APIs.
- **Important symbols/configuration:**
  - Dynamic MF entrypoints: `pMFCreateSampleCopierMFT`, `pMFGetTopoNodeCurrentType`, `pMFCreateDXGIDeviceManager`, `pMFCreateVideoSampleAllocatorEx`, `pMFCreateMediaBufferFromMediaType`.
  - Capability flag/init: `has_video_processor`, `init_functions()`.
  - Codec fixture blobs: `test_h264_sequence_header`, `test_aac_codec_data`.
  - Attribute model: `attribute_desc`, `media_type_desc`, macros `ATTR_GUID/ATTR_UINT32/ATTR_BLOB/ATTR_RATIO/ATTR_UINT64`.
  - Comparison pipeline: `compare_*` callbacks (NV12/I420/RGB/PCM), `dump_*`, `buffer_desc`, `sample_desc`, `check_mf_sample_collection_`.
- **Dependencies:** Windows/MF headers (`windef.h`, `winbase.h`, `mfapi.h`, `mfidl.h`, `mftransform.h`) and COM types (`IMFAttributes`, `IMFMediaType`, `IMFCollection`, etc.).
- **Integration role:** Defines the contract all MF tests use for declarative expected media types/samples and reusable format-specific verification.
- **Risks:** Struct/macro misuse can produce false positives/negatives; `todo_*` flags can mask regressions if left stale.
- **Study notes:** Read this first before `mf.c`/`transform.c`; it explains how fixture files map to assertions.

### `sources/gaming/wine/dlls/mf/tests/mp3decdata.bin`
- **Purpose:** Binary expected output fixture for MP3 decode tests (likely PCM sample reference).
- **Important symbols/configuration:** Data pattern looks like little-endian 16-bit sample stream segments (small signed amplitudes, then larger sections), consistent with audio compare fixtures.
- **Dependencies:** Audio comparison path via `compare_pcm16` and sample-collection checks declared in `mf_test.h`.
- **Integration role:** Golden decode target used to verify decoder transform output stability.
- **Risks:** Decoder implementation changes (rounding, channel layout, sample count, priming) can cause byte-level drift even when perceptually correct.
- **Study notes:** Confirm exact framing (sample rate/channels/expected length) from the calling test in `mf.c`.

### `sources/gaming/wine/dlls/mf/tests/mp3encdata.bin`
- **Purpose:** Binary expected MP3 encoder output fixture.
- **Important symbols/configuration:** Contains MP3-encoded payload characteristics and visible encoder metadata string (`LAME3.100`), suggesting deterministic reference encoding output.
- **Dependencies:** Encoder tests that compare produced compressed frames/bitstream against fixture bytes.
- **Integration role:** Regression guard for MP3 MFT encode behavior, including containerless bitstream bytes and metadata side effects.
- **Risks:** Encoders can vary with library version/options (bit reservoir decisions, headers, ancillary data), making strict byte matching brittle.
- **Study notes:** Check whether tests require exact byte identity or tolerate bounded diff; if exact, fixture regeneration must pin encoder version/settings.

### `sources/gaming/wine/dlls/mf/tests/nv12frame-2d.bmp`
- **Purpose:** Golden image fixture for NV12 2D-surface-related test paths (name indicates 2D buffer scenario).
- **Important symbols/configuration:** BMP binary fixture with deterministic color-bar-like regions, intended for pixel-exact comparisons after NV12 handling.
- **Dependencies:** NV12-specific compare/dump callbacks and sample collection checks (`compare_nv12`, `dump_nv12`, `check_mf_sample_collection_`).
- **Integration role:** Validates correctness of NV12 processing when using 2D buffer semantics (stride/orientation/layout-sensitive paths).
- **Risks:** 2D buffer pitch/alignment/origin differences can cause widespread mismatches; fixture corruption is hard to detect without binary validation.
- **Study notes:** Compare alongside related fixtures (`nv12frame.bmp`, `nv12frame-flip-2d.bmp`, `nv12frame-extra-width-2d.bmp`) to understand what variation each test isolates.

