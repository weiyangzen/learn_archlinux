# Research: sources/graphics/mesa/src/broadcom/vulkan/v3dvx_meta_common.c

Source group: `group-020832-96aca76f9865`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_meta_common.c`

**Purpose**
- Implements Vulkan “meta” GPU-side operations for Broadcom V3D via RCL/CL packet emission: image/buffer copy, resolve, clear, fill, and TFU copy setup.
- Provides shared helpers for tile-list prologue/frame setup and per-layer/per-tile-list emission.

**Important symbols/config**
- `emit_rcl_prologue`, `emit_frame_setup`, `emit_supertile_coordinates`: common render control list scaffolding.
- `emit_image_load` / `emit_image_store`: central load/store path with tiling, swizzle, channel reverse, MSAA decimate handling.
- `choose_tlb_format`: key compatibility logic for depth/stencil <-> buffer copies (notably `D24_UNORM_S8_UINT` handling).
- `v3dX(meta_emit_*_rcl)` family: high-level entry points used by meta ops.
- `v3dX(meta_emit_tfu_job)`: builds `drm_v3d_submit_tfu` with V3D-version-specific field packing.
- `framebuffer_size_for_pixel_count`: chunks large buffer ops into legal tile-frame dimensions.

**Dependencies**
- Device/job/image/buffer structs from `v3dv_*` headers.
- Packet macros and hardware enums (`cl_emit`, `V3D_*`, `V3DX(...)`).
- Vulkan format helpers (`vk_format_*`) and v3dv format tables/swizzle helpers.

**Integration role**
- Core backend for Vulkan commands like copy/clear/fill at command-buffer recording time, producing executable GPU command lists and TFU jobs.

**Risks**
- Many version gates (`V3D_VERSION==42` vs `>=71`) and subtle packet-field differences.
- Depth/stencil buffer-copy path is fragile (format reinterpretation + restoration of untouched aspect).
- Correctness depends on exact swizzle/reverse ordering assumptions noted in comments.
- OOM/CL-space checks exist but call-site propagation quality is critical.

**Study notes**
- Trace one path end-to-end (`meta_emit_copy_buffer_to_image_rcl`) to understand indirect tile list pattern.
- Cross-check `choose_tlb_format` with Vulkan buffer-image layout rules for D24/S8.
- Compare TFU packing branches against hardware XML/docs per generation.

---

## `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_pipeline.c`

**Purpose**
- Packs graphics pipeline fixed-function and shader-state records into prepacked hardware packets for V3D.

**Important symbols/config**
- `blend_factor`, `pack_blend`: maps Vulkan blend state to V3D blend config, tracks `needs_color_constants`, detects unsupported dual-source blending -> software fallback.
- `pack_cfg_bits`: rasterization/multisample/global config (`line_rasterization`, provoking vertex, blend enable, z-clip/clamp on v71+).
- `pack_stencil_cfg` + `pack_single_stencil_cfg`: handles front/back split and dynamic stencil-state constraints.
- `pack_shader_state_record`: heavy packet prepack from compiled shader prog data (threads, VPM sizes, per-sample shading, early-z flags), with v71 draw-index variant handling.
- `pipeline_pack_compile_state`: vertex bindings/attributes to hardware attribute records via `driver_location_map`.
- `create_default_attribute_values`: v42-only default attribute BO generation, int-vs-float W component behavior.

**Dependencies**
- Vulkan pipeline state structs (`vk_graphics_pipeline_state`, multisample/raster/stencil/blend structs).
- Compiler prog-data (`v3d_*_prog_data`) and V3D packet packing macros.
- Format descriptors (`vk_format_description`, util format channel metadata).

**Integration role**
- Called during pipeline creation/compilation to produce command-buffer-emittable prepacked state and related resources (default attribute BO).

**Risks**
- Dual-source blending unsupported in HW; fallback path must remain complete.
- Dynamic stencil states influence packet strategy; stale assumptions can break front/back correctness.
- Revision-specific shader-state packet mismatch (7.1 draw-index variant) is high-risk if device detection drifts.
- Attribute type mapping aborts on unsupported format definitions.

**Study notes**
- Map pipeline fields to where command buffer emits them (`cmd_buffer_emit_*` functions in other units).
- Validate how `pipeline->blend.use_software` is consumed in draw emission.
- Review `driver_location_map` lifecycle to ensure attribute packing matches cached shader variants.

---

## `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_private.h`

**Purpose**
- Version-dispatch private prototype hub: declares `v3dX(...)` per-generation interfaces shared across v3dv modules.

**Important symbols/config**
- Build guard enforces include path (`#ifndef V3DV_VERSION_DISPATCH_H` error).
- Declares cross-module contracts for:
  - command buffer emission (`cmd_buffer_emit_*`, draw paths),
  - meta ops (`meta_emit_*`, `meta_copy_buffer`, `meta_fill_buffer`, `meta_framebuffer_init`),
  - pipeline packing (`pipeline_pack_state`, `pipeline_pack_compile_state`),
  - format/image/sampler helpers,
  - queue noop job emission.

**Dependencies**
- Implicitly depends on all referenced struct/type declarations from v3dv and Vulkan headers in includers.
- Tied to version-dispatch machinery (`v3dv_version_dispatch.h` and `v3dX` macro expansion).

**Integration role**
- Central ABI-like internal contract between per-version implementations (`v3dvx_*.c`) and common call sites.

**Risks**
- Prototype drift vs implementation signatures can silently break dispatch correctness.
- Because this is the shared boundary, missing additions here can cause link/build gaps when adding new versioned functionality.

**Study notes**
- Treat as index for navigating renderer architecture: each function group points to subsystem ownership.
- When auditing behavior differences, start from these signatures then inspect v42/v71 implementations.

---

## `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_queue.c`

**Purpose**
- Implements a minimal no-op GPU job emitter (`v3dX(job_emit_noop)`) used by queue/submission flow.

**Important symbols/config**
- Creates a 1x1 frame via `v3dv_job_start_frame`, emits binning flush, allocates tile state.
- Emits full RCL boilerplate (render mode config, ZS clear values, tile list init, supertile cfg).
- Builds a tiny indirect tile list that performs `STORE_TILE_BUFFER_GENERAL` with `buffer_to_store = NONE`.
- Version-specific RT config packet differences (`TILE_RENDERING_MODE_CFG_COLOR` vs `...RENDER_TARGET_PART1`).

**Dependencies**
- Job/CL helpers from command buffer subsystem.
- V3D packet macros and compile-time version branching.

**Integration role**
- Safety/utility path to submit a valid GPU job that does essentially no rendering work; useful for synchronization or queue mechanics needing a job envelope.

**Risks**
- Must remain strictly valid packet sequencing across hardware versions despite doing no useful work.
- Hardcoded tile/log2 parameters assume legal minimal configuration; regressions here can cause submission failures.

**Study notes**
- Good reference for minimum viable CL/RCL structure on this driver.
- Compare with meta prologue logic in `v3dvx_meta_common.c` for shared sequencing expectations.

