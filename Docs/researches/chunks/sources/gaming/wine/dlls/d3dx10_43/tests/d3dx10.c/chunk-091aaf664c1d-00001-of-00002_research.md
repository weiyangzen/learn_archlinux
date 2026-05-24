## CHUNK Notes — `sources/gaming/wine/dlls/d3dx10_43/tests/d3dx10.c` (bytes 0–262144)

**Purpose**
- This chunk defines the core test scaffolding and large fixture corpus for Wine’s `d3dx10_43` image/texture pipeline tests.
- It validates `D3DX10` behavior for image info parsing, texture creation, load-info handling, async loader/processor/thread-pump flows, and full device-state reset (`D3DX10UnsetAllDeviceObjects`).

**Important symbols and configuration**
- `debug_d3dx10_filter()` formats D3DX10 filter flags for diagnostics.
- DDS structures/constants:
  - `dds_pixel_format`, `dds_header`, `dds_header_dxt10`
  - helpers `fill_dds_header()`, `set_dxt10_dds_header()`, `set_dds_header_dxt10()`
- Massive binary fixtures:
  - many `test_*` arrays for BMP/PNG/JPG/GIF/TIFF/WMP and many DDS variants (legacy + DX10 headers, BC/DXT/cube/volume/array/3D).
  - expected decoded pixel payloads (`*_data`) and filter-output reference images (`a8r8g8b8_*` tables).
- Table-driven expectations:
  - `test_image[]` (input bytes + expected `D3DX10_IMAGE_INFO` + expected pixel payload)
  - `test_image_load_info[]` (valid `D3DX10_IMAGE_LOAD_INFO` transformation cases)
  - `test_invalid_image_load_info[]` (error-path matrix, including phase-specific expectations)
- Async/threading mocks:
  - custom `ID3DX10ThreadPump` vtable stub (`thread_pump`)
  - synthetic `ID3DX10DataLoader`/`ID3DX10DataProcessor` implementations and counters to verify call order/thread affinity.
- Utility verification framework:
  - format helpers (`is_block_compressed`, `is_srgb_format`, `get_bpp_from_format`)
  - readback/cmp helpers (`resource_readback`, `check_test_readback`, desc checkers, image-info checkers)
  - temp-file/resource-module helpers (`create_file`, `create_resource_module`, delete helpers)
  - device bootstrap (`create_device()` tries HW → WARP → REF).

**Dependencies**
- Direct3D/DXGI APIs (`d3d10`, `d3d10_1`, DXGI formats/resources).
- Wine test framework (`wine/test.h`, `ok`, `todo_wine_if`, `winetest_push_context`).
- Windows file/resource APIs (`CreateFileW`, `UpdateResourceW`, `LoadLibraryExW`, etc.).
- COM + D3DX10 async interfaces (`ID3DX10DataLoader`, `ID3DX10DataProcessor`, `ID3DX10ThreadPump`).

**Integration role**
- Acts as regression and compatibility gate for Wine’s D3DX10 emulation, especially around:
  - image decoder format mapping (legacy DDS + DXT10),
  - texture creation semantics and descriptor derivation,
  - mip/cube/array/volume handling,
  - async pipeline threading behavior,
  - device-state cleanup correctness.
- Data tables encode Windows-native behavior expectations (including `todo_wine` deltas).

**Risks / fragility**
- Very large inline byte fixtures are hard to audit and easy to desync from expected outputs.
- Behavior varies by `D3DX10_SDK_VERSION`; conditional expectations can hide regressions.
- Threading tests rely on precise event ordering/counters; race sensitivity is non-trivial.
- Some assertions intentionally skip/`todo` for backend differences (e.g., OpenGL compressed 3D readback), so coverage is uneven by renderer.
- Chunk ends mid-function (`test_create_texture`), so later validation logic is not visible here.

**Study notes**
- Best reading order in this chunk:
  1. Helpers (`check_*`, readback, format utilities),
  2. fixture tables (`test_image*`, `test_*_load_info`),
  3. async mocks/thread-pump shims,
  4. top-level tests (`test_D3DX10*`, `test_get_image_info`, `test_create_texture` start).
- For behavior questions, prioritize table entries over ad-hoc calls; most edge cases are encoded there.
