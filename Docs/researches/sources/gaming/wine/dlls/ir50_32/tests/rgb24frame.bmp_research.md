# Research: sources/gaming/wine/dlls/ir50_32/tests/rgb24frame.bmp

Source group: `group-018925-ca61f6d377ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/ir50_32/tests/Makefile.in`
- **Purpose:** Declares the Wine test module for `ir50_32` codec tests.
- **Important symbols/config:**
  - `TESTDLL = ir50_32.dll`
  - `IMPORTS = msvfw32` (Video for Windows codec APIs)
  - `SOURCES = ir50_32.c resource.rc`
- **Dependencies:** Wine build system + `msvfw32` import library.
- **Integration role:** Ensures the test binary links codec API calls and packages resource script alongside test code.
- **Risks:** Minimal; drift risk if source/resource filenames change without updating this list.
- **Study notes:** This file is the build entrypoint; if tests fail to compile/link, check imports and source list first.

### FILE: `sources/gaming/wine/dlls/ir50_32/tests/ir50_32.c`
- **Purpose:** Conformance/regression tests for Indeo Video 5 (`IV50`) codec behavior in format negotiation, compression, and decompression paths.
- **Important symbols/config:**
  - `test_formats()`: exercises `ICLocate/ICGetInfo/ICDecompress*` and `ICDecompressEx*` query/begin/end semantics.
  - `test_compress()`: loads `rgb24frame.bmp`, checks `ICCompress*` capabilities, expected format, output size behavior, keyframe flag.
  - `test_decompress()`: decodes `iv50frame.bin`, compares against RGB reference with tolerance (`diff < 4%`).
  - `START_TEST(ir50_32)`: preflight codec availability; skips when codec unavailable (notably Windows 10 comment).
  - Uses `todo_wine` for known Wine/native mismatches.
- **Dependencies:** `windef.h`, `wingdi.h`, `vfw.h`, Wine test harness (`wine/test.h`), and RCDATA resources (`rgb24frame.bmp`, `iv50frame.bin`).
- **Integration role:** Validates Wine’s `ir50_32` implementation against expected native-like VfW behavior and captures known divergence points.
- **Risks:**
  - Brittle constants (`0x5100`, fixed dimensions/bit depths).
  - Platform variability (codec absent/nonfunctional).
  - Tolerance-based image check can hide subtle regressions or fail under codec behavior shifts.
  - `todo_wine` can accumulate and mask long-term gaps if not periodically revisited.
- **Study notes:** Good map of VfW codec contract details (`ICDecompressQuery`, bitfields handling, FOURCC acceptance, scaling/cropping constraints).

### FILE: `sources/gaming/wine/dlls/ir50_32/tests/iv50frame.bin`
- **Purpose:** Binary fixture containing one pre-encoded IV50 frame.
- **Important symbols/config:** Consumed as `RCDATA` named `iv50frame.bin`; size taken from `SizeofResource()`.
- **Dependencies:** Embedded by `resource.rc`; consumed by `test_decompress()`.
- **Integration role:** Golden compressed input for decoder validation against RGB reference.
- **Risks:** Binary corruption or accidental regeneration changes test expectations; content is opaque in-text and provenance-sensitive.
- **Study notes:** Treated as canonical sample encoded by native `ir50_32.dll` (per resource comments).

### FILE: `sources/gaming/wine/dlls/ir50_32/tests/resource.rc`
- **Purpose:** Embeds test fixtures into the test module as Windows resources.
- **Important symbols/config:**
  - `rgb24frame.bmp RCDATA rgb24frame.bmp`
  - `iv50frame.bin RCDATA iv50frame.bin`
  - `@makedep` annotations for build dependency tracking.
- **Dependencies:** `windef.h`, Wine resource build tooling.
- **Integration role:** Enables resource loading via `FindResourceW/LoadResource/LockResource` in tests without filesystem runtime dependency.
- **Risks:** Resource name/type mismatch would break runtime lookup; fixture filename changes must be mirrored here.
- **Study notes:** Resource names (including extension/case) are part of test API contract.

### FILE: `sources/gaming/wine/dlls/ir50_32/tests/rgb24frame.bmp`
- **Purpose:** Reference 24-bit RGB bitmap fixture used as compression input and decompression expected output.
- **Important symbols/config:** Parsed in code as BMP (`BITMAPFILEHEADER` + `BITMAPINFOHEADER` + pixel data); tests expect `96x96`, `24bpp`.
- **Dependencies:** Embedded via `resource.rc`; consumed by `test_compress()` and `test_decompress()`.
- **Integration role:** Ground-truth frame for round-trip quality and format checks.
- **Risks:** Header/pixel offset assumptions in test code are fixed; any fixture format change (dimensions/bit depth/layout) will invalidate multiple assertions.
- **Study notes:** Acts as the visual baseline paired with `iv50frame.bin` for codec fidelity scoring.

