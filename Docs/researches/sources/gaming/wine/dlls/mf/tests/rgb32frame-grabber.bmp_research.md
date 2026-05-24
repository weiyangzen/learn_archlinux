# Research: sources/gaming/wine/dlls/mf/tests/rgb32frame-grabber.bmp

Source group: `group-019007-1a54d04b92c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mf/tests/rgb32frame-flip-2d.bmp`
- **Purpose**: Golden-output bitmap for MF transform/video-processor orientation tests when 2D buffer paths are used.
- **Important config**: BMP (`BM`), 96x96, 32bpp, BI_RGB, pixel payload 36,864 bytes (`file` + header dump).
- **Integration role**:
  - Embedded as `RCDATA` in [`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:137).
  - Used in transform matrix cases comparing 1D/2D output expectations (notably test table around [`transform.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9875)).
- **Dependencies**: Compared via transform test helpers/sample descriptors (`check_mf_sample_collection` paths in `transform.c`).
- **Risks**: Very sensitive to stride/origin semantics; accidental “normalization” by image tools can silently break expected flips.

### `sources/gaming/wine/dlls/mf/tests/rgb32frame-flip.bmp`
- **Purpose**: Canonical flipped RGB32 expected frame (bottom-up/negative-stride style outcomes).
- **Important config**: BMP 96x96x32, BI_RGB.
- **Integration role**:
  - Registered in [`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:133).
  - Primary expected output in many transform cases where output stride is negative or orientation is flipped ([`transform.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9749), [`transform.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9804), etc.).
- **Dependencies**: RGB32 compare/dump helpers in MF test harness.
- **Risks**: Orientation regressions can appear as full-frame mismatch; this file is a core sentinel for stride-sign handling.

### `sources/gaming/wine/dlls/mf/tests/rgb32frame-grabber.bmp`
- **Purpose**: Expected sample-grabber RGB32 frame for media-session topology tests.
- **Important config**: BMP 64x64x32, BI_RGB.
- **Integration role**:
  - Embedded via [`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:157).
  - Explicitly checked in sample-grabber pipeline from `test.mp4` ([`mf.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/mf.c:6240)).
- **Dependencies**: `MFCreateSampleGrabberSinkActivate`, callback sample collection, RGB32 buffer descriptor checks.
- **Risks**: Fixture is tightly coupled to decode + color-convert + grabber ordering; codec or converter behavior drift breaks it quickly.

### `sources/gaming/wine/dlls/mf/tests/rgb32frame.bmp`
- **Purpose**: Non-flipped RGB32 baseline reference frame.
- **Important config**: BMP 96x96x32, BI_RGB.
- **Integration role**:
  - Registered in [`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:129).
  - Used as expected output for positive-stride/default-orientation paths and as input fixture for many transform permutations ([`transform.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9765), [`transform.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9818)).
- **Dependencies**: Same transform compare pipeline as other RGB32 fixtures.
- **Risks**: Any change to baseline color conversion or aperture math ripples into many tests.

### `sources/gaming/wine/dlls/mf/tests/rgb555frame-flip.bmp`
- **Purpose**: Flipped RGB555 expected output for format-conversion + orientation tests.
- **Important config**: BMP 96x96x16 (RGB555-class expectations), BI_RGB.
- **Integration role**:
  - Embedded in [`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:177).
  - Expected in RGB32→RGB555 positive-stride/flip cases ([`transform.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9851), [`transform.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9859)).
- **Dependencies**: RGB555 sample descriptors and compare helpers in transform tests.
- **Risks**: 16-bit quantization differences and channel packing are common cross-implementation mismatch sources.

### `sources/gaming/wine/dlls/mf/tests/rgb555frame.bmp`
- **Purpose**: Baseline (non-flipped) RGB555 fixture for conversion validation.
- **Important config**: BMP 96x96x16, BI_RGB.
- **Integration role**:
  - Registered in [`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:173).
  - Used where RGB555 output/input is expected without orientation inversion ([`transform.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9835), [`transform.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9857)).
- **Dependencies**: RGB format subtype mapping (`MFVideoFormat_RGB555`, DMO subtype mapping in transform tests).
- **Risks**: Small per-channel rounding differences can trigger full-image compare failures.

### `sources/gaming/wine/dlls/mf/tests/test-unaligned.mp4`
- **Purpose**: MP4 fixture for “unaligned” geometry/frame-size behavior in topology/session tests.
- **Important config**:
  - H.264 High@L2.0, `avc1`, yuv420p, 60 frames, ~2.002s, ~29.97 fps.
  - Decoded geometry seen by ffprobe: 64x72 (SAR 1:1, DAR 8:9), creation tag `2025-09-02`.
  - Resource comment shows generated from 72x64 I420 + clockwise flip, which explains swapped dimensions ([`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:193)).
- **Integration role**:
  - Embedded as `RCDATA` ([`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:199)).
  - Used by frame-size-change assertions in media session tests ([`mf.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/mf.c:9294), [`mf.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/mf.c:9359)).
- **Dependencies**: MP4 source resolver, topology loader, transform frame-size propagation.
- **Risks**: Fragile against decoder/topology differences; contains `todo_wine` expectations around frame-size values.

### `sources/gaming/wine/dlls/mf/tests/test.mp4`
- **Purpose**: Primary MP4 video fixture for MF media-source/session/grabber and color-conversion test paths.
- **Important config**:
  - H.264 High@L2.0, `avc1`, 64x64 yuv420p, 60 frames, ~2.002s, ~29.97 fps.
  - Generated from GStreamer pipeline (`videotestsrc pattern=smpte100` + rotate + x264) documented in [`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:184).
- **Integration role**:
  - Embedded as `RCDATA` ([`resource.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:190)).
  - Widely referenced by `create_media_source(L"test.mp4", L"video/mp4")`; sample-grabber RGB32 validation uses `rgb32frame-grabber.bmp` ([`mf.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/mf.c:6190), [`mf.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/mf.c:6240)).
- **Dependencies**: MP4 demux/decoder, MF topology resolution, sample-grabber sink callback flow.
- **Risks**: Binary fixture updates (even re-encode with same visible content) can alter timestamps/bitstream and break strict expected sample comparisons.

**Study notes (cross-file)**
- These assets are **golden test vectors**, not generic media; keep bit-exact unless intentionally updating expected outputs.
- Orientation/stride sign and 1D-vs-2D buffer behavior are the dominant coupling themes across these fixtures.
- `resource.rc` comments are authoritative provenance for media generation commands.

