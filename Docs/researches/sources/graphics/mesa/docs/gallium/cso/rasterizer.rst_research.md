# Research: sources/graphics/mesa/docs/gallium/cso/rasterizer.rst

Source group: `group-020596-daee8cbb6128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/docs/gallium/cso/blend.rst`
- **Purpose**: Specifies Gallium blend state for combining fragment outputs with render targets, including classic blending and logic operations.
- **Important symbols/configuration**: Global fields like `logicop_enable`, `logicop_func`, `independent_blend_enable`, `alpha_to_coverage`, `alpha_to_one`, `max_rt`; per-RT `rt[]` fields (`blend_enable`, `rgb_func/src/dst`, `alpha_func/src/dst`, `colormask`); enums `PIPE_LOGICOP`, `PIPE_BLEND`, `PIPE_BLENDFACTOR`, `PIPE_MASK`.
- **Dependencies**: Depends on fragment shader outputs, MRT setup, multisample coverage behavior, and render-target format behavior (dithering is implementation-dependent).
- **Integration role**: Sits late in pipeline after fragment shading; controls final color write semantics and per-target write masks. Logicop path overrides normal blend path across all RTs.
- **Risks / gotchas**: Logicops ignore `blend_enable` and per-RT differentiation; dual-source blending effectively limited to 1 MRT; dither behavior is non-portable; `max_rt` misuse can waste driver programming cost.
- **Study notes**: Treat logicop mode as mutually exclusive with blend math. Track explicit edge cases: alpha-to-coverage/alpha-to-one apply regardless of multisample enable.

### `sources/graphics/mesa/docs/gallium/cso/dsa.rst`
- **Purpose**: Defines combined depth/stencil/alpha test state used for fragment rejection and buffer updates.
- **Important symbols/configuration**: Depth (`enabled`, `writemask`, `func`), stencil arrays (`enabled`, `func`, `valuemask`, `writemask`, `fail_op`, `zfail_op`, `zpass_op`), alpha test (`enabled`, `func`, `ref_value`); enums `PIPE_FUNC`, `PIPE_STENCIL_OP`.
- **Dependencies**: Coupled with depth/stencil attachments, fragment outputs, and two-sided stencil capability in hardware/driver.
- **Integration role**: Core fixed-function test stage controlling accept/reject and side effects (depth/stencil writes).
- **Risks / gotchas**: Execution order is fixed (`alpha -> stencil -> depth`); second stencil entry undefined unless two-sided stencil enabled.
- **Study notes**: Keep mental model of per-test enable bits plus per-test funcs/masks; correctness bugs often come from mask/op combinations, not just compare funcs.

### `sources/graphics/mesa/docs/gallium/cso/rasterizer.rst`
- **Purpose**: Defines rasterization behavior for primitives (culling, fill, shading interpolation, lines/points, clipping, multisample, conservative raster).
- **Important symbols/configuration**: Major groups include shading (`flatshade`, `flatshade_first`), polygon state (`front_ccw`, `cull_mode`, `fill_front/back`, offsets), line and point controls (`line_*`, `point_*`, `sprite_coord_*`), clip/depth controls (`clip_halfz`, `depth_clip_*`, `depth_clamp`, `clip_plane_enable`), conservative raster (`conservative_raster_mode`, `*_dilate`, `subpixel_precision_*`), and API-convention toggles (`half_pixel_center`, `bottom_edge_rule`).
- **Dependencies**: Strong dependency on `pipe_caps` capability flags, primitive topology, shader semantics (e.g., `TGSI_SEMANTIC_COLOR`, texcoord semantics), and API frontend conventions (GL vs D3D behavior).
- **Integration role**: Converts post-vertex primitives into fragments with precise ownership/interpolation/clipping semantics; bridges API-specific raster rules into Gallium state.
- **Risks / gotchas**: Many conditional validity constraints (`sprite_coord_enable` implies `point_quad_rasterization` and no `point_smooth`; `point_tri_clip` invalid without quad rasterization); API rule mismatches (pixel center, edge rule, clip-space Z); conservative raster overrides smoothing/stipple settings.
- **Study notes**: Read as a constraint-heavy contract, not just field list. Validate state combinations against `pipe_caps` and primitive types to avoid frontend-driver disagreement.

### `sources/graphics/mesa/docs/gallium/cso/sampler.rst`
- **Purpose**: Describes per-sampler texture addressing/filtering/comparison/LOD/anisotropy behavior.
- **Important symbols/configuration**: Coordinate wrap (`wrap_s/t/r` with `PIPE_TEX_WRAP_*`), filters (`min_img_filter`, `mag_img_filter`, `min_mip_filter`), shadow compare (`compare_mode`, `compare_func`), coordinate domain (`unnormalized_coords`), LOD controls (`lod_bias`, `min_lod`, `max_lod`), border handling (`border_color`), quality knobs (`max_anisotropy`, `seamless_cube_map`).
- **Dependencies**: Tied to sampler view format interpretation, driver caps (notably border-color quirks), shader texture instructions, and texture completeness/mipmap availability.
- **Integration role**: Governs texture fetch semantics used by shader stages; critical for visual correctness and performance quality tradeoffs.
- **Risks / gotchas**: `PIPE_TEX_WRAP_CLAMP` legacy inconsistency across hardware; `unnormalized_coords` restricts allowed wrap modes; anisotropy enable semantics vary by driver threshold.
- **Study notes**: Distinguish three independent axes: address mode, image/mip filtering, and compare/LOD path. Border-color interpretation must be checked against cap quirks.

### `sources/graphics/mesa/docs/gallium/cso/shader.rst`
- **Purpose**: Minimal CSO doc for shader state object representation.
- **Important symbols/configuration**: Single member `tokens` (TGSI token list).
- **Dependencies**: Depends on TGSI IR/token stream and stage-specific shader binding elsewhere in Gallium docs/code.
- **Integration role**: Container state handed to drivers/draw pipeline for shader execution.
- **Risks / gotchas**: This page is intentionally sparse; semantic meaning, validation, and stage interfaces are external to this file.
- **Study notes**: Use as entry pointer only; real behavior must be studied in TGSI and stage-specific Gallium documentation.

### `sources/graphics/mesa/docs/gallium/cso/velems.rst`
- **Purpose**: Defines vertex element layout mapping from `pipe_vertex_buffers` into shader input attributes.
- **Important symbols/configuration**: Per-element fields `src_offset`, `instance_divisor`, `vertex_buffer_index`, `src_format` (`PIPE_FORMAT`); padding rule for missing components uses `(0,0,0,1)`.
- **Dependencies**: Depends on driver-supported vertex formats, instancing behavior, vertex shader input expectations/semantics.
- **Integration role**: Input assembler contract between raw buffer memory and shader-readable attributes.
- **Risks / gotchas**: Format support is broader on paper than in some drivers; positional/color minimum component-count constraints; mismatch between `instance_divisor` and draw instancing usage causes subtle attribute stepping bugs.
- **Study notes**: The default-component padding rule is key for correctness when attributes are not vec4-sized; verify format compatibility and semantic expectations per attribute type.

