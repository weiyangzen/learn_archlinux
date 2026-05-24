# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_mark_divergent_texture_non_uniform.c

Source group: `group-021127-0896afdbbae1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_clamp_shadow_comparison_value.c`
- **Purpose:** NIR texture pass that enforces OpenGL depth-compare clamping (`[0,1]`) for shadow samplers when hardware promotion (TC-compatible HTILE) would otherwise skip it on GFX8/9.
- **Important symbols/config:** `clamp_shadow_comparison_value`, `si_nir_clamp_shadow_comparison_value`; checks `tex->is_shadow`, skips `nir_texop_lod`; reads `nir_tex_src_sampler_handle` and `nir_tex_src_comparator`.
- **Key behavior:** Extracts a flag from sampler descriptor (`channel 3`, bit 29), clamps comparator via `nir_fsat`, conditionally applies with `nir_bcsel`.
- **Dependencies:** `si_shader_internal.h`, `nir_builder.h`, `nir_shader_tex_pass`.
- **Integration role:** Late safety correction for shadow compare semantics after descriptor lowering; targeted hardware workaround path.
- **Risks/study notes:** Relies on descriptor layout bit semantics and prior lowering (“must have been lowered to descriptor” assert). Any descriptor format/key change can silently break correctness.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_kill_outputs.c`
- **Purpose:** Removes or trims shader output stores based on shader key optimization flags (varyings, sysvals, streamout).
- **Important symbols/config:** `si_nir_kill_outputs`; key flags in `key->ge.opt`/`key->ge.mono` (`kill_outputs`, `kill_pointsize`, `kill_layer`, `kill_clip_distances`, `remove_streamout`).
- **Key behavior:** Frees `nir->xfb_info` when streamout removed, drops or rewrites `store_output`/mesh output intrinsics, clears xfb metadata per-instruction, handles special slots (`PSIZ`, `CLIP_*`, `LAYER`).
- **Dependencies:** NIR intrinsic helpers (`nir_remove_varying`, `nir_remove_sysval_output`, `nir_instr_xfb_write_mask`), `si_shader_io_get_unique_index`.
- **Integration role:** Runs in preprocess to reduce exports/interpolators and align output interface with pipeline state.
- **Risks/study notes:** Assumes scalar IO and constant zero offset. Wrong key bits or slot classification can remove required outputs and cause rendering/state-query regressions.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_lower_abi.c`
- **Purpose:** Core ABI-lowering pass mapping AMD/NIR intrinsics to concrete SGPR arguments, descriptors, ring pointers, and immediate/key-derived values.
- **Important symbols/config:** `lower_abi_state`, `GET_FIELD_NIR`, `si_nir_load_addr32_arg`, `si_nir_load_internal_binding`, `lower_intrinsic`, `si_nir_lower_abi`.
- **Key behavior:** Builds descriptors for ESGS/GSVS/tess/task/mesh rings; lowers many custom intrinsics (culling/query/sample positions/clip planes/xfb/ring loads/etc.); emits atomics to query buffers; rewrites uses then removes intrinsic instructions.
- **Dependencies:** `ac_nir`, `si_pipe.h`, `si_state.h`, `si_query.h`, shader key/state bitfields from `si_shader.h`.
- **Integration role:** Late compiler stage before generic intrinsic-to-args lowering; central bridge from high-level NIR intrinsics to hardware ABI contract.
- **Risks/study notes:** Highest coupling point to argument packing, key encoding, and generation-specific descriptor fields. Stage-conditional logic is broad; regressions are often cross-stage and hardware-specific.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_lower_color_flatshade_twoside.c`
- **Purpose:** Lowers PS color input loading for flat shading and two-sided color selection according to prolog/optimization key flags.
- **Important symbols/config:** `lower_flatshade_twoside`, `load_input`, `lower_color_state`; key fields `flatshade_colors`, `color_two_side`, `force_front_face_input`.
- **Key behavior:** Converts smooth input loads to flat where needed; rewrites COL0/COL1 to BFC0/BFC1 when front face known false; emits `bcsel(load_front_face, front, back)` when dynamic.
- **Dependencies:** NIR intrinsic pass and IO semantics updates.
- **Integration role:** Fragment-stage preprocess that aligns user shader IO behavior with prolog state and can reduce required inputs.
- **Risks/study notes:** Must keep `nir->info.inputs_read` and `nir->num_inputs` consistent with rewritten semantics; mismatch can break interpolation VGPR layout.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_lower_intrinsics_early.c`
- **Purpose:** Early simplification of sparse residency helper intrinsics.
- **Important symbols/config:** `lower_intrinsic_instr`, `si_nir_lower_intrinsics_early`.
- **Key behavior:** Rewrites `is_sparse_texels_resident(code)` to `code == 0`; rewrites `sparse_residency_code_and` to bitwise OR.
- **Dependencies:** Generic `nir_shader_lower_instructions`.
- **Integration role:** Tiny canonicalization pass in preprocess, reducing backend special cases.
- **Risks/study notes:** Semantics are simple but correctness depends on AMD sparse code convention (`0 == resident`).

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_lower_polygon_stipple.c`
- **Purpose:** Implements polygon stipple test in shader via discard.
- **Important symbols/config:** `si_nir_lower_polygon_stipple`, `nir_load_polygon_stipple_buffer_amd`, `nir_load_pixel_coord`.
- **Key behavior:** Loads 32x32 stipple pattern row from buffer, extracts bit at `(x,y) mod 32`, discards when bit is zero.
- **Dependencies:** ABI intrinsic supplying stipple buffer descriptor, buffer load intrinsic.
- **Integration role:** PS prolog-related state emulation path for legacy GL behavior.
- **Risks/study notes:** Assumes fixed-point pixel coord and row packing (32-bit rows); coordinate convention changes would alter pattern phase.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_lower_resource.c`
- **Purpose:** Converts resource accesses from indices/derefs to explicit descriptors for UBO/SSBO/images/samplers/tex instructions.
- **Important symbols/config:** `lower_resource_state`, `load_ubo_desc`, `load_ssbo_desc`, `load_deref_image_desc`, `load_sampler_desc`, `lower_resource_intrinsic`, `lower_resource_tex`.
- **Key behavior:** Fast paths for user-SGPR descriptors; clamps dynamic indices; rewrites image/sampler deref and bindless forms; adjusts descriptor fields (DCC fixups, TG4 trunc coord fix).
- **Dependencies:** `ac_nir`, SI descriptor slot constants, NIR tex/intrinsic rewrite utilities.
- **Integration role:** Major late-lowering step that standardizes resource representation before backend codegen and ABI lowering.
- **Risks/study notes:** Descriptor slot math and index inversion are brittle; non-uniform handling split between NIR/LLVM paths requires careful backend coordination.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_lower_vs_inputs.c`
- **Purpose:** Replaces VS `load_input` with explicit vertex-fetch or blit-SGPR reconstruction logic.
- **Important symbols/config:** `lower_vs_inputs_state`, `get_vertex_index`, `opencoded_load_format`, `load_vs_input_from_vertex_buffer`, `si_nir_lower_vs_inputs`.
- **Key behavior:** Computes per-attribute vertex/instance index from key divisors; supports fetched divisors via constbuf; implements complex format fixups (10_10_10_2, R11G11B10F, norm/scaled/int conversions, reverse channels).
- **Dependencies:** `ac_nir`, shader key `vs_fix_fetch`/`vs_fetch_opencode`, vertex buffer descriptors via SGPR/SMEM.
- **Integration role:** Vertex-stage specialization for robust, key-driven fetch semantics across hardware quirks and format corner cases.
- **Risks/study notes:** High complexity and many format-dependent branches; subtle precision/sign-extension/alignment bugs here directly corrupt vertex attributes.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_mark_divergent_texture_non_uniform.c`
- **Purpose:** Marks texture/sampler sources as non-uniform when divergence analysis says their indices diverge.
- **Important symbols/config:** `si_nir_mark_divergent_texture_non_uniform`, `tex->texture_non_uniform`, `tex->sampler_non_uniform`.
- **Key behavior:** Requires divergence metadata, scans tex sources, sets non-uniform flags, invalidates divergence metadata when destination divergence could change.
- **Dependencies:** NIR divergence analysis metadata and tex source classification.
- **Integration role:** Enables later waterfall/non-uniform lowering paths to preserve correctness for GLSL-origin texture indexing edge cases.
- **Risks/study notes:** Conservative but necessary; missing divergence marking can produce incorrect sampling under draw merging/reordering scenarios.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_mediump.c`
- **Purpose:** Controls when to lower mediump IO to 16-bit and clears mediump IO flags.
- **Important symbols/config:** `si_nir_can_lower_mediump_io`, `si_nir_lower_mediump_io`, `si_nir_lower_mediump_io_default`, `si_nir_lower_mediump_io_option`.
- **Key behavior:** Applies policy by stage adjacency and XFB presence; lowers selected varying ranges (`PNTC`, `VAR0..VAR31`); refreshes XFB info if needed.
- **Dependencies:** `nir_lower_mediump_io`, `nir_gather_xfb_info_from_intrinsics`.
- **Integration role:** Precision/perf tuning gate with correctness guardrails (notably VS input 16-bit LLVM issue).
- **Risks/study notes:** Policy is intentionally restrictive; expanding it without backend validation can trigger compile failures or interface mismatches.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_nir_optim.c`
- **Purpose:** Specialized analysis/transform to test whether FS output becomes constant if a specific texture sample is replaced by a constant.
- **Important symbols/config:** `si_nir_is_output_const_if_tex_is_const`, `check_instr_depends_on_tex`, `replace_tex_by_imm`, `get_output_as_const_value`.
- **Key behavior:** Confirms single-output/single-texture dependency, replaces matching tex op with immediate vec4, runs mini optimization loop, checks if final store_output is constant.
- **Dependencies:** NIR worklist/set traversal, standard opt passes, texture-unit detection through deref binding.
- **Integration role:** Driver-side heuristic/utility for specialization opportunities (not general pipeline lowering).
- **Risks/study notes:** Conservative dependency analysis (ALU/const/tex only) may miss opportunities; assumes texture unit can be identified from deref binding.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader.c`
- **Purpose:** Main radeonsi shader compilation pipeline orchestration: NIR acquisition, preprocess/postprocess passes, linking context, backend compile invocation, variant/part management, and final resource/config computation.
- **Important symbols/config:** `si_compile_shader`, `si_create_shader_variant`, `si_preprocess_nir`, `si_postprocess_nir`, `si_lower_ngg`, `si_assign_param_offsets`, `si_get_ps_prolog_key/epilog_key`, `si_get_shader_part`.
- **Key behavior:** Runs stage- and key-dependent NIR passes; handles merged stages and monolithic/non-monolithic paths; computes export mappings and hardware register-facing metadata; compiles GS copy shader; validates limits.
- **Dependencies:** Broad: `ac_nir`, NIR pass ecosystem, ACO/LLVM backends, shader key schema, screen/compiler info, shader binary upload.
- **Integration role:** Central control plane for shader lifecycle in radeonsi GFX path.
- **Risks/study notes:** Ordering-sensitive pass pipeline with many hardware/key conditionals; small sequencing changes can break ABI assumptions or cross-stage interfaces.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader.h`
- **Purpose:** Core shader architecture header defining shader model, keys, ABI-related enums/bitfields, structures, and public helper APIs.
- **Important symbols/config:** `si_shader`, `si_shader_selector`, `si_shader_key` (`ge`/`ps`), `si_ps_prolog_bits`, `si_ps_epilog_bits`, SGPR/param enums, `GS_STATE_*`/`VS_STATE_*` bitfields, `si_vs_fix_fetch`.
- **Key behavior:** Encodes compile-time/runtime state contracts (key packing), IO unique slot mapping, and inline helpers (`si_get_main_shader_part`, `si_shader_culling_enabled`, `si_shader_uses_aco`).
- **Dependencies:** Shared across radeonsi shader compilation units; ties to PM4/config structures and Mesa shader info.
- **Integration role:** Contract boundary for almost all shader compilation decisions and stage linkage.
- **Risks/study notes:** Bitfield/layout compatibility is critical; any change must be synchronized with all producers/consumers (key generation, ABI lowering, backends).

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_aco.c`
- **Purpose:** ACO backend bridge: prepares compile options/info, invokes ACO compile for full shaders and PS parts, and builds radeonsi binary artifacts.
- **Important symbols/config:** `si_aco_compile_shader`, `si_fill_aco_options`, `si_fill_aco_shader_info`, `si_aco_build_shader_binary`, `si_aco_resolve_symbols`, `si_aco_build_shader_part`.
- **Key behavior:** Maps radeonsi stage/key context into `aco_shader_info`; handles merged-stage metadata, LDS/workgroup/wave settings; packages code/disasm/symbols; resolves runtime symbols (scratch addr, const-data addr).
- **Dependencies:** `aco_interface.h`, `ac_hw_stage`, shader args and stage helpers from radeonsi core.
- **Integration role:** Execution backend path when `use_aco` is selected, including prolog/epilog generation for PS.
- **Risks/study notes:** Correctness depends on exact parity between NIR lowering expectations and ACO ABI interpretation; symbol patching errors can cause runtime faults.

