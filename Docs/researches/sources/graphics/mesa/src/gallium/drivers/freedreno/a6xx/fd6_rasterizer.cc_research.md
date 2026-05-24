# Research: sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_rasterizer.cc

Source group: `group-021043-b1ab44a36594`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_gmem.cc`
- **Purpose:** Core GMEM/sysmem render-path orchestration for a6xx+ (tile init/prep/render/store/fini), including binning, LRZ, clears, restores, resolves, and per-tile command emission.
- **Important symbols/config:** `emit_mrt`, `emit_zs`, `emit_lrz`, `emit_lrz_clears`, `use_hw_binning`, `patch_fb_read_gmem/sysmem`, `update_render_cntl`, `update_vsc_pipe`, `emit_binning_pass`, `emit_subpass_clears`, `fd6_emit_tile_*`, `fd6_emit_sysmem_*`, `fd6_build_preemption_preamble`.
- **Dependencies:** Heavy coupling to `fd6_emit`, `fd6_blitter`, `fd6_resource`, `fd6_program`, `fd6_zsa`, ringbuffer/packet helpers (`fd_cs`, `fd_crb`, `fd_pkt*`), and GPU event/flush machinery.
- **Integration role:** Central render backend control plane; connects framebuffer state, subpass metadata, VSC state, LRZ buffers, and command stream patching into executable GPU work.
- **Risks:** Chip-conditional paths (`A6XX/A7XX/A8XX`) are extensive; ordering-sensitive cache flush/event sequences can cause corruption/hangs; fb-read descriptor patching and VSC overflow resizing are correctness-critical.
- **Study notes:** Trace the lifecycle in call order (`tile_init -> tile_prep -> tile_renderprep -> tile -> tile_gmem2mem -> tile_fini`) and compare with sysmem path to understand divergence points.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_gmem.h`
- **Purpose:** Public interface for GMEM module init and preemption preamble builder.
- **Important symbols/config:** `fd6_build_preemption_preamble`, `fd6_gmem_init`.
- **Dependencies:** `fd_context`, `pipe_context`, chip template instantiation.
- **Integration role:** Entry points consumed by context/screen initialization and preemption setup.
- **Risks:** Minimal; correctness depends on matching template instantiations with chip generation.
- **Study notes:** Read together with `fd6_gmem.cc` end-of-file function pointer wiring.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_image.cc`
- **Purpose:** SSBO/image descriptor construction and bindless descriptor-set management for graphics and compute.
- **Important symbols/config:** `fd6_ssbo_descriptor`, `fd6_image_descriptor`, `descriptor_set`, `validate_*_descriptor`, `fd6_build_bindless_state`, `fd6_set_shader_buffers`, `fd6_set_shader_images`.
- **Dependencies:** `fdl6_view_init`, `fdl6_buffer_view_init`, resource seqno/format validation (`fd6_validate_format`), IR3 bindless offsets/constants.
- **Integration role:** Builds BO-backed descriptor tables and emits bindless base + `CP_LOAD_STATE6*` programming; also appends fb-read patch slots for GMEM/sysmem-specific late patching.
- **Risks:** Descriptor invalidation must track resource rebinding/demotion exactly; coherent/volatile image access forces UBWC demotion and can impact performance/correctness.
- **Study notes:** Focus on seqno-based descriptor reuse and `append_fb_read` behavior, since it crosses into GMEM patching logic.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_image.h`
- **Purpose:** Declarations for bindless state emission and image subsystem init.
- **Important symbols/config:** `fd6_build_bindless_state`, `fd6_image_init`.
- **Dependencies:** `fd_context`, shader stage types.
- **Integration role:** Hook surface for draw/compute emission paths.
- **Risks:** Low; API shape is straightforward.
- **Study notes:** `assert_dt` on bindless builder indicates driver-thread ownership assumptions.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_program.cc`
- **Purpose:** Program pipeline assembly: shader register emission, stage linkage, VPC/PC/SP config, interpolation state, streamout setup, and cached program state object creation.
- **Important symbols/config:** `fd6_emit_shader`, `setup_stateobj`, `emit_vpc`, `emit_fs_inputs/outputs`, `setup_stream_out`, `setup_config_stateobj`, `fd6_program_create/destroy`, `fd6_program_interp_state`.
- **Dependencies:** IR3 variants/linker/cache, screen private-memory allocator, chip packet/register pack macros, tess constants in `FD6_TESS`.
- **Integration role:** Produces prebuilt binning/draw state objects and metadata (`mrt_components`, `lrz_mask`, driver-param counts) used by draw-time emit code.
- **Risks:** Many hardware quirks/workarounds (GS adjacency, dummy outputs, per-chip preload rules); mismatch between binning vs draw variants can break streamout or varying mapping.
- **Study notes:** Start from `fd6_program_create` and track how `program_builder` differs between binning and draw passes.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_program.h`
- **Purpose:** Program state struct and helpers for last-stage selection and constant-loading policy.
- **Important symbols/config:** `fd6_program_state`, `fd6_last_shader`, `fd6_load_shader_consts_via_preamble`, `fd6_load_inline_uniforms_via_preamble_ldgk`.
- **Dependencies:** IR3 shader/cache, `fd6_lrz_state`.
- **Integration role:** Shared contract between program creation and draw emission.
- **Risks:** `lrz_mask` semantics are subtle and propagate to depth behavior.
- **Study notes:** Fields `num_driver_params`, `num_ubo_driver_params`, and `user_consts_cmdstream_size` are important for constant emission budgeting.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_query.cc`
- **Purpose:** Query provider implementations (occlusion, timestamps, pipeline stats, primitives emitted/overflow, perf counters) via accumulator-query framework.
- **Important symbols/config:** provider structs (`occlusion_*`, `time_elapsed`, `timestamp*`, `pipeline_statistics_single`, `primitives_emitted`, `so_overflow_*`, `perfcntr`), sample structs, `fd6_query_context_init`.
- **Dependencies:** `freedreno_query_acc`, command processor memory ops/events (`CP_REG_TO_MEM`, `CP_MEM_TO_MEM`, `CP_COND_WRITE5`, `CP_EVENT_WRITE7`), batch/query coordination.
- **Integration role:** Plugs into Gallium query API and batch lifecycle; records/copies results in GPU memory and CPU-readback formats.
- **Risks:** Alignment and packet ordering requirements are strict; active-query reference counting for shared counters is easy to mis-handle; result-resource conversions (boolean normalization) are fragile.
- **Study notes:** Compare old path vs `has_event_write_sample_count` path for occlusion/timestamp behavior differences.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_query.h`
- **Purpose:** Query-context init declaration.
- **Important symbols/config:** `fd6_query_context_init`.
- **Dependencies:** `pipe_context`.
- **Integration role:** Called during context setup to register providers.
- **Risks:** Low.
- **Study notes:** Implementation is entirely in `fd6_query.cc`.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_rasterizer.cc`
- **Purpose:** Build rasterizer state objects from Gallium rasterizer CSO, including primitive restart varianting.
- **Important symbols/config:** `__fd6_setup_rasterizer_stateobj`, `fd6_rasterizer_state_create/delete`.
- **Dependencies:** `fd6_pack` register encoders, screen feature flags (`tess_use_shared`, `has_legacy_pipeline_shading_rate`).
- **Integration role:** Converts API raster state into prebuilt register streams reused at draw time.
- **Risks:** Depth-clamp/Z-clamp behavior differs by chip generation; primitive restart must stay consistent with draw packet mode.
- **Study notes:** A7xx path emits many viewport Z-clamp regs proactively when depth clamp is disabled.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_rasterizer.h`
- **Purpose:** Rasterizer state object layout and lazy stateobj retrieval helper.
- **Important symbols/config:** `fd6_rasterizer_stateobj`, `fd6_rasterizer_state`.
- **Dependencies:** `fd_context`, `pipe_rasterizer_state`.
- **Integration role:** Caches two variants (`primitive_restart` off/on) and lazily materializes command streams.
- **Risks:** Cache invalidation relies on lifetime of `pipe_rasterizer_state`.
- **Study notes:** Variant index is just one bit, simplifying call sites.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_resource.cc`
- **Purpose:** Resource layout/format policy for a6xx: UBWC eligibility, format compatibility checks, import-layout handling, LRZ buffer setup.
- **Important symbols/config:** `ok_ubwc_format`, `fd6_check_valid_format`, `fd6_validate_format`, `fd6_layout_resource`, `fd6_layout_resource_for_handle`, `fd6_is_format_supported`, `fd6_resource_screen_init`.
- **Dependencies:** `fdl6_layout_image`, DRM modifiers, screen property quirks (`has_z24uint_s8uint`, `broken_ds_ubwc_quirk`, etc.), UBWC compatibility table helpers.
- **Integration role:** Governs when resources stay compressed, get demoted to tiled/linear, and how imported BOs are interpreted.
- **Risks:** Wrong UBWC compatibility decisions can produce silent corruption; modifier import mismatch (stride/offset/layout) is high impact.
- **Study notes:** Distinguish “format validity for view/use” (`fd6_check_valid_format`) from “initial allocation layout choice” (`fd6_layout_resource`).

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_resource.h`
- **Purpose:** Format validation API and status enum for resource usage compatibility.
- **Important symbols/config:** `enum fd6_format_status`, `fd6_check_valid_format`, `fd6_validate_format`, `fd6_assert_valid_format`, `fd6_resource_screen_init`.
- **Dependencies:** `fd_resource`, `fd_context`.
- **Integration role:** Shared guardrails for texture/image/view creation and rebinding.
- **Risks:** Callers must invoke validation before descriptor emission.
- **Study notes:** `DEMOTE_TO_LINEAR` vs `DEMOTE_TO_TILED` drives different uncompress paths/perf cost.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_screen.cc`
- **Purpose:** a6xx screen-level setup: format support policy, primitive type mapping, GMEM policy bits, and subsystem init wiring.
- **Important symbols/config:** `fd6_screen_is_format_supported`, `valid_sample_count`, `fd6_screen_init`, `primtypes[]`.
- **Dependencies:** format helpers, resource init, emit init, IR3 screen init, chip property table.
- **Integration role:** Top-level capability gatekeeper and initializer for context creation and backend modules.
- **Risks:** Capability mismatches can expose unsupported formats/usages; sample-count and suboptimal-format logic affects API conformance.
- **Study notes:** `gmem_reason_mask` documents why GMEM path is forced in specific scenarios.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_screen.h`
- **Purpose:** Screen init declaration and chip-specialized tess buffer sizing constants.
- **Important symbols/config:** `fd6_screen_init`, `FD6_TESS<...>::FACTOR_SIZE/PARAM_SIZE/BO_SIZE`.
- **Dependencies:** `freedreno_screen`, chip-range templates.
- **Integration role:** Shared compile-time sizing used by program/tess setup.
- **Risks:** Wrong BO sizing would break tessellation command/state assumptions.
- **Study notes:** A8xx uses a different sizing model (“two draws”).

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_texture.cc`
- **Purpose:** Sampler/sampler-view creation, descriptor generation, border-color cache, texture state-object caching, and invalidation on resource relayout/rebind.
- **Important symbols/config:** `fd6_sampler_state_create`, `fd6_sampler_view_update`, `build_texture_state`, `fd6_texture_state`, `handle_invalidates`, `fd6_rebind_resource`, `fd6_texture_init/fini`.
- **Dependencies:** `fd6_resource` format validation/demotion, `fdl6_view_init`, hash tables + seqno id allocator, per-stage CP_LOAD_STATE programming.
- **Integration role:** Converts Gallium texture state into reusable GPU descriptor BOs/stateobj packets and maintains cross-resource coherency.
- **Risks:** Cache invalidation across contexts is delicate; stale descriptors after UBWC demotion/rebind would be catastrophic; border-color cache exhaustion is bounded but error-prone.
- **Study notes:** Key mechanism is tuple of sampler/view seqnos (`fd6_texture_key`) plus per-view resource seqno tracking for relayout invalidation.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_texture.h`
- **Purpose:** Texture/sampler data structures, cache key/state definitions, and helper for `tex2d_from_buf` layout.
- **Important symbols/config:** `fd6_bcolor_entry`, `fd6_sampler_stateobj`, `fd6_pipe_sampler_view`, `fd6_texture_key`, `fd6_texture_state`, `fd6_layout_tex2d_from_buf`.
- **Dependencies:** `fd6_context`, `fdl6_format_table`, Gallium texture types.
- **Integration role:** Shared ABI between texture-state creation, descriptor emission, and cache management.
- **Risks:** Packed border-color layout must match hardware expectations exactly.
- **Study notes:** `rsc_seqno` in views is the core stale-descriptor detector.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_vsc.cc`
- **Purpose:** Estimate VSC (visibility stream) draw/primitive buffer bit sizes per draw to pre-size buffers and reduce overflow.
- **Important symbols/config:** `fd6_vsc_update_sizes`, `number_size_bits`, `bitfield_size_bits`, `primitive_stream_size_bits`, `draw_stream_size_bits`.
- **Dependencies:** draw info (`pipe_draw_info`), primitive topology helpers, GMEM bin estimation.
- **Integration role:** Feeds `batch->draw_strm_bits`/`prim_strm_bits` consumed by GMEM binning setup (`update_vsc_pipe` sizing logic).
- **Risks:** Underestimation causes runtime VSC overflow/resubmission overhead; overestimation increases memory usage.
- **Study notes:** Encoding model follows documented freedreno visibility-stream format; final sentinel packet size is included once.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_vsc.h`
- **Purpose:** Declaration for VSC size update helper.
- **Important symbols/config:** `fd6_vsc_update_sizes`.
- **Dependencies:** `fd_batch`, draw structs.
- **Integration role:** Called from draw tracking before binning commands are emitted.
- **Risks:** Low in header; logic risk is in `.cc`.
- **Study notes:** Keep in sync with visibility-stream format assumptions.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_zsa.cc`
- **Purpose:** Depth/stencil/alpha state creation with LRZ behavior derivation and chip-specific depth bounds/depth-clamp handling.
- **Important symbols/config:** `update_lrz_stencil`, `fd6_zsa_state_create`, per-variant stateobj build (alpha on/off, depth-clamp on/off).
- **Dependencies:** Gallium ZSA state, fd6 pack macros, screen quirks (`depth_bounds_require_depth_test_quirk`).
- **Integration role:** Produces prebuilt RB/GRAS depth-stencil-alpha programming and LRZ policy bits consumed during draw emission.
- **Risks:** LRZ enable/write/test decisions are subtle; wrong handling of stencil side effects, alpha test, or ALWAYS/NOTEQUAL depth modes can cause correctness bugs.
- **Study notes:** The code explicitly models pipeline ordering constraints to decide when LRZ must be disabled or invalidated.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_zsa.h`
- **Purpose:** ZSA state object definition, LRZ-related flags, and variant selector helper.
- **Important symbols/config:** `fd6_zsa_stateobj`, `FD6_ZSA_NO_ALPHA`, `FD6_ZSA_DEPTH_CLAMP`, `fd6_zsa_state`.
- **Dependencies:** `fd6_context`, `fd6_lrz_state`, Gallium ZSA structs.
- **Integration role:** Provides draw-time lookup of correct prebuilt ZSA ringbuffer variant.
- **Risks:** `perf_warn_*` and LRZ flags must stay coherent with runtime emission logic.
- **Study notes:** Variant indexing is compact and used frequently in draw hot path.

