# Research: sources/gaming/wine/dlls/evr/tests/rgb32frame-flip.bmp

Source group: `group-018823-648a4838589e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/evr/tests/Makefile.in`
- **Purpose:** Builds the EVR Wine test DLL (`evr.dll`) for this test suite.
- **Important config/symbols:** `TESTDLL = evr.dll`, `SOURCES = evr.c resource.rc`.
- **Dependencies:** Imports DirectShow/Media Foundation/D3D and support libs (`dxva2`, `mfplat`, `mf`, `evr`, `d3d9`, `user32`, etc.).
- **Integration role:** Declares linker/runtime surface required by `evr.c` tests and bundled bitmap resources.
- **Risks:** Missing import or platform-specific DLL behavior can fail test load before assertions run.
- **Study notes:** This file is the dependency contract for the whole EVR test module.

### `sources/gaming/wine/dlls/evr/tests/evr.c`
- **Purpose:** Comprehensive conformance/regression tests for Wine’s EVR stack (renderer filter, default mixer, default presenter, sample allocator, D3D-backed samples, media-type negotiation, service lookup, and rendering behavior).
- **Important symbols/configuration:**
  - Core helpers: `create_evr()`, `create_graph()`, `create_device()`, `create_window()`, `create_video_type()`.
  - Resource/image helpers: `load_resource()`, `create_d3d_sample()`, `check_presenter_output_()`, RGB diff/dump routines.
  - COM/refcount validation: `EXPECT_REF`, `get_refcount()`, aggregation test with `test_outer`.
  - Host shim for topology wiring: `struct test_host`, `test_host_LookupService()`.
  - Entry point `START_TEST(evr)` orchestrates all test groups.
- **Dependencies:** Heavy use of COM + DirectShow (`IBaseFilter`, pins, graph control/events), Media Foundation (`IMFTransform`, presenter/mixer interfaces, sample allocators), DXVA2/D3D9 (`IDirect3DDeviceManager9`, surfaces).
- **Integration role:** Acts as executable spec for expected Windows EVR behavior; drives Wine implementation parity and prevents regressions in interface exposure, HRESULTs, stream management, timing metadata, and image output transforms (flip/crop/aperture).
- **Risks:**
  - Environment sensitivity: requires D3D9 availability; some tests skip on missing device support.
  - Version variance: `broken(...)`/`todo_wine` markers document known Windows/Wine differences.
  - Pixel-comparison fragility: image-diff thresholds may be sensitive to format/backend changes.
  - Large surface area: failures can stem from topology setup, media type state machine, or device manager lifecycle.
- **Study notes:** Best read by test clusters: filter basics (`test_interfaces`, pins), mixer negotiation (`test_default_mixer*`), presenter behavior (`test_presenter_*`), sample path (`test_surface_sample`, `test_mixer_samples`), then format/aperture/image-validation paths.

### `sources/gaming/wine/dlls/evr/tests/nv12frame.bmp`
- **Purpose:** Embedded test asset used by EVR rendering tests for NV12 input.
- **Important usage detail:** `create_d3d_sample()` loads this resource, then treats trailing data as NV12 planes after skipping BMP payload; code expects NV12 payload length `13824` for `96x96`.
- **Dependencies:** Referenced via `resource.rc` as `RCDATA`; consumed by D3D surface upload + mixer/presenter tests.
- **Integration role:** Provides deterministic NV12 source frame to verify color conversion/orientation pipeline.
- **Risks:** Binary fixture corruption or accidental re-encoding will break image-diff tests; format assumptions are hard-coded.
- **Study notes:** This file is not just a display BMP in test flow; it is parsed as packed fixture data by helper logic.

### `sources/gaming/wine/dlls/evr/tests/resource.rc`
- **Purpose:** Registers bitmap fixtures as `RCDATA` resources for runtime loading by tests.
- **Important symbols/configuration:** Resource keys `rgb32frame.bmp`, `rgb32frame-flip.bmp`, `rgb32frame-crop.bmp`, `nv12frame.bmp`; includes `@makedep` hints.
- **Dependencies:** `load_resource()` in `evr.c` relies on these exact names.
- **Integration role:** Bridges on-disk fixtures into test executable resources, enabling portable test runs.
- **Risks:** Name mismatch between RC entries and lookup strings causes `FindResourceW` failures.
- **Study notes:** Comments indicate fixtures were generated from Windows behavior, so they encode expected-reference outputs.

### `sources/gaming/wine/dlls/evr/tests/rgb32frame-crop.bmp`
- **Purpose:** Golden output reference for cropped rendering validation.
- **Important usage detail:** Used in `test_mixer_video_aperture()` via `check_presenter_output_()`; expected to match crop scenario (header indicates ~`34x56` RGB32).
- **Dependencies:** Loaded from `RCDATA` by name.
- **Integration role:** Validates aperture/cropping behavior against known Windows output.
- **Risks:** Any change in crop math, orientation, or color handling can trigger diff failures.
- **Study notes:** Serves as assertion oracle for `MF_MT_GEOMETRIC_APERTURE` and pan/scan-related behavior tests.

### `sources/gaming/wine/dlls/evr/tests/rgb32frame-flip.bmp`
- **Purpose:** Golden output reference for vertically flipped/expected-presenter orientation path.
- **Important usage detail:** Used by `test_presenter_orientation()` and aperture tests; compared with tolerance (`diff <= 5`).
- **Dependencies:** Loaded as `RCDATA` and compared against captured presenter image buffer.
- **Integration role:** Confirms orientation correctness from mixer/presenter output pipeline.
- **Risks:** Backend-specific rendering differences can produce near-threshold diffs; fixture drift breaks deterministic checks.
- **Study notes:** This is the main “expected frame” for RGB32 post-render comparisons.

