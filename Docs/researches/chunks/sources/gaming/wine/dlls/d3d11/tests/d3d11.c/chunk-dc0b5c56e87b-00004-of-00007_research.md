## Chunk `sources/gaming/wine/dlls/d3d11/tests/d3d11.c` (786432–1048576)

### Purpose
This chunk is a dense conformance block for D3D11 behavior in Wine, focused on:
- UAV creation/clear/load/store semantics across texture dimensions and formats.
- Depth/stencil default state, depth-only draw paths, and stencil front/back behavior.
- Shader semantics and inter-stage contracts (VS↔PS matching, partial inputs, sysval semantics).
- Input layout validation, alignment, and input assembler format conversion behavior.
- Shader instruction correctness for SM4/SM5 control-flow and bit-manipulation ops.
- Feature/query APIs (`CheckFeatureSupport`, `CheckFormatSupport`) and FL9.x behavior.

### Important symbols / configuration
- Repeated harness primitives: `init_test_context`, `release_test_context`, `draw_quad`, `draw_quad_vs`, `check_texture_*`, `get_*_readback`.
- Strong use of static compiled shader blobs (`DWORD ..._code[]`) for deterministic opcode coverage.
- Feature-level gates: explicit checks for `D3D_FEATURE_LEVEL_11_0`, `10_x`, `9_x` paths.
- Format/dimension tables drive expected behavior:
  - UAV descriptor matrix (`tests[]`, `invalid_desc_tests[]`) for `TEXTURE2D/2DARRAY/3D`.
  - Input-layout format tables (`layout_formats`, alignment test cases).
  - Format-support capability tables (`index_buffers`, `vertex_buffers`, `blend`, display support checks).
- Compatibility allowances:
  - `todo_wine`, `todo_wine_if`, `broken(...)` mark known divergence (driver/vendor/WARP quirks).

### Dependencies
- D3D11/DXGI COM interfaces: device/context, UAV/RTV/DSV, shaders, buffers, input layouts, rasterizer/blend/depth-stencil states.
- Test framework helpers/macros (`ok`, `skip`, `trace`, `winetest_push_context`, `ARRAY_SIZE`, compare helpers).
- Windows GDI/DXGI surface interop in `test_getdc` (`IDXGISurface1_GetDC`, DIB checks).

### Integration role
- Acts as regression and spec-approximation guardrail for Wine’s D3D11 implementation.
- Encodes expected API validation (`E_INVALIDARG`/`E_FAIL`), default state behavior, and shader execution semantics.
- Provides cross-driver tolerance points while still pinning core correctness.

### Risks / fragile areas
- Driver-specific behavior and historical Windows-version differences can cause noisy failures.
- Large opcode-focused tests are brittle if shader compiler output assumptions change.
- Extensive hardcoded expected colors/bit patterns can mask root cause without careful context tracing.
- Partial chunk ends mid-function (`test_cs_uav_store`), so full control-flow/outcome for later tests is not visible here.

### Study notes
- Good entry points for understanding intent:
  1. `test_create_unordered_access_view` (descriptor validation logic).
  2. `test_create_input_layout` + `test_input_layout_alignment` + `test_input_assembler` (IA contract).
  3. `test_uint_shader_instructions`, `test_sm4_*`, `test_sm5_swapc_instruction` (opcode semantics).
  4. `test_format_support` and `test_fl9_draw` (feature-level capability policy).
