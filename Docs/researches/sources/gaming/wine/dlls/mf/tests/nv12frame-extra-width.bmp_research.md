# Research: sources/gaming/wine/dlls/mf/tests/nv12frame-extra-width.bmp

Source group: `group-019005-661bf4e12aa8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/gaming/wine/dlls/mf/tests/nv12frame-extra-width.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/nv12frame-extra-width.bmp)
- Purpose: Golden output/input fixture for NV12 tests where frame width is intentionally larger than the nominal 96px test image.
- Important symbols/configuration: BMP header encodes `144x96x32` (`biSizeImage=55296`), while file size is `76086`; the extra `20736` bytes equals `144*96*3/2` NV12 payload appended after BMP data.
- Dependencies: Compared via `compare_nv12()` and loaded via `load_resource()` in [transform.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:295), with resource registration in [resource.rc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:165).
- Integration role: Used in video processor “extra width” 2D-buffer cases (`output_bitmap_1d` and `input_bitmap`) in [transform.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9935).
- Risks: Tight coupling to exact byte-level conversion output; any converter rounding/stride-policy drift can fail tests even if visuals look correct.
- Study notes: This fixture validates width-extension semantics separately from aligned-2D semantics (`nv12frame-extra-width-2d.bmp` is the aligned counterpart).

### FILE: [sources/gaming/wine/dlls/mf/tests/nv12frame-flip-2d.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/nv12frame-flip-2d.bmp)
- Purpose: Expected NV12 output for flip path when using 2D buffers (aligned stride).
- Important symbols/configuration: BMP header is `128x96x32` (`biSizeImage=49152`), file size `67638`; trailing `18432` bytes equals raw NV12 `128*96*3/2`.
- Dependencies: Consumed by `check_mf_sample_collection(..., use_2d_buffer=TRUE)` and `compare_nv12()` in [transform.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:1605).
- Integration role: Used as `.output_bitmap_2d` in RGB32->NV12 flip tests in [transform.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9773).
- Risks: Assumes aligned width `128` for `96`-wide content; backend alignment rule changes can invalidate fixture without functional regression.
- Study notes: Pairs with `nv12frame-flip.bmp` to distinguish 1D contiguous vs 2D aligned memory layout behavior.

### FILE: [sources/gaming/wine/dlls/mf/tests/nv12frame-flip.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/nv12frame-flip.bmp)
- Purpose: Expected NV12 output for flipped RGB32 input in non-2D (1D/contiguous) path.
- Important symbols/configuration: BMP header is `96x96x32` (`biSizeImage=36864`), file size `50742`; appended `13824` bytes equals `96*96*3/2` NV12 raw plane data.
- Dependencies: Registered in [resource.rc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:113), loaded by `load_resource()` and verified through `compare_nv12()` in [transform.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:1019).
- Integration role: `.output_bitmap` for flip cases converting RGB32 default/negative stride to NV12 in [transform.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9773).
- Risks: If test accidentally routes 2D buffer results to this 1D fixture, failures can be misleading (layout mismatch, not algorithm mismatch).
- Study notes: `compare_nv12()` explicitly skips BMP section and compares appended raw NV12 bytes, so this file is both human-inspectable dump and machine reference blob.

### FILE: [sources/gaming/wine/dlls/mf/tests/nv12frame-grabber.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/nv12frame-grabber.bmp)
- Purpose: Golden frame for sample-grabber sink pipeline tests in NV12 mode.
- Important symbols/configuration: BMP header reports `64x64x32` (`biSizeImage=16384`), file size `22582`; extra `6144` bytes equals NV12 raw `64*64*3/2`.
- Dependencies: Used by `check_mf_sample_collection(..., sample_desc_nv12, L"nv12frame-grabber.bmp")` in [mf.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/mf.c:6254), resource in [resource.rc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:109).
- Integration role: Validates end-to-end media session + sample grabber callback output, not just isolated transform behavior.
- Risks: Fixture stability depends on pipeline timing/format defaults (sample duration, subtype selection) in addition to pixel conversion.
- Study notes: Header bytes show a non-canonical `biPlanes` value in this asset, but Wine tests rely on raw resource bytes and custom comparator logic rather than strict BMP parser conformance.

