## `sources/gaming/wine/dlls/d2d1/tests/d2d1.c` (Chunk 1/4)

### Purpose
This chunk builds the core test harness for Wine’s Direct2D (`d2d1`) conformance tests and implements many rendering/geometry behavior tests. It validates API semantics, state handling, geometry processing, and pixel output parity against expected results.

### Important symbols and configuration
- Test infrastructure:
  - `struct d2d1_test_context`, `init_test_context_()`, `release_test_context_()`
  - `queue_test()`, `run_queued_tests()`, `thread_func()` for optional multi-threaded test execution (`use_mt`)
- Device/render setup:
  - `create_d3d10_device()`, `create_d3d11_device()`, `create_device()`, `create_swapchain()`, `create_render_target*()`
- Output verification:
  - Readback helpers (`get_surface_readback()`, `release_resource_readback()`)
  - Pixel/hash comparators (`compare_colour*()`, `compare_float()`, `compare_sha1()`, `compare_surface()`)
  - Figure-diff serializer/deserializer (`serialize_figure()`, `deserialize_figure()`, `compare_figure()`)
- Geometry capture mock:
  - `struct geometry_sink` + `geometry_sink_vtbl` + `geometry_sink_check_()` for validating `Simplify()` output
- Effect metadata fixtures:
  - Large XML strings (`effect_xml_a/b/c/...`) for custom effect property parsing/validation scenarios
- Shader fixtures:
  - `test_vs_code`, `test_ps_code`

### Dependencies
- Direct2D/Direct3D stack: `d2d1_3.h`, `d2d1effectauthor.h`, `d3d11.h`, D3D10 APIs, DXGI
- Text/image subsystems: `dwrite.h`, `wincodec.h`
- Crypto for image fingerprinting: `wincrypt.h` (SHA1)
- Wine test framework: `wine/test.h`

### Integration role
- Acts as a foundational conformance suite for Wine’s `d2d1` implementation.
- Verifies cross-backend behavior (D3D10 vs D3D11 paths) with identical assertions.
- Uses golden SHA1 image checks and geometry structural checks to catch regressions in rendering and path processing.

### Tests covered in this chunk (partial list)
- `test_clip`, `test_state_block`
- Brush tests: `test_color_brush`, `test_bitmap_brush`, `test_image_brush`, `test_linear_brush`, `test_radial_brush`
- Geometry tests: `test_path_geometry`, `test_rectangle_geometry`, `test_rounded_rectangle_geometry`
- Format/alpha/shared-resource coverage starts: `test_bitmap_formats`, `test_alpha_mode`, `test_shared_bitmap` (truncated in this chunk)

### Risks and edge observations
- Hash-based rendering checks are sensitive to backend/driver/platform differences; code already marks some cases with `todo_wine`/`broken(...)`.
- `compare_float()` uses bit reinterpretation via pointer cast (common in old C tests, but aliasing-sensitive style).
- Heavy manual heap management in geometry/figure helpers; correctness depends on all cleanup paths executing.
- Multi-threaded test queue improves throughput but can complicate debugging order-dependent failures.

### Study notes
- Read this file as two layers:
  1. Reusable harness utilities (context creation, readback, comparison, geometry sink mock).
  2. Individual behavioral tests that encode expected Windows semantics.
- For future debugging, focus first on helper invariants (`compare_surface`, `geometry_sink_check_`) before per-test logic.
- This is only chunk 1/4; `test_shared_bitmap` is cut off and later sections likely continue resource-sharing and additional API coverage.
