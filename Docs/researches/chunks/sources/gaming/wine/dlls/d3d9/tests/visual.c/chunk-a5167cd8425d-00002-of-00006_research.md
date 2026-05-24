## CHUNK: `sources/gaming/wine/dlls/d3d9/tests/visual.c` (bytes 262144–524288)

### Purpose
This chunk is a dense conformance/regression block for D3D9 rendering semantics in Wine/wined3d. It validates shader behavior, fixed-function pipeline behavior, texture/sampler edge cases, stencil/cull interactions, and driver-quirk compatibility using pixel-readback assertions.

### Important symbols and configuration
- Test scaffolding patterns:
  - `create_window()`, `create_device()`, `Direct3DCreate9()`
  - `ok()`, `skip()`, `todo_wine`, `broken()` for expected/quirky outcomes
  - `getPixelColor()`, `color_match()` for framebuffer verification
- Capability gates:
  - `caps.VertexShaderVersion`, `caps.PixelShaderVersion`
  - `caps.TextureCaps` (`D3DPTEXTURECAPS_CUBEMAP`, `NONPOW2CONDITIONAL`, `POW2`)
  - `caps.TextureOpCaps` (`D3DTEXOPCAPS_BUMPENVMAP`, `...LUMINANCE`)
- Major test functions visible:
  - `test_constant_clamp_vs`, `constant_clamp_ps_test`
  - `dp2add_ps_test`, `cnd_test`, `nested_loop_test`
  - `pretransformed_varying_test`, `test_compare_instructions`, `test_vshader_input`
  - `srgbtexture_test`, `test_shademode`, `test_blend`
  - `fixed_function_decl_test`, `test_vshader_float16`
  - `conditional_np2_repeat_test`, `vface_register_test`
  - `fixed_function_bumpmap_test`, `stencil_cull_test`, `test_fragment_coords`
  - Start of `test_pointsize` (truncated in this chunk)
- Heavy use of inline shader bytecode (`vs_1_1/2_0/3_0`, `ps_1_x/2_0/3_0`) to probe exact instruction semantics (`cnd`, `dp2add`, `slt/sge`, loops, `vFace`, `vPos`).

### Dependencies
- D3D9 COM interfaces (`IDirect3DDevice9`, textures/surfaces/shaders/decls/VBs).
- Local helper utilities not defined in this chunk: `adapter_is_warp`, `fill_surface`, `generate_bumpmap_textures`, `float_to_int`, etc.
- Implicit dependency on hardware/driver behavior; many assertions include vendor/WARP exceptions.

### Integration role
This chunk is core compatibility coverage for Wine’s D3D9 path. It encodes Windows-observed behavior (including undefined/quirky cases) so wined3d changes can be regression-tested against real-driver expectations, not just spec-ideal behavior.

### Risks and fragility
- High flake risk from pixel-exact checks, precision variance, and sampler/state quirks.
- Driver-specific undefined-input behavior is intentionally tolerated (`broken()`), which can hide regressions if overused.
- Large state surface (render states, declarations, shaders, texture stages) increases chance of state-leak bugs between tests.
- Performance-heavy segments (large texture lock/fill loops, many draws) can slow CI.

### Study notes
- Treat each function as a behavior contract for one D3D9 corner case.
- Pay special attention to:
  - Constant clamping differences between shader models.
  - `cnd` + `coissue` anomalies in `ps_1.x`.
  - Input declaration mismatches and undefined stream handling.
  - sRGB sampler state interpretation differences across vendors.
  - Fixed-function declaration conversion rules (`D3DCOLOR`, `UBYTE4N`, `USHORT4N`, `FLOAT16_4`).
- This chunk starts and ends mid-function, so full setup/teardown context for the first and last tests is incomplete here.
