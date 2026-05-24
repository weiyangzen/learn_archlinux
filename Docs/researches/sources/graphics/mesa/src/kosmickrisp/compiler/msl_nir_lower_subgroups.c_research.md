# Research: sources/graphics/mesa/src/kosmickrisp/compiler/msl_nir_lower_subgroups.c

Source group: `group-021586-128c5a8b25ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/meson.build`
- Purpose: Defines the Kosmickrisp MSL compiler static library build and generated algebraic lowering source.
- Important symbols/configuration: `libmsl_compiler_files`, `msl_nir_algebraic_c` (`custom_target` running `msl_nir_algebraic.py`), `libmsl_compiler` (`gnu_symbol_visibility: 'hidden'`, `build_by_default: false`), `idep_msl_to_nir`.
- Dependencies: `idep_nir`, `idep_mesautil`, Python generator input path `dir_compiler_nir`, `nir_algebraic_depends`.
- Integration role: Build-system glue that packages all translator/lowering units and exposes a dependency object consumed by higher Mesa targets.
- Risks: Generated C output correctness depends on Python/NIR algebraic tooling availability and exact import path wiring.
- Study notes: Track where `idep_msl_to_nir` is consumed to understand runtime compilation pipeline ownership.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/msl_iomap.c`
- Purpose: Maps NIR/Vulkan shader I/O semantics into Metal-compatible struct fields/attributes and gathers IO metadata from NIR intrinsics.
- Important symbols/configuration: `VARYING_SLOT_INFO`, `FS_OUTPUT_NAME`, `FS_OUTPUT_SEMANTIC`, `depth_layout_arg`, `msl_gather_io_info`, `msl_emit_io_blocks`, `msl_emit_output_var`, `msl_input_num_components`, `msl_output_num_components`.
- Dependencies: `msl_private.h`, `nir_builder.h`, NIR shader info bits (`inputs_read`, `outputs_written`, etc.), interpolation enums, varying/frag result slot enums.
- Integration role: Supplies canonical names/semantics used later by `nir_to_msl.c` code emission for `load_input`/`store_output`, and precomputes per-slot type/component/interpolation metadata.
- Risks: Hard assertions reject array IO (`io.num_slots == 1`) and unsupported interpolation cases; scalarization logic for clip/cull and TODOs around FS scalarized outputs/buffer structs indicate incomplete coverage. Snippet also shows apparent missing semicolons after some `P/P_IND` calls, which would be build blockers if present in real file.
- Study notes: Follow interactions with `ctx->inputs_info/outputs_info` in `nir_to_msl.c` to verify emitted swizzles and component truncation behavior.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/msl_nir_algebraic.py`
- Purpose: Generates a C algebraic pass (`msl_nir_lower_algebraic_late`) for late NIR rewrites specific to MSL backend behavior.
- Important symbols/configuration: `lower` rewrite table, notably `f2f16_rtz` emulation and signed `imod` fix; `-p/--import-path` loader for `nir_algebraic`.
- Dependencies: Mesa’s `nir_algebraic` Python module and build-provided import path.
- Integration role: Produces `msl_nir_algebraic.c`, compiled into `libmsl_compiler`, and invoked in optimization (`NIR_PASS(..., msl_nir_lower_algebraic_late)`).
- Risks: Rewrite correctness is critical for edge-case numeric behavior; generator/import failures break build.
- Study notes: Compare generated C with other Mesa backends’ algebraic late passes for parity/coverage.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/msl_nir_gather_common.c`
- Purpose: Detects whether a shader uses per-draw data pointer intrinsic.
- Important symbols/configuration: `uses_per_draw_data` callback, `msl_gather_uses_per_draw_data`.
- Dependencies: NIR intrinsic pass framework, custom intrinsic `nir_intrinsic_load_per_draw_ptr_kk`.
- Integration role: Feeds `ctx->uses_per_draw_data` in `nir_to_msl.c` to conditionally emit `per_draw` buffer argument.
- Risks: Detection is single-intrinsic specific; any alternate representation of per-draw usage would be missed.
- Study notes: Verify all per-draw access paths are normalized to this intrinsic before translation.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/msl_nir_lower_common.c`
- Purpose: Houses common NIR lowering/transformation passes needed before MSL codegen (IO typing, texture lowering, sample/discard/clip-cull handling, required output synthesis).
- Important symbols/configuration: `msl_nir_fs_force_output_signedness`, `msl_lower_textures`, `msl_lower_static_sample_mask`, `msl_ensure_depth_write`, `msl_ensure_vertex_position_output`, `msl_nir_fs_io_types`, `msl_nir_vs_io_types`, `msl_nir_fake_guard_for_discards`, `msl_nir_lower_sample_shading`, `msl_nir_lower_clip_cull_distance`.
- Dependencies: NIR builder/passes, `util/format` helpers, shader stage/IO enums, custom KK intrinsics for clip distance.
- Integration role: Normalizes shader IR so `nir_to_msl` can emit valid Metal semantics without per-op special casing for many frontend quirks.
- Risks: Multiple TODO/assumption paths (e.g., comments about limited support and workarounds); aggressive rewrites of sample/discard/clip logic can cause subtle rendering correctness regressions.
- Study notes: Prioritize validating FS signedness conversion and sample-shading rewrites against CTS-style edge cases.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/msl_nir_lower_subgroups.c`
- Purpose: Lowers subgroup operations to Metal-compatible forms and patches boolean-width issues around subgroup intrinsics.
- Important symbols/configuration: `needs_bool_widening`, `lower_bool_ops`, `msl_nir_lower_subgroups` with `nir_lower_subgroups_options` (`subgroup_size=32`, lowered masks/reduce/rotate/shuffle constraints).
- Dependencies: NIR subgroup lowering pass and intrinsic set.
- Integration role: Ensures subgroup ops use legal Metal idioms before final text emission.
- Risks: Fixed subgroup size assumption (32) and bool widening around only selected intrinsics may diverge on hardware/IR variants.
- Study notes: Cross-check with platform subgroup size guarantees and any dynamic subgroup extensions.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/msl_private.h`
- Purpose: Internal shared definitions for MSL backend context, IO metadata, print helpers, and private function declarations.
- Important symbols/configuration: `struct io_slot_info`, `struct nir_to_msl_ctx`, macros `P_IND`, `P`, `P_INDENT`, type inference and IO/subgroup APIs.
- Dependencies: NIR core types, Mesa string buffer, hash table APIs.
- Integration role: Central contract between translation units (`nir_to_msl`, `msl_iomap`, `msl_type_inference`, lowering files).
- Risks: Context arrays sized by `NUM_TOTAL_VARYING_SLOTS` require consistent slot bounds everywhere; macro-based emitters are easy to misuse (missing trailing semicolons at callsites).
- Study notes: Treat this as the backend ABI; changes here ripple across nearly all compiler units.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/msl_type_inference.c`
- Purpose: Infers concrete/abstract data types across NIR defs/srcs to emit correct MSL typed expressions and casts.
- Important symbols/configuration: `ti_type` lattice, `unify_types`, `infer_types_from_*`, `propagate_types`, `ti_type_to_msl_type`, `msl_type_for_def/src`, `msl_bitcast_for_src`, `msl_src_as_const`.
- Dependencies: NIR instruction metadata (`nir_op_infos`, `nir_intrinsic_infos`), pipe format enums, hash tables, numeric helpers.
- Integration role: Supplies typing/casting decisions consumed heavily by `nir_to_msl.c` during source emission and constant formatting.
- Risks: Unknown/unhandled intrinsics default to weak typing (`TYPE_NONE/GENERIC_DATA`) and may degrade codegen correctness; bitcast logic explicitly skips bool casts, which can expose edge cases.
- Study notes: Audit unsupported/new intrinsics first when debugging “wrong type” MSL output.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/nir_to_msl.c`
- Purpose: Core NIR-to-MSL text generator plus major preprocess/optimize/workaround pipelines for backend-ready IR.
- Important symbols/configuration: `nir_to_msl`, `msl_preprocess_nir`, `msl_optimize_nir`, `msl_preprocess_nir_workarounds`, `emit_sysvals/inputs`, `intrinsic_to_msl`, `alu_to_msl`, `tex_to_msl`, workaround bit checks (`disabled_workarounds`).
- Dependencies: NIR IR/passes, `msl_private.h`, IO/type inference helpers, KK-specific intrinsics/access flags, Mesa utility macros.
- Integration role: Backend endpoint converting staged/lowered NIR into compilable Metal source with proper entry signature, sysvals, resources, control flow, memory ops, texture/image ops, and subgroup semantics.
- Risks: Large switch-based emitter has many correctness-sensitive mappings and custom workarounds; unhandled ops fall to assertions/“Unknown intrinsic”; snippet shows several apparent syntax issues (missing semicolons after some `P(...)`) that would be fatal if present verbatim.
- Study notes: For debugging, trace path `preprocess -> API lowerings -> optimize -> gather_info -> emit` and inspect generated text around intrinsic translations.

## FILE: `sources/graphics/mesa/src/kosmickrisp/compiler/nir_to_msl.h`
- Purpose: Public interface and backend configuration surface for MSL translation/lowering.
- Important symbols/configuration: `struct nir_to_msl_options` (`mem_ctx`, `disabled_workarounds`, `rts_component_count`), API entrypoints (`nir_to_msl`, preprocess/optimize/lowering helpers), `msl_tex_access_flag`, `kk_nir_options`.
- Dependencies: NIR headers/types and `pipe_format` forward declaration.
- Integration role: Connects frontend/API-specific pipeline code to backend transformation/codegen routines and sets compiler feature/lowering expectations via `kk_nir_options`.
- Risks: Misconfigured `rts_component_count` can misdeclare fragment outputs; access-flag conversion defaults to read-write and may over-approximate permissions.
- Study notes: `kk_nir_options` is the backend contract for upstream NIR generation; changes here affect what later passes must handle.

