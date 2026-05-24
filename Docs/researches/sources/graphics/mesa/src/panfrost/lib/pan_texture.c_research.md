# Research: sources/graphics/mesa/src/panfrost/lib/pan_texture.c

Source group: `group-021738-e7509b9c3a2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_fb_nir.c`
- **Purpose:** Builds specialized NIR fragment shaders for framebuffer load/resolve paths (color, depth, stencil), including partial-tile border handling and MSAA copy/reduction behavior.
- **Important symbols/config:** `GENX(pan_fb_load_shader_key_fill)`, `GENX(pan_fb_resolve_shader_key_fill)`, `GENX(pan_get_fb_shader)`, `pan_fb_shader_key_target`, `PAN_FB_SHADER_*` ops, `PAN_FB_MSAA_COPY_*`; heavy `PAN_ARCH >= 6` bifurcation.
- **Dependencies:** `pan_fb.h`, `pan_blend.h`, `pan_desc.h`, `pan_image.h` (through view/sample queries), NIR builder/intrinsics (`nir_txf`, `nir_load_tile_pan`, blend descriptor loads).
- **Integration role:** Converts high-level load/resolve policies into shader keys, then emits per-target shader IR used by Panfrost fb preload/resolve flows; bridges tilebuffer, image loads, and per-sample logic.
- **Risks:** Many `assert/UNREACHABLE` paths; correctness sensitive for format compatibility, sample-count assumptions (power-of-two), and arch-specific behavior. Sample0-only optimization rewrites intrinsics and can regress if new intrinsics are added.
- **Study notes:** Trace `get_key_target()` first (policy reduction), then `build_load()/build_op()` (codegen), then color-only fast path in `pan_get_fb_shader()`.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_format.c`
- **Purpose:** Defines architecture-specific format capability tables: blendable formats and pipe-format→hardware format/bind mappings.
- **Important symbols/config:** `GENX(pan_blendable_formats)`, `GENX(pan_pipe_format)`, macros `BFMT/FMT/FMTC/FMT_YUV`; conditional branches for `PAN_ARCH` (v6 swizzles, v9 float formats, v14 YUV variants).
- **Dependencies:** `pan_format.h`, genxml enums/macros, `util/format/u_format.h`.
- **Integration role:** Core lookup data for texturing/render-target support, swizzle/order encoding, compression/interchange mappings used by texture/image/attachment setup.
- **Risks:** Table drift across architectures is easy; incorrect bind flags or swizzles can silently break format support. Large macro-generated tables are hard to review.
- **Study notes:** Treat as data-driven policy; compare with `pan_format.h` helper semantics and with `pan_texture.c` clump/surface emission expectations.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_format.h`
- **Purpose:** Public format/modifier utilities and format-table declarations shared across Panfrost lib.
- **Important symbols/config:** `PAN_SUPPORTED_MODIFIERS`, `drm_is_afbc/afrc`, `pan_format_get_plane_blocksize`, `pan_format_tib_size`, bind flags (`PAN_BIND_*`), table selectors (`pan_format_table`, `pan_blendable_format_table`), `MALI_PACK_FMT`.
- **Dependencies:** DRM fourcc modifier macros, Mesa util-format, genxml enums.
- **Integration role:** Central contracts for format capabilities, tiling/modifier checks, swizzle packing, and arch table access used by layout/mod/texture/framebuffer code.
- **Risks:** Modifier preference list is policy-critical; inline helpers bake assumptions (e.g., blendable UNORM/sRGB tilebuffer size=4 bytes). Any mismatch with actual hardware tables can cascade.
- **Study notes:** Keep `PAN_ARCH` split mental model: v6 swizzle encoding vs v7+ component-order encoding.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_image.h`
- **Purpose:** Defines image/image-view structures plus inline helpers for plane selection, validation, sampling/layer info, and modifier feasibility checks.
- **Important symbols/config:** `struct pan_image`, `struct pan_image_view`, `pan_image_view_check`, `pan_image_layout_init`, `pan_image_test_props`, `pan_image_test_modifier_with_format`, `pan_image_usage`.
- **Dependencies:** `pan_layout.h`, `pan_mod.h`, `pan_props.h`, `pan_format.h`, `kmod/pan_kmod.h`, util-format.
- **Integration role:** Core abstraction that binds format/modifier/layout metadata and per-view reinterpretation; used by texture emission, attachment setup, and resource creation.
- **Risks:** Inline assertions enforce strong invariants (plane format blocksize match, depth/stencil plane rules). `nr_samples` view override and plane indirection can be subtle.
- **Study notes:** Distinguish image properties (`props.nr_samples`) from view-side behavior (`iview->nr_samples` comments); follow plane helper usage in `pan_texture.c`.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_jc.h`
- **Purpose:** Job-chain assembly helpers for JM-era GPUs (<= v9), including dependency wiring and write-value tiler initialization.
- **Important symbols/config:** `struct pan_jc`, `pan_jc_add_job`, `pan_jc_initialize_tiler`, `job_uses_tiling`; `inject` path for reload tiler jobs.
- **Dependencies:** genxml job header packing, `pan_pool.h`.
- **Integration role:** Encodes scoreboard rules and linked-list sequencing required for vertex/tiler/fragment job submission.
- **Risks:** Manual opaque-field patching (`opaque[5..7]`) is fragile; dependency correctness is safety-critical. Injection path explicitly marked hazardous.
- **Study notes:** Read the long rule comment as the specification; implementation closely mirrors those constraints.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_layout.c`
- **Purpose:** Initializes per-plane/per-mip image layout by delegating to modifier handlers and adding optional CRC region metadata.
- **Important symbols/config:** `pan_image_layout_init`, `init_slice_crc_info`, explicit-layout gating via `wsi_row_pitch_B`.
- **Dependencies:** `pan_mod` handlers (`init_plane_layout/init_slice_layout`), `pan_props` (`pan_meta_tile_size`), util math/minify helpers.
- **Integration role:** Unified layout orchestrator used by resource creation and modifier validation paths.
- **Risks:** Explicit layout restrictions are strict; CRC sizing/offset accumulation must stay consistent. Layout math affects memory safety and import/export compatibility.
- **Study notes:** Follow `layout_constraints.offset_B` progression across slices; CRC is appended after each slice.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_layout.h`
- **Purpose:** Declares image layout data structures and inline alignment/tile-size helpers for linear/u-tiled/interleaved flows.
- **Important symbols/config:** `struct pan_image_slice_layout`, `struct pan_image_layout`, `pan_linear_or_tiled_row_align_req`, `pan_u_interleaved_tile_size_el`, `pan_interleaved_64k_tile_size_el`.
- **Dependencies:** genxml texture dimension enums, util-format.
- **Integration role:** Shared schema consumed by modifier handlers (`pan_mod.c`) and texture payload generation (`pan_texture.c`).
- **Risks:** Alignment helpers encode arch/format quirks; mistakes can break imports or produce invalid row pitches.
- **Study notes:** Pay attention to planar/YUV special cases and `PAN_ARCH` thresholds in row alignment logic.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_mod.c`
- **Purpose:** Implements modifier handler registry and per-modifier policy: support checks, layout computation, WSI pitch conversion, payload/attachment emit function wiring.
- **Important symbols/config:** Handler families for `afbc`, `u_tiled`, `linear`, and (`PAN_ARCH >= 10`) `interleaved_64k`, `afrc`; `pan_mod_handlers[]`; `GENX(pan_mod_get_handler)`.
- **Dependencies:** AFBC/AFRC helpers, format utilities, layout/image abstractions, texture/attachment emitters, device props queries.
- **Integration role:** Central modifier backend used by image creation, import validation, texture payload emission, and render attachment setup.
- **Risks:** Complex policy matrix (usage flags, dimensions, sample counts, strict import). Subtle “NOT_OPTIMAL vs NOT_SUPPORTED” decisions affect modifier selection behavior.
- **Study notes:** Evaluate each `*_test_props` first, then matching `*_init_slice_layout`; they form paired policy+layout semantics.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_mod.h`
- **Purpose:** Defines modifier handler interface and support enum, plus arch-dispatched `pan_mod_get_handler`.
- **Important symbols/config:** `struct pan_mod_handler` callbacks (`test_props`, `init_*`, `emit_*`), `enum pan_mod_support`.
- **Dependencies:** `pan_layout.h`, forward declarations for image/attachment/kmod types.
- **Integration role:** Contract layer between generic image/layout code and concrete modifier implementations.
- **Risks:** Callback expectations (NULL vs non-NULL methods) must stay synchronized with users; wrong handler dispatch by arch/modifier is catastrophic.
- **Study notes:** Use as API map when reading `pan_mod.c` and `pan_image.h` test/init paths.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_pool.h`
- **Purpose:** Minimal GPU pointer/pool allocation API plus descriptor allocation helpers/macros.
- **Important symbols/config:** `struct pan_ptr`, `pan_ptr_offset`, `pan_pool_alloc_aligned`, `pan_pool_upload(_aligned)`, descriptor macros (`PAN_DESC`, `pan_pool_alloc_desc*`).
- **Dependencies:** genxml descriptor sizing/alignment macros, util dynarray include, `container_of`.
- **Integration role:** Common allocation substrate for descriptor/job/payload emission throughout panfrost lib.
- **Risks:** Assumes alignment invariants; allocator backend must honor `pan_pool_alloc_aligned` contract.
- **Study notes:** Descriptor aggregate helpers are widely used in job and descriptor emit code.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_props.c`
- **Purpose:** Queries/interprets kernel-exposed GPU properties and computes derived limits (threads, AFBC/AFRC support, VA alignment).
- **Important symbols/config:** `pan_query_*` functions, `pan_compute_max_thread_count`, `pan_choose_gpu_va_alignment`.
- **Dependencies:** `pan_kmod` property structs, util bit/math helpers, `pan_props.h`.
- **Integration role:** Feeds capability/layout/job sizing decisions across driver subsystems.
- **Risks:** Hardware register interpretation must match kernel ABI; fallback assumptions for older kernels can be conservative but performance-impacting.
- **Study notes:** AFBC support check uses `afbc_features == 0` convention; thread count logic differs sharply midgard vs bifrost+.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_props.h`
- **Purpose:** Declares property query APIs and inline derived-limit helpers (tilebuffer, max color buffers/MSAA, tile sizes).
- **Important symbols/config:** `pan_query_optimal_tib_size`, `pan_max_effective_tile_size`, `pan_meta_tile_size`, `pan_get_max_cbufs`, `pan_get_max_msaa`.
- **Dependencies:** `pan_model.h`, util macros.
- **Integration role:** Shared policy helpers for framebuffer/tile allocation/layout sizing paths.
- **Risks:** Architecture assumptions embedded in inline helpers; changing hw behavior requires coordinated updates.
- **Study notes:** “optimal” tib helpers intentionally halve size for some archs due to pipelining strategy.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_samples.c`
- **Purpose:** Provides static sample-position LUT and upload/offset helpers for Mali sample patterns.
- **Important symbols/config:** `sample_position_lut`, `pan_sample_positions_buffer_size`, `pan_sample_positions_offset`, `pan_upload_sample_positions`.
- **Dependencies:** `pan_samples.h`, genxml sample-pattern enums.
- **Integration role:** Supplies sample position data used for MSAA behavior and `gl_SamplePosition` compatibility.
- **Risks:** LUT must exactly match hardware/software expectations (including origin slot); wrong packing breaks sample queries.
- **Study notes:** Packed 8:8 format and fixed buffer layout are key invariants.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_samples.h`
- **Purpose:** Public declarations for sample-position LUT size/upload/offset APIs.
- **Important symbols/config:** Three exported functions only.
- **Dependencies:** genxml sample pattern enum type.
- **Integration role:** Thin interface consumed by initialization/upload code elsewhere.
- **Risks:** Minimal; API stability matters for callers relying on buffer layout assumptions.
- **Study notes:** Pair directly with `pan_samples.c`.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_scratch.c`
- **Purpose:** Computes TLS-backed shader stack sizing metadata for spill/temporary storage.
- **Important symbols/config:** `pan_get_stack_shift`, `pan_get_total_stack_size`.
- **Dependencies:** util math/macros, encoder include.
- **Integration role:** Used when configuring per-core/thread scratch memory allocations.
- **Risks:** Underestimation can cause runtime faults; overestimation wastes memory. Assumes 16-byte minimum/alignment and power-of-two behavior.
- **Study notes:** `stack_shift` matches hardware encoding (`log2(ceil(size/16))`).

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_shader.h`
- **Purpose:** Inline helpers to translate compiled shader metadata (`pan_shader_info`) into renderer state descriptor fields.
- **Important symbols/config:** `pan_shader_prepare_rsd`, stage/register/depth helpers, midgard vs bifrost preparation paths, preload/message packing.
- **Dependencies:** NIR, genxml, `pan_props.h`, `pan_compiler.h`.
- **Integration role:** Critical bridge between compiler outputs and hardware execution descriptors.
- **Risks:** Strong `PAN_ARCH` divergence and packed-field semantics; preload/message mapping errors are hard to debug.
- **Study notes:** Start from `pan_shader_prepare_rsd` then follow arch-specific branches.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_texture.c`
- **Purpose:** Emits texture descriptors and per-level/layer/sample payload plane descriptors for all supported modifiers and formats.
- **Important symbols/config:** `GENX(pan_texture_estimate_payload_size)`, `GENX(pan_sampled_texture_emit)`, `GENX(pan_storage_texture_emit)`, `PAN_TEX_EMIT_HELPER` specializations, clump/AFBC/AFRC helpers.
- **Dependencies:** AFBC/AFRC modules, format/image/layout/mod-handler helpers, descriptor packing, swizzle utilities.
- **Integration role:** Central texture binding path for sampled and storage images across arch generations.
- **Risks:** High complexity from arch split (`<9` surface descriptors vs `>=9` plane descriptors), multiplanar/YUV/stencil special cases, pointer/stride correctness.
- **Study notes:** Follow flow: view validation → payload emission via `mod_handler` → descriptor header pack.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_texture.h`
- **Purpose:** Public prototypes for texture descriptor/payload emission helpers and arch-specific swizzle adjustments.
- **Important symbols/config:** `pan_sampled_texture_emit`, `pan_storage_texture_emit` (`>=9`), `pan_tex_emit_*_payload_entry`, `pan_texture_estimate_payload_size`.
- **Dependencies:** `pan_image.h`, `PAN_ARCH` required.
- **Integration role:** Interface used by higher layers to materialize texture state.
- **Risks:** Duplicate prototypes present; harmless but maintainability noise.
- **Study notes:** Header mirrors `pan_texture.c` per-modifier emit entry points.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_tiler.c`
- **Purpose:** Computes tiler hierarchy/tile-size selections and polygon list size formulas.
- **Important symbols/config:** `pan_tiler_header_size`, `pan_tiler_full_size`, `pan_choose_hierarchy_mask`, internal `pan_choose_tile_size`.
- **Dependencies:** util math/bit iteration macros, encoder include.
- **Integration role:** Feeds tiler resource allocation and job setup with deterministic size/mask choices.
- **Risks:** Heuristic nature (`vertex_count`-based bin-size estimation) may be suboptimal for some scenes; correctness still depends on mask bounds.
- **Study notes:** Comment block is effectively design doc; code maps directly to formulas.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_trace.c`
- **Purpose:** Parses `PAN_CPU_TRACE` env var and enables category bitmask for low-overhead CPU scope tracing.
- **Important symbols/config:** `PAN_TRACE_ENV_VAR`, `categories_table`, `pan_trace_categories`, `pan_trace_init`.
- **Dependencies:** `pan_trace.h`, `util/os_misc.h`.
- **Integration role:** Runtime control plane for conditional tracing in lib/gallium/vulkan Panfrost paths.
- **Risks:** Requires sync with enum in header; unknown tokens are silently ignored.
- **Study notes:** Separators accepted: comma/semicolon/space; matching is case-insensitive.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_trace.h`
- **Purpose:** Defines trace categories and wrapper macros around Mesa CPU trace scopes/functions.
- **Important symbols/config:** `enum pan_trace_category`, `PAN_TRACE_SCOPE`, `PAN_TRACE_FUNC`, `pan_trace_init`.
- **Dependencies:** `util/perf/cpu_trace.h`.
- **Integration role:** Instrumentation API used across panfrost code with category gating.
- **Risks:** Category table/header must stay synchronized with `pan_trace.c`.
- **Study notes:** Category hierarchy supports coarse (`gl`, `lib`, `vk`) and fine-grained toggles.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_util.c`
- **Purpose:** Small utility conversions for swizzle translation and inversion.
- **Important symbols/config:** `pan_translate_swizzle_4`, `pan_invert_swizzle`.
- **Dependencies:** `pan_util.h`, stdio include.
- **Integration role:** Used by texture/format code when mapping PIPE swizzle semantics to Mali encodings.
- **Risks:** Assumes PIPE swizzle enum ordering (`X==0`) in inversion logic.
- **Study notes:** Inversion defaults to `0` channels and only fills first seen source mapping.

## FILE: `sources/graphics/mesa/src/panfrost/lib/pan_util.h`
- **Purpose:** Utility declarations and debug flag definitions for Panfrost.
- **Important symbols/config:** `PAN_DBG_*` bit flags, `pan_translate_swizzle_4`, `pan_invert_swizzle`, `pan_pack_color` declaration, `pan_last_nonnull`.
- **Dependencies:** util-format, stdint/bool.
- **Integration role:** Shared misc helpers and debug-bit namespace.
- **Risks:** Debug flag values are ABI-like for env parsing/logging paths; should remain stable.
- **Study notes:** `pan_last_nonnull` is a small helper used in erratum/workaround contexts.

## FILE: `sources/graphics/mesa/src/panfrost/lib/wrap.h`
- **Purpose:** Public/stable-ish API for pandecode/panwrap tracing/decode context integration.
- **Important symbols/config:** `pandecode_create_context`, `pandecode_jc`, `pandecode_interpret_cs`, mmap inject/free APIs, fault abort helper.
- **Dependencies:** standard C headers only (public-facing boundary).
- **Integration role:** External tooling hook layer (notably out-of-tree panwrap) for decoding jobs/CS binaries/traces.
- **Risks:** Header comments acknowledge external consumer coupling; API changes require coordinated panwrap updates.
- **Study notes:** Good boundary file to understand debug tooling surface independent of internal descriptor structures.

