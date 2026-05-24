# Research: sources/gaming/wine/dlls/mf/tests/nv12frame-extra-width-2d.bmp

Source group: `group-019004-d5e074e231c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mf/tests/nv12frame-crop-1d.bmp`
- **Purpose**: Golden output fixture for NV12 crop conversion in the Media Foundation video processor tests, specifically the 1D-buffer expected output for test case 25.
- **Important symbols/config**:
  - Referenced by `video_processor_tests[25]` as `.output_bitmap_1d = L"nv12frame-crop-1d.bmp"` in `transform.c`.
  - Used with `nv12_crop_sample_desc` (`crop_width=82`, `crop_height=84`, buffer length `82*84*3/2`).
  - Runtime selection logic: when 2D mode is active, the 1D compare path prefers `output_bitmap_1d`.
- **Dependencies**:
  - Registered in `resource.rc` as RCDATA.
  - Loaded via `load_resource()` and checked by `check_mf_sample_collection()`.
- **Integration role**: Verifies byte-level NV12 output for cropped frame in linear buffer layout (no padded row stride in reference sample desc).
- **Risks**:
  - Binary fixture drift silently shifts test behavior.
  - Very close naming with `nv12frame-crop.bmp` and `-2d.bmp` can cause accidental replacement.
- **Study notes**:
  - `file` reports BMP `82x84x32` container (RGB dump representation), but comparison logic interprets payload as NV12 bytes after header skip in test harness.
  - Distinct hash from `nv12frame-crop.bmp`, so these are intentionally different reference payloads.

### `sources/gaming/wine/dlls/mf/tests/nv12frame-crop-2d.bmp`
- **Purpose**: Golden output fixture for NV12 crop conversion in 2D-buffer mode (test case 25).
- **Important symbols/config**:
  - Referenced as `.output_bitmap_2d = L"nv12frame-crop-2d.bmp"` in `video_processor_tests[25]`.
  - Coupled to `nv12_crop_sample_2d_desc` with aligned width `nv12_aligned_width=128`, height `84`, length `128*84*3/2`.
- **Dependencies**:
  - Embedded through `resource.rc` RCDATA entry.
  - Compared with `check_2d_mf_sample_collection()`.
- **Integration role**: Encodes expected bytes for padded/stride-aware NV12 crop output from the video processor.
- **Risks**:
  - If alignment assumptions change (e.g., GPU path/driver differences), this fixture becomes brittle.
  - Misusing it in 1D path would overconstrain by stride padding.
- **Study notes**:
  - `file` shows `128x84x32` dump dimensions, matching the aligned-width 2D sample descriptor rather than visible crop width (`82`).

### `sources/gaming/wine/dlls/mf/tests/nv12frame-crop.bmp`
- **Purpose**: Baseline NV12 crop expected output for non-2D run of test case 25.
- **Important symbols/config**:
  - Referenced as `.output_bitmap = L"nv12frame-crop.bmp"` in `video_processor_tests[25]`.
  - Same logical crop target as above (`82x84`) using `nv12_crop_sample_desc`.
- **Dependencies**:
  - RCDATA in `resource.rc`.
  - Loaded by generic bitmap resource loader and validated in sample-collection compare path.
- **Integration role**: Canonical expected result for RGB32-crop input converted to NV12 with cropped frame size in standard path.
- **Risks**:
  - Easy to confuse with `-1d` variant; they are not byte-identical.
  - Regeneration from non-Windows source would break “generated from Windows tests” parity.
- **Study notes**:
  - Same container dimensions as `-1d` (`82x84`) but different content hash, indicating separate expected outcomes across execution paths.

### `sources/gaming/wine/dlls/mf/tests/nv12frame-extra-width-2d.bmp`
- **Purpose**: Golden 2D output fixture for extra-width NV12 case (test case 23, 2D-only path).
- **Important symbols/config**:
  - Referenced in `video_processor_tests[23]` as `.output_bitmap_2d = L"nv12frame-extra-width-2d.bmp"`.
  - Uses `nv12_extra_width_sample_2d_desc` with `nv12_aligned_extra_width=192`, `actual_height=96`, length `192*96*3/2`.
  - Related media type uses `extra_width = actual_width + 0x30` (96 + 48 = 144), with 2D alignment up to 192.
- **Dependencies**:
  - Declared in `resource.rc` as RCDATA.
  - Validated via `check_2d_mf_sample_collection()` in 2D test run.
- **Integration role**: Ensures output correctness when frame width exceeds default and 2D alignment/pitch padding is present.
- **Risks**:
  - Stride/alignment-specific fixture is sensitive to implementation changes in allocator or transform output format behavior.
  - Test is marked `.todo = TRUE`, so regressions may be masked until TODO is tightened.
- **Study notes**:
  - `file` reports `192x96x32` dump dimensions, consistent with aligned 2D pitch, not logical frame width 144.

