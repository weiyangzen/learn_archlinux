### Chunk Notes: `sources/gaming/wine/dlls/d3d11/tests/d3d11.c` (chunk `00005/00007`)

#### Purpose
This chunk is a dense middle section of Wine’s D3D11 conformance tests, focused on shader-instruction semantics and pipeline-state behavior across compute, pixel, geometry, tessellation, UAV/SRV/SO resources, and feature-level differences.  
It validates correctness by executing precompiled shader bytecode and checking GPU-visible outputs (textures/buffers/counters/statistics).

#### Important symbols / configuration
- Test entry points in this chunk include:
  - `test_uav_store_immediate_constant()`
  - `test_ps_cs_uav_binding()`
  - `test_atomic_instructions()`
  - `test_sm4_ret_instruction()`
  - `test_primitive_restart()`
  - `test_resinfo_instruction()`
  - `test_sm5_bufinfo_instruction()`
  - `test_sampleinfo_instruction()`
  - `test_render_target_device_mismatch()`
  - `test_buffer_srv()`
  - `test_unaligned_raw_buffer_access()`
  - `test_uav_counters()`
  - `test_dispatch_indirect()`
  - `test_compute_shader_registers()`
  - `test_tgsm()`
  - `test_geometry_shader()`
  - `test_quad_tessellation()`
  - `test_stream_output()` / `test_fl10_stream_output_desc()` / `test_stream_output_resume()` / `test_stream_output_components()` / `test_stream_output_vs()`
  - `test_gather()` and beginning of `test_gather_c()`.
- Core patterns:
  - Embedded DXBC arrays (`static const DWORD ..._code[]`) with `#if 0` HLSL comments documenting intent.
  - Repeated setup/teardown with `init_test_context()`, `create_buffer()`, `Create*Shader()`, `Dispatch()/Draw()`, then `check_*` assertions.
- Feature-level gates:
  - Frequent hard requirements on `D3D_FEATURE_LEVEL_11_0`, with selective support paths for FL10.x/SM4.x.
- Vendor/driver guards:
  - `todo_wine_if(!damavand...)`, `is_intel_device()`, `is_warp_device()` indicate known implementation variance and expected non-portable behaviors.
- SO/UAV specifics:
  - Extensive validation of `D3D11_SO_DECLARATION_ENTRY` legality, UAV counters (`CopyStructureCount`), append/consume buffers, indirect dispatch args, raw/structured/typed view dimension queries.

#### Dependencies and integration role
- Depends heavily on shared d3d11 test harness helpers:
  - Resource creation/readback helpers (`get_buffer_readback`, `get_texture_readback`, `release_resource_readback`)
  - Comparison helpers (`compare_color`, `compare_vec4`, `compare_float`)
  - Render helpers (`draw_quad`, `draw_color_quad`, `set_quad_color`).
- Integrates as conformance coverage for Wine’s D3D11 implementation and backend drivers:
  - Verifies state binding isolation (PS vs CS UAV/CB separation),
  - instruction semantics (atomics, `resinfo`, `bufinfo`, gather/gather_cmp),
  - stage behavior (GS/HS/DS/SO),
  - and object lifetime/reference correctness.

#### Risks / fragility observed
- Very high sensitivity to driver quirks and undefined behavior:
  - Unaligned raw buffer access explicitly noted as undefined on Intel hardware.
  - Rebinding requirements to avoid stale sample-count results on some AMD hardware.
- Many strict equality checks on float outputs; while often safe for controlled constants, this can be brittle with backend precision differences.
- Large inline DXBC blobs reduce maintainability and make intent tracing harder without the `#if 0` HLSL.
- This chunk is partial: starts mid-bytecode and ends mid-`test_gather_c()` expected data, so full control flow and closing assertions for the final test are not visible here.

#### Study notes
- If reviewing behavior regressions, prioritize:
  1. UAV counter/append-consume path (`test_uav_counters`, `test_dispatch_indirect`),
  2. SO declaration validation matrices (`test_stream_output*`),
  3. gather/gather_cmp semantics across SM4.1/SM5 (`test_gather`, `test_gather_c`),
  4. atomic instruction parity across PS/CS (`test_atomic_instructions`).
- The `#if 0` HLSL comments are the fastest way to understand each DXBC blob’s intended semantics.
