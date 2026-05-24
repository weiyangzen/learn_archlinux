# Research: sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_format_table.h

Source group: `group-021153-a9226c5ee2b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_format_table.c`

- **Purpose**: Central per-format mapping layer for V3D Gallium, translating `pipe_format` to V3D render-target format, texture format, swizzle, and return metadata; also exposes TFU format support and internal tile-buffer type/BPP derivation.
- **Important symbols/config**:
  - `format_table[]` of `struct v3d_format`, populated via `FORMAT(...)` macro.
  - Swizzle macros (`SWIZ_XYZW`, `SWIZ_000X`, etc.) encode channel reinterpretation for legacy/L/A/I and BGRA-like formats.
  - `v3dX(get_format_desc)` is bounds/presence-checked lookup.
  - `v3dX(get_internal_type_bpp_for_output_format)` maps `Output_Image_Format -> Internal_Type/Internal_BPP`, including special handling for sRGB and alpha-test-sensitive 16F paths.
  - `v3dX(tfu_supports_tex_format)` is an allowlist with mipmap restrictions (`R32F/RG32F/RGBA32F/RGB9_E5` only when `!for_mipmap`).
- **Dependencies**: `u_format` helpers, V3D packet enums/macros from `v3dx_pack`, device/context headers (`v3d_context.h`, format table headers).
- **Integration role**: Used by state setup, RCL emission, texture/sampler setup, and TFU submission to keep HW packet encoding consistent with Gallium-visible formats.
- **Risks**:
  - Silent capability skew if table entries or `present` bits diverge from real HW support.
  - Fallback default in internal type/BPP function may mask unsupported formats until late failures.
  - Swizzle mistakes can produce subtle channel corruption.
- **Study notes**: Track all callers of `v3d_get_tex_format`, `v3d_get_rt_format`, and `v3d_format_get_internal_type_and_bpp` together; this file is the authoritative format contract boundary.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_format_table.h`

- **Purpose**: Versioned public interface for format translation and TFU support checks.
- **Important symbols/config**:
  - `v3d_get_tex_format(...)`
  - `v3d_get_rt_format(...)`
  - `v3dX(tfu_supports_tex_format)(..., bool for_mipmap)`
  - `v3dX(get_internal_type_bpp_for_output_format)(...)`
- **Dependencies**: `v3d_macros.h` (`V3DX(...)`/`v3dX(...)` indirection), `v3dx_pack.h` enums, `v3d_device_info`, `pipe_format`.
- **Integration role**: Shared declaration point used by state/RCL/TFU code paths; keeps cross-file linkage stable across V3D generations.
- **Risks**: Signature drift between versioned implementations and header can break compile-time linkage in one generation only.
- **Study notes**: Read alongside `v3d_format_table.h` to distinguish generic helpers vs. version-specialized entry points.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_job.c`

- **Purpose**: Version-specific job command-list tail and tile-binning-mode rewrites before kernel submission.
- **Important symbols/config**:
  - `v3dX(bcl_epilogue)`: emits TF counter writeback, TF disable packet, and final `FLUSH`.
  - `v3dX(job_emit_enable_double_buffer)`: rewrites previously emitted `TILE_BINNING_MODE_CFG` with final dimensions/mode flags.
  - Conditional fields under `#if V3D_VERSION == 42` vs `>= 71` (RT count/MSAA/double-buffer/internal BPP vs tile log2 dimensions).
- **Dependencies**: CL emit/pack helpers, `v3d_job` state fields (`tf_enabled`, `needs_primitives_generated`, tile/binning pointers), `v3d_resource`.
- **Integration role**: Finalizes BCL behavior that upstream draw/state code depends on (transform feedback correctness and binning-mode consistency).
- **Risks**:
  - Rewriting wrong packet pointer (`bcl_tile_binning_mode_ptr`) corrupts command list.
  - TF disable ordering bugs can trigger frame-to-frame TF state leakage (explicit workaround comment indicates known HW sensitivity).
- **Study notes**: Compare with non-versioned job submission flow to see where `bcl_epilogue` is invoked relative to kernel ioctl.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_rcl.c`

- **Purpose**: Builds Render Control List (RCL): tile load/store behavior, render target configuration, clear behavior, per-layer render traversal, and supertile scheduling.
- **Important symbols/config**:
  - Surface helpers: `v3d_surface_get_tiling`, `v3d_surface_get_height_in_ub_or_stride`.
  - Load/store emitters: `load_general`, `store_general`, `v3d_rcl_emit_loads`, `v3d_rcl_emit_stores`.
  - Render target setup: `v3d_setup_render_target` (`v42` vs `v71` signatures).
  - Type/clamp mapping: `v3dX(clamp_for_format_and_type)` differs significantly between generations.
  - Layer/tile flow: `emit_render_layer`, `v3dX(emit_rcl)`.
  - Workarounds/errata hooks: comments for `GFXH-1461`, `GFXH-1689`, `GFXH-1742`.
- **Dependencies**: Format helpers (`v3dx_format_table.h`, `u_format`), tiling/math (`v3d_tiling.h`, `v3d_util.h`), CL packet APIs, job fields (scissor, clear/load/store masks, MSAA/double-buffer, tile descriptors).
- **Integration role**: Core bridge from Gallium framebuffer/draw state to hardware tile renderer behavior; correctness here determines resolves, clears, and depth/stencil persistence.
- **Risks**:
  - Miscomputed tiling stride/pad for UIF/raster can cause memory corruption.
  - Conditional clear/store logic is complex; mask bugs can drop attachments or over-store.
  - Version-specific packet differences (`CLEAR_TILE_BUFFERS` vs `CLEAR_RENDER_TARGETS`, RT part packets) are high regression risk.
- **Study notes**: Follow `job->load/store/clear_tlb/blit_tlb/early_zs_clear` lifecycle across draw and flush code to reason about load/store packet emission.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_state.c`

- **Purpose**: Implements Gallium `pipe_context` state object creation/binding/update for V3D (blend/rasterizer/ZSA/vertex/sampler/view/SSBO/images/streamout/framebuffer).
- **Important symbols/config**:
  - Dirty tracking via `v3d->dirty` flags across all setters.
  - CSO creators: `v3d_create_*_state` for blend/rasterizer/ZSA/vertex/sampler.
  - EZ/depth interaction in `v3d_create_depth_stencil_alpha_state` (`so->ez_state` decisions).
  - Sampler encoding path: `v3d_upload_sampler_state_variant` + border-color variant machinery.
  - Texture shader state construction: `v3d_setup_texture_shader_state(_from_buffer)` and `v3dX(create_texture_shader_state_bo)`.
  - Sampler view format/swizzle/sampler-variant logic in `v3d_create_sampler_view`.
  - `v3dX(state_init)` wires all function pointers into Gallium context.
- **Dependencies**: Gallium utility helpers (`u_format`, `u_upload_mgr`, `u_helpers`, buffer/framebuffer utilities), V3D compiler/tiling utilities, format table APIs, CL packet packers.
- **Integration role**: Main front-door translating API state mutations into driver-internal objects consumed later by draw/RCL/BCL emission.
- **Risks**:
  - Border-color variant and format-clamp logic is dense and format-class dependent; easy to introduce conversion bugs.
  - Shadow texture path for non-tiled sampling affects correctness/perf and synchronization assumptions.
  - Multiple version gates (`V3D_VERSION == 42` vs `>=71`) create split behavior that can drift.
- **Study notes**: For debugging render mismatches, inspect in order: sampler view swizzle/variant, texture shader state format, then RT internal type/BPP path in RCL.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_tfu.c`

- **Purpose**: Submits TFU (Texture Formatting Unit) jobs for blit/mipmap-like copy/formatting operations when constraints permit.
- **Important symbols/config**:
  - Entry point `v3dX(tfu)(...)`.
  - Strict preconditions: same format/sample count, both resources `PIPE_TEXTURE_2D`, and additional tiling constraints (v42 raster dst rejection).
  - Format rewrite for non-mipmap blits based on `cpp` to TFU-compatible surrogate formats.
  - Capability gate via `v3dX(tfu_supports_tex_format)(tex_format, for_mipmap)`.
  - Version-specific TFU register packing: `V3D33_*` fields vs `V3D71_*` fields.
- **Dependencies**: resource slicing/tiling metadata, format translation helpers, job flush helpers, DRM ioctl (`DRM_IOCTL_V3D_SUBMIT_TFU`), syncobj handling.
- **Integration role**: Fast path offloading copy/mipmap work from shader-based blits when hardware TFU supports the requested data layout/format.
- **Risks**:
  - Incorrect tiling/stride encoding in TFU config can corrupt destination layout.
  - Non-mipmap format rewrite assumes byte-size equivalence only; misuse outside exact copy semantics would be unsafe.
  - Sync/flush ordering is critical: relies on explicit flushes before submit and syncobj chaining.
- **Study notes**: Validate failures by checking early-return conditions first, then `tfu_supports_tex_format`, then ioctl error path/logging.

