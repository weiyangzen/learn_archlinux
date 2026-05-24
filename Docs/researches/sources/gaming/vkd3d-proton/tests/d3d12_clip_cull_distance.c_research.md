# Research: sources/gaming/vkd3d-proton/tests/d3d12_clip_cull_distance.c

Source group: `group-018344-1e74076ecc4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/d3d12_clip_cull_distance.c`

### Purpose
Validates D3D12 clip-distance and cull-distance behavior in `vkd3d-proton`, across both DXBC and DXIL shader paths, including:
- VS-only clip distance,
- GS-modified clip distance,
- multiple clip-distance components,
- combined clip + cull distance packing/semantics.

It checks raster results via render-target color readback (`0xff00ff00` drawn green, `0xffffffff` clear white).

### Important Symbols / Configuration
- `check_clip_distance(...)`: reusable draw+readback routine for many clip-distance sign patterns.
- `test_clip_distance(bool use_dxil)`: main clip-distance suite; builds root signature/PSOs, toggles VS/GS variants, tests constants vs vertex input.
- `test_combined_clip_and_cull_distances(bool use_dxil)`: validates 4 clip + 4 cull channels and expected per-triangle visibility.
- Entry points:
  - `test_clip_distance_dxbc()`, `test_clip_distance_dxil()`
  - `test_combined_clip_and_cull_distances_dxbc()`, `test_combined_clip_and_cull_distances_dxil()`
- Shader binaries are embedded (`vs_code_*`, `gs_code_*`, `vs_multiple_*`) with commented HLSL (`#if 0`) as source reference.
- Key pipeline setup:
  - `D3D_PRIMITIVE_TOPOLOGY_TRIANGLESTRIP`
  - RT size `640x480`
  - input layout includes `POSITION`, `CLIP_DISTANCE[n]`, `CULL_DISTANCE[n]`
  - root params include VS and GS CBVs with shader-visibility-specific bindings.

### Dependencies
- Test harness: `d3d12_crosstest.h` utilities (`init_test_context`, `create_pipeline_state*`, `update_buffer_data`, `check_sub_resource_uint`, `get_texture_readback_with_command_list`, etc.).
- D3D12 COM interfaces (`ID3D12Device`, `ID3D12GraphicsCommandList`, `ID3D12PipelineState`, resources, CBVs).
- DXIL support gate: `context_supports_dxil()`.

### Integration Role
Acts as a regression/compatibility guard for shader semantic mapping from D3D12 to Vulkan translation paths:
- correctness of `SV_ClipDistance` / `SV_CullDistance`,
- stage interaction (VS->GS),
- array/channel packing and split semantics,
- behavior parity between DXBC and DXIL frontend inputs.

### Risks / Fragility
- Large embedded shader blobs are hard to review/update; drift from intended HLSL is easy.
- Heavy command-list setup duplication increases maintenance and copy/paste error risk.
- Exact pixel-color assertions can be sensitive to backend/raster edge-case differences.
- Test matrix is broad but still pattern-based; some semantic edge cases may remain untested.
- `cull_distance_tests` contains a duplicated vector case (`{-1,-1,1,-1}` appears twice), which may be intentional but reduces unique coverage.

### Study Notes
- Understand expected behavior through sign convention: negative clip/cull values progressively reject geometry.
- Two-triangle strip layout is validated with half-screen/point sampling to detect per-triangle visibility.
- The sequence “draw -> transition to copy source -> readback -> reset -> transition back” is central to the harness pattern.
- Good file to study semantic packing behavior (`SV_ClipDistance1/2`, `SV_CullDistance1/2`) and cross-stage propagation.

