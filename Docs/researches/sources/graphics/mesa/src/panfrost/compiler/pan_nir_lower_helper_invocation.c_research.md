# Research: sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_helper_invocation.c

Source group: `group-021717-bb2ae93d4180`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/compiler/meson.build`
- **Purpose:** Declares the `panfrost_compiler` static library and its source/pass inventory, then wires architecture-specific subdirs (`bifrost`, `midgard`) and optional tests.
- **Important symbols/config:** `libpanfrost_compiler_files`, `static_library('panfrost_compiler', ...)`, `include_directories`, dependency list (`idep_nir`, Mesa util, generated opcode/enum headers), `gnu_symbol_visibility : 'hidden'`, `build_by_default : false`.
- **Dependencies:** Requires generated/internal Mesa deps plus links to `libpanfrost_midgard` and `libpanfrost_bifrost`.
- **Integration role:** Build-system aggregation point for shared Panfrost compiler frontend/lowering passes consumed by both backend compilers.
- **Risks:** File-list drift can silently omit new passes; hidden visibility and non-default build can mask integration failures until specific targets enable it.
- **Study notes:** Treat this as authoritative pass inventory/order scaffold for repo-wide compiler research.

### `sources/graphics/mesa/src/panfrost/compiler/pan_compiler.c`
- **Purpose:** Cross-arch compiler orchestration layer: picks Midgard/Bifrost/Valhall options, runs preprocess/postprocess, compiles, disassembles, and fills shader metadata.
- **Important symbols/config:** `pan_get_nir_shader_compiler_options`, `pan_preprocess_nir`, `pan_postprocess_nir`, `pan_shader_compile`, `pan_shader_update_info`, `pan_to_bytemask`, `pan_lookup_pushed_ubo`.
- **Dependencies:** Uses backend entrypoints (`bifrost_*`, `midgard_*`), NIR passes (`nir_lower_tex`, sysval inlining), `pan_model` arch decoding.
- **Integration role:** Central ABI between driver-facing compile inputs and backend-specific codegen; normalizes shared metadata (`pan_shader_info`) consumed later by pipeline setup.
- **Risks:** Arch-switch assertions/unsupported cases are hard-fail; `pan_lookup_pushed_ubo` is O(N); attribute/feature accounting in `pan_shader_update_info` is correctness-critical.
- **Study notes:** Pipeline contract is split across header comments and this implementation; `pan_shader_update_info` is key for runtime decisions (early-z/FPK/barriers/FTZ).

### `sources/graphics/mesa/src/panfrost/compiler/pan_compiler.h`
- **Purpose:** Public compiler contract: compile input/output structs, varying layout model, helper utilities, and pass API declarations.
- **Important symbols/config:** `struct pan_compile_inputs`, `struct pan_shader_info`, `struct pan_varying_layout`, `PAN_MAX_PUSH`, `PAN_SHADER_OOB_ADDRESS`, pipeline-ordering comment block.
- **Dependencies:** NIR/Mesa shader enums, util dynarray/stats/format, backend-specific info unions (`bifrost_shader_info`, `midgard_shader_info`).
- **Integration role:** Shared type system across front-end lowerings, backend compilers, and driver code that consumes compile metadata.
- **Risks:** Many bitfields/packed structs and static-asserted sizes; contract-ordering violation (postprocess vs sysval inlining) is explicitly forbidden.
- **Study notes:** This file defines most invariants needed to interpret other pass files; read before detailed pass behavior.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir.h`
- **Purpose:** Panfrost NIR helper/utility header plus pass declarations and descriptor helper encodings.
- **Important symbols/config:** Inline helpers for tile/sample packing, Valhall descriptor loads (`pan_nir_load_va_desc` and friends), texture/image query helpers, flag structs (`pan_bi_tex_flags`, `pan_va_tex_flags`), all `pan_nir_lower_*` APIs.
- **Dependencies:** NIR builder/intrinsics, `pan_compiler.h` enums/helpers, descriptor-model conventions.
- **Integration role:** Shared primitive layer used by all lowering passes to emit Pan-specific intrinsics and descriptor arithmetic consistently.
- **Risks:** Descriptor bitfield assumptions are architecture/ABI sensitive; helper misuse can silently encode wrong table/index/offset.
- **Study notes:** Good “opcode dictionary” for custom intrinsics used in .c passes.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_collect_varyings.c`
- **Purpose:** Collects varying types/components, infers/adjusts precision, tracks noperspective usage, and builds compact varying memory layout.
- **Important symbols/config:** `pan_varying_format`, `walk_varyings`, `pan_varying_collect_formats`, `pan_build_varying_layout_compact`, HW/special slot tables, `PAN_HARDWARE_VARYING_BITS`.
- **Dependencies:** NIR IO intrinsics/semantics, `pan_arch`, varying-layout APIs, pipe format enums.
- **Integration role:** Produces canonical varying registry/layout consumed by VS output lowering, FS input lowering, resize/fuse passes, and descriptor emission.
- **Risks:** Assumes no indirect multi-slot IO; type trust heuristic (`trust_varying_flat_highp_types`) can affect correctness/precision; layout offset limit asserts `< 4096`.
- **Study notes:** The dead-code-elimination hole handling (`index`-based sparse mapping) is important for robustness.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_fuse_io_cvt.c`
- **Purpose:** Fuses float conversion ops into Pan varying load intrinsics when all uses are compatible conversions.
- **Important symbols/config:** `op_supports_cvt_fusion`, `fuse_io_instr`, `nir_src_float_cvt_bits`, `pan_nir_fuse_io_cvt`.
- **Dependencies:** NIR use-def walk, Pan load intrinsics (`load_var*` family), varying layout mutation.
- **Integration role:** Late optimization reducing redundant f2f chains and potentially harmonizing loaded type with effective consumer type.
- **Risks:** Conservative matching avoids semantic breakage but may miss opportunities; mutating slot `alu_type` from int to float is delicate and assumes descriptor compatibility.
- **Study notes:** Special treatment of `f2fmp` keeps mediump semantics by re-inserting explicit up-convert.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_bool_to_bitsize.c`
- **Purpose:** Eliminates 1-bit SSA booleans by widening and selecting bit-size-specialized ALU ops.
- **Important symbols/config:** `lower_alu_instr`, `make_sources_canonical`, `lower_phi_instr`, `pan_nir_lower_bool_to_bitsize`.
- **Dependencies:** NIR opcode tables (`nir_op_infos`), builder rewrites, phi/load_const handling.
- **Integration role:** Normalization pass so later backend lowering/codegen avoids unsupported 1-bit values.
- **Risks:** Broad opcode rewrite matrix is error-prone; canonical bit-size choice is heuristic; tex/load_const boolean corner cases explicitly marked TODO-like.
- **Study notes:** Check this pass when debugging odd boolean type mismatches after optimization passes.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_framebuffer.c`
- **Purpose:** Software packs/unpacks framebuffer formats for blend/load/store paths when hardware native typed behavior is unavailable.
- **Important symbols/config:** `pan_unpacked_type_for_format`, `pan_is_format_native`, large `pan_pack*`/`pan_unpack*` families, `pan_nir_lower_framebuffer`.
- **Dependencies:** NIR format-convert helpers, Gallium `util_format_description`, Pan raw output intrinsics.
- **Integration role:** Format-compatibility shim in FS/blend pipeline, especially for unusual packed/normalized formats and sRGB conversions.
- **Risks:** Format coverage must remain synchronized with util format table; unknown format paths `UNREACHABLE`; MSAA blend fetch handling currently constrained.
- **Study notes:** Key for correctness bugs that appear only on specific render-target formats.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_fs_inputs.c`
- **Purpose:** Rewrites generic FS input loads to Pan-specific varying load intrinsics (`LD_VAR` vs `LD_VAR_BUF` style).
- **Important symbols/config:** `lower_fs_input_load`, `pan_ld_var_buf_off_size`, `uses_ld_var` flag update in `pan_shader_info`.
- **Dependencies:** Varying layout availability, arch checks (Valhall path for buffer-offset addressing), NIR barycentric sources.
- **Integration role:** Bridges logical fragment inputs to architecture-appropriate descriptor/buffer fetch encoding.
- **Risks:** Assumes `num_slots==1` and zero indirect offsets; wrong layout/offset selection can misfetch interpolation data.
- **Study notes:** `uses_ld_var` side-effect influences downstream descriptor requirements.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_fs_outputs.c`
- **Purpose:** Collects FS `store_output` ops into temps and re-emits Pan blend/atest/zs intrinsics in controlled order.
- **Important symbols/config:** `gather_output_intrin`, temp var buckets (`depth/stencil/coverage/color/data`), `skip_atest`, `nir_atest_pan`, `nir_zs_emit_pan`, `nir_blend_pan`/`blend2`.
- **Dependencies:** NIR local vars/control flow, shader fs metadata (early fragment tests), Pan blend descriptor loads.
- **Integration role:** Canonicalizes FS epilogue behavior so backend sees Pan-native operations rather than raw output stores.
- **Risks:** Assumes no prior Pan ops when stores exist (`assert`); alpha/coverage semantics are subtle and API-driven; early-fragment-tests path drops depth/stencil writes.
- **Study notes:** Central file for blending/alpha-test ordering semantics.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_helper_invocation.c`
- **Purpose:** Lowers `load_helper_invocation` to `(sample_mask_in == 0)` using architecture-specific knowledge.
- **Important symbols/config:** `pan_lower_helper_invocation_instr`, `pan_nir_lower_helper_invocation`.
- **Dependencies:** NIR intrinsic rewrite and sample-mask input.
- **Integration role:** Replaces generic helper invocation handling with cheaper hardware-correlated predicate.
- **Risks:** Depends on architectural invariant that helper lanes map to zero sample mask.
- **Study notes:** Small but potentially high-impact pass for FS control-flow optimizations.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_image.c`
- **Purpose:** Lowers image query intrinsics (`image_size`, `image_samples`) to descriptor reads, mainly for Valhall+.
- **Important symbols/config:** `lower_image_size`, `lower_image_samples`, `pan_nir_load_va_*` helpers, `pan_nir_lower_image`.
- **Dependencies:** Arch gating via `pan_arch`, image dim/array semantics, descriptor model helpers.
- **Integration role:** Implements backend-visible image metadata queries without runtime fixed-function query ops.
- **Risks:** `< v9` intentionally unhandled; future backends must extend this to avoid missing lowering.
- **Study notes:** Good companion with texture query lowering in `pan_nir_lower_tex.c`.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_image_ms.c`
- **Purpose:** Reinterprets MS image operations by folding sample index into Z coordinate and converting to 3D image semantics.
- **Important symbols/config:** `nir_lower_image_ms`, handling of deref/non-deref image ops, conversion to `GLSL_SAMPLER_DIM_3D`.
- **Dependencies:** NIR image intrinsics and sample-count query intrinsics.
- **Integration role:** Unifies backend handling by mapping 2DMS(/Array) operations to hardware-friendly coordinate model.
- **Risks:** Assumes specific sample/layout interpretation; incorrect sample count/index math corrupts accesses.
- **Study notes:** This transform is semantic, not just syntactic; useful when tracing MSAA image bugs.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_noperspective.c`
- **Purpose:** Emulates `noperspective` interpolation using VS multiply by `W` and FS multiply by `FragCoord.w`.
- **Important symbols/config:** `find_pos_store`, `lower_noperspective_vs`, `lower_noperspective_fs`, `move_output_stores_after`, `pan_nir_collect_noperspective_varyings_fs`.
- **Dependencies:** Assumptions about prior NIR passes (`lower_io_vars_to_temporaries`, viewport transform), custom Pan varying-special intrinsic.
- **Integration role:** Provides interpolation mode support where hardware exposes only flat/perspective fetches.
- **Risks:** Strong ordering/pass-precondition assumptions; relies on `gl_Position.w` availability and correct reciprocal handling.
- **Study notes:** The VS/FS coupling via sysval bitfield is a key cross-stage mechanism.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_sample_position.c`
- **Purpose:** Lowers sample-position intrinsics by loading packed 8:8 fixed-point positions and decoding in NIR.
- **Important symbols/config:** `pan_lower_sample_pos_impl`, special-case constant `(0.5,0.5)` when sample shading disabled.
- **Dependencies:** Pan sample-position/address intrinsics, sample-id system value, global memory load.
- **Integration role:** Supplies FS sample position uniformly across Midgard/Bifrost path with NIR-visible arithmetic.
- **Risks:** Behavior depends on static sample-shading assumptions; dynamic state scenarios are documented as not currently supported.
- **Study notes:** Useful for understanding Vulkan/OpenGL divergence handling in this compiler path.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_tex.c`
- **Purpose:** Major texture lowering engine: rewrites NIR tex ops into Bifrost/Valhall backend forms, including descriptors, gradients, cube transforms, lod/bias/offset packing, and query lowering.
- **Important symbols/config:** `steal_tex_srcs`, `build_cube_desc`, `build_sfixed_8_8`, `bi_lower_*` family, `va_lower_*` family, `pan_bi_tex_flags`, `pan_va_tex_flags`, `pan_nir_lower_tex`.
- **Dependencies:** Backend descriptor structs/enums (`bifrost_texture_operation`, valhall constants), Pan handle helpers, many custom Pan intrinsics.
- **Integration role:** Core lowering stage converting API-level texture semantics to hardware-specific operand layouts and op variants.
- **Risks:** Extremely dense encoding logic with many arch/version conditionals; immediate-index/narrow-field optimizations can break subtly if descriptor ABI changes.
- **Study notes:** High-priority file for performance/correctness investigations; split mentally into Bifrost vs Valhall pipelines.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_var_special.c`
- **Purpose:** Lowers selected builtins (`frag_coord_z/w`, `point_coord`) to `load_var_special_pan`.
- **Important symbols/config:** `lower_var_special_pan`, `BI_VARYING_NAME_*` flags, synthesized `load_barycentric_pixel` with noperspective mode.
- **Dependencies:** Bi opcode varying-name enum, NIR intrinsic rewrite APIs.
- **Integration role:** Moves special-fragment-varying access onto backend-specific varying-special load path.
- **Risks:** Hardcoded mapping; any backend semantic change in special varying names requires synchronized updates.
- **Study notes:** Tiny but links frontend builtins to Pan varying-special machinery used elsewhere.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_vertex_id.c`
- **Purpose:** Rewrites `load_vertex_id` to raw Pan ID plus raw offset to match Vulkan/base-vertex semantics.
- **Important symbols/config:** `lower_load_vertex_id`, `nir_load_raw_vertex_id_pan`, `nir_load_raw_vertex_offset_pan`.
- **Dependencies:** NIR intrinsic pass framework and Pan raw system-value intrinsics.
- **Integration role:** Correctness fix layer for vertex-id semantics mismatch between generic NIR expectation and Midgard/Bifrost hardware behavior.
- **Risks:** If applied in wrong pipeline stage/context, can conflict with other vertex-id transformations.
- **Study notes:** Semantic-compatibility pass; similar logic appears in XFB lowering for transform-feedback paths.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_vs_outputs.c`
- **Purpose:** Gathers VS output stores into temporaries and emits final backend-specific writes (store_output, attr-desc writes, or IDVS buffer writes), including multiview and extended-FIFO handling.
- **Important symbols/config:** `lower_vs_outputs_ctx`, `gather_vs_outputs`, `build_attr_buf_write`, `build_attr_desc_write`, `valhal_writes_extended_fifo`, `needs_extended_fifo`.
- **Dependencies:** Varying layout (format/layout knowledge), arch checks, Valhall output bucket mapping, IDVS intrinsics.
- **Integration role:** Final VS output materialization pass aligning logical outputs with concrete memory/descriptor/FIFO conventions.
- **Risks:** Complex interaction of IDVS, multiview, point-size variants, and output bucket gating; incorrect per-view masks or section offsets can misroute outputs.
- **Study notes:** One of the highest-complexity integration points after texture lowering.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_lower_xfb.c`
- **Purpose:** Lowers transform feedback writes from `store_output` metadata to explicit global-memory stores with stride/offset math.
- **Important symbols/config:** `lower_xfb_output`, index formula using `instance_id`, `num_vertices`, `raw_vertex_id`, special handling of `load_vertex_id`.
- **Dependencies:** XFB metadata (`nir_io_xfb`), system value reads, global store intrinsics.
- **Integration role:** Implements XFB buffer emission in shader IR, including forced vertex-id semantic adjustment for transform-feedback mode.
- **Risks:** Assumes component-zero output base and valid xfb stride setup; address math errors can produce hard-to-debug buffer corruption.
- **Study notes:** Cross-check with vertex-id pass behavior to avoid double/contradictory rewrites.

### `sources/graphics/mesa/src/panfrost/compiler/pan_nir_resize_varying_io.c`
- **Purpose:** Aligns varying load/store bit-sizes to collected layout types and inserts explicit type conversions when needed.
- **Important symbols/config:** `resize_io_intr`, medium-precision clearing hack, load-missing-slot fallback to zero, `pan_nir_resize_varying_io`.
- **Dependencies:** Varying layout lookup, NIR IO semantics/type conversion helpers.
- **Integration role:** Type-consistency enforcement between stage IO declarations and physical varying formats before backend-specific lowering.
- **Risks:** Relies on base-type trust while changing bit-size; medium-precision semantics are intentionally overridden as backend workaround.
- **Study notes:** Critical when debugging precision mismatch or interpolation artifacts after mediump/format optimization.

