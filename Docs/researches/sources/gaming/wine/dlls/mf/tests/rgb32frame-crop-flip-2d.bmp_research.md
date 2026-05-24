# Research: sources/gaming/wine/dlls/mf/tests/rgb32frame-crop-flip-2d.bmp

Source group: `group-019006-f94f2ab52fcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/mf/tests/nv12frame.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/nv12frame.bmp)
- **Purpose:** Canonical NV12 reference fixture for MF transform/DMO output validation and some input sample creation paths.
- **Important config:** BMP header reports `96x96x32` (`cbSize=36918`), but file size is `50742`; tests intentionally treat trailing `13824` bytes as raw NV12 payload ([transform.c:4550](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:4550)-[4553](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:4553)).
- **Dependencies:** Embedded as `RCDATA` via [resource.rc:90](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:90), loaded by `load_resource()`, compared through `compare_nv12()` ([transform.c:1019](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:1019)).
- **Integration role:** Used across sample-collection checks, DMO buffer checks, and conversion matrix entries ([transform.c:5200](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:5200), [8684](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:8684), [9747](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9747)).
- **Risks:** Easy to regenerate incorrectly (must preserve “BMP dump + appended NV12 plane bytes” convention); small format drift breaks many tests at once.

### [sources/gaming/wine/dlls/mf/tests/resource.rc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc)
- **Purpose:** Single manifest that embeds MF test fixtures (audio/video/bin/bitmaps) into the test module as `RT_RCDATA`.
- **Important symbols/config:** `@makedep` comments + `name RCDATA name` entries (e.g., [resource.rc:89](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:89)-[182](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:182)); includes reproducibility notes for some generated assets.
- **Dependencies:** Build consumes `@makedep`; runtime retrieval is via `FindResourceW/LoadResource/LockResource` in [mf.c:1769](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/mf.c:1769) and [transform.c:297](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:297).
- **Integration role:** Decouples tests from filesystem layout; fixture names become stable lookup keys used throughout `transform.c`.
- **Risks:** Manifest drift can silently break embedding; notable typo-like dependency comment at [resource.rc:125](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:125) (`@makedep: i420frame.bmp` for `i420frame-2d.bmp`).

### [sources/gaming/wine/dlls/mf/tests/rgb24frame.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/rgb24frame.bmp)
- **Purpose:** RGB24 bitmap fixture registered for MF tests.
- **Important config:** `96x96x24`, `cbSize=27702`.
- **Dependencies:** Declared in [resource.rc:182](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/resource.rc:182); format support code exists (`compare_rgb24`, `dump_rgb24`) at [transform.c:1142](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:1142), [1211](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:1211).
- **Integration role:** Available as a golden artifact for RGB24 compare/dump paths.
- **Risks:** No direct active check reference found in current `transform.c` search, so fixture can go stale without immediate test failure.

### [sources/gaming/wine/dlls/mf/tests/rgb32frame-crop-flip-2d.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/rgb32frame-crop-flip-2d.bmp)
- **Purpose:** Expected **2D buffer** output for cropped+flipped RGB32 conversion scenarios.
- **Important config:** `96x84x32`, `cbSize=32310`.
- **Dependencies:** Used as `.output_bitmap_2d` in conversion matrix entries ([transform.c:9867](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9867), [9884](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9884), [9892](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9892)).
- **Integration role:** Verifies 2D-surface path semantics (stride/alignment + flip/crop) match expected image content.
- **Risks:** Highly sensitive to stride interpretation and vertical orientation rules across GPU/driver paths.

### [sources/gaming/wine/dlls/mf/tests/rgb32frame-crop-flip.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/rgb32frame-crop-flip.bmp)
- **Purpose:** Expected **1D** cropped+flipped RGB32 output; also reused as subsequent input in round-trip tests.
- **Important config:** `82x84x32`, `cbSize=27606`.
- **Dependencies:** Produced in NV12/aperture cases and consumed in follow-up RGB32 transforms ([transform.c:9867](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9867), [9873](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9873)).
- **Integration role:** Golden reference for crop+flip correctness when not using the 2D-specific expected file.
- **Risks:** Off-by-one crop or sign-of-stride bugs show up here first; same-size-but-wrong-orientation regressions are common.

### [sources/gaming/wine/dlls/mf/tests/rgb32frame-crop.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/rgb32frame-crop.bmp)
- **Purpose:** Cropped RGB32 reference without the flip variant.
- **Important config:** `82x84x32`, `cbSize=27606`.
- **Dependencies:** Used as input in RGB32-crop-to-NV12 matrix case ([transform.c:9949](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9949)) and as expected output in D3D aperture-cropping validation ([transform.c:11660](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:11660)).
- **Integration role:** Separates “crop-only” correctness from “crop+flip” behavior.
- **Risks:** Crop rectangle semantics (aperture origin/size) can vary by implementation and cause subtle mismatches.

### [sources/gaming/wine/dlls/mf/tests/rgb32frame-extra-width.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/rgb32frame-extra-width.bmp)
- **Purpose:** RGB32 fixture for **extra-width/stride-padding** scenarios.
- **Important config:** `144x96x32`, `cbSize=55350` (wider than normal frame width paths).
- **Dependencies:** Used as expected output and as subsequent input in stride-focused conversion matrix entries ([transform.c:9919](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9919), [9925](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9925), [9933](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/tests/transform.c:9933)).
- **Integration role:** Guards logical-width vs buffer-pitch handling in RGB32↔NV12 transforms.
- **Risks:** Padding/stride bugs may only appear on “extra width” buffers; regressions can pass normal-width fixtures but fail this one.

