# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_variant_info.c

Source group: `group-021128-b0ec338bdc17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_args.c`
- Purpose: Defines the shader ABI argument layout (`SGPR`/`VGPR` inputs + returns) for every stage and merged-stage mode.
- Important symbols/config: `si_init_shader_args`, `declare_*` helpers, `SI_SHADER_MERGED_*` stage cases, `si_add_arg_checked` for fixed PS param indices, `si_get_ps_prolog_args`, `si_get_ps_epilog_args`.
- Dependencies: `ac_add_arg`/`ac_add_return` ABI helpers, `shader_info`, shader key flags (`as_ls/as_es/as_ngg`), `gfx_level` gates (`GFX9/10/11/12`), ACO/LLVM behavior differences.
- Integration role: Central contract between NIR lowering/codegen and hardware calling conventions; fills `shader->info.num_input_sgprs/vgprs`.
- Risks: Highly order-sensitive; many `NULL` placeholder args are required for alignment/index stability, so small reorderings can silently break merged shaders or PS prolog/epilog interfaces.
- Study notes: Read this together with `si_shader_variant_info.c` and LLVM/ACO backends; track one stage’s arg indices end-to-end.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_binary.c`
- Purpose: Opens/links shader binaries, uploads code to GPU memory, handles ELF vs RAW binaries, and provides disassembly/stats dumping utilities.
- Important symbols/config: `si_shader_binary_open`, `upload_binary_elf`, `upload_binary_raw`, `pre_upload_binary`/`post_upload_binary`, `si_get_external_symbol` (scratch relocation), `si_shader_dump`.
- Dependencies: `ac_rtld`, winsys buffer map/unmap, CP DMA copy path, `si_aco_resolve_symbols`, debug flags (`SQTT`, `NO_DMA_SHADERS`, dump flags).
- Integration role: Final compilation artifact handling before execution; also powers shader debug output and shader-db stats.
- Risks: Upload path has fragile offset/alignment/barrier requirements; RAW symbol resolution and part concatenation must match compiler assumptions.
- Study notes: Compare the ELF path (rtld relocation) vs RAW path (manual memcpy+symbol resolve), then inspect how `lds_size` is finalized.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_cache.c`
- Purpose: Implements memory + disk cache for compiled shader binaries keyed by IR and compile-affecting options.
- Important symbols/config: `si_get_ir_cache_key`, blob helpers (`write_chunk`/`read_chunk`), `si_shader_blob_head` (`size/type/crc32`), `si_shader_cache_insert_shader`, `si_shader_cache_load_shader`.
- Dependencies: `nir_serialize`, `blake3`, `util_hash_crc32`, Mesa hash table, disk cache APIs.
- Integration role: Avoids recompilation by restoring `shader->binary/config/info`; also handles geometry shader + GS-copy paired cache blobs.
- Risks: Cache correctness depends on key completeness and binary format stability; corrupted disk entries are removed, but format evolution needs careful compatibility strategy.
- Study notes: Verify which runtime options are folded into `shader_variant_flags` to understand cache hit/miss behavior.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_info.c`
- Purpose: Gathers initial per-shader metadata from NIR and selects hardware/backend-related policy inputs.
- Important symbols/config: `si_shader_profiles`, `gather_io_instrinsic`, `gather_instruction`, `si_get_active_slot_masks`, `si_nir_gather_info`, `si_select_hw_stage`.
- Dependencies: NIR introspection APIs, `ac_nir` helpers, ACO support checks, screen debug/options flags.
- Integration role: Produces selector-level `si_shader_info` that drives arg declaration, variant compilation decisions, descriptor usage, NGG enablement, and HW stage mapping.
- Risks: Complex stage-specific semantic handling (16-bit IO, clip/cull, streamout, interpolation) can diverge from lowered NIR behavior if passes change.
- Study notes: Build a map from each `info` flag to downstream consumers (`args`, variant info, backend codegen) to reason about regressions.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_info.h`
- Purpose: Defines the main metadata structs for selector-time info, temporary variant analysis, and final variant info.
- Important symbols/config: `struct si_shader_info`, `struct si_temp_shader_variant_info`, `union si_ps_input_info`, `struct si_shader_variant_info`, `SI_NUM_INTERP`, color type enum.
- Dependencies: `ac_nir.h`, shared `shader_info.h` types/enums.
- Integration role: Data contract shared by NIR analysis, key construction, ABI arg setup, backend compilation, and draw-time register programming.
- Risks: Dense bitfields and packed fields are easy to misuse if partially initialized; adding fields often requires cache/key/plumbing updates.
- Study notes: Keep “where set / where read” notes for each field to prevent stale or duplicate metadata.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_internal.h`
- Purpose: Private shader subsystem header that ties together internal structs and cross-file function interfaces.
- Important symbols/config: `struct si_shader_args`, `struct si_nir_shader_ctx`, `struct si_linked_shaders`, prototypes for NIR lowering, LLVM/ACO compilation, variant info updates.
- Dependencies: `si_shader.h`, forward declarations for NIR/LLVM-related types.
- Integration role: Central glue layer across frontend analysis, ABI lowering, and backend compilation paths.
- Risks: `si_shader_args` field set must stay in lockstep with `si_shader_args.c` argument emission and codegen consumers.
- Study notes: Treat this as the subsystem index; it’s the fastest way to locate ownership of each compilation phase.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_llvm.c`
- Purpose: LLVM backend driver: translate NIR to LLVM IR, build wrappers for merged stages, optimize, compile to ELF, and extract config.
- Important symbols/config: diagnostic handler (`si_diagnostic_handler`), `si_llvm_create_func`, `si_llvm_translate_nir`, `si_build_wrapper_function`, `si_compile_llvm`, `si_llvm_compile_shader`.
- Dependencies: LLVM C API, `ac_nir_to_llvm`, `ac_rtld`, shader args ABI, stage-specific helper files.
- Integration role: One of the two codegen backends (alongside ACO), including standalone PS prolog/epilog part builds.
- Risks: Merged-stage wrapper logic and barrier placement are hardware-sensitive; PS config mismatch checks (`assert_registers_equal`) indicate correctness-critical ABI/register coupling.
- Study notes: Follow compile flow in order: context init → translate main/producer → wrapper (if merged) → optimize → compile → config fixups.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_llvm.h`
- Purpose: Declares LLVM backend context and helper APIs used across split LLVM implementation files.
- Important symbols/config: `struct si_shader_context`, `SI_MERGED_WRAP_IF_LABEL`, helper prototypes for return packing/unpacking and stage-specific builders.
- Dependencies: `ac_shader_abi.h`, `ac_llvm_build.h`, `si_shader.h`.
- Integration role: Shared interface for `si_shader_llvm*.c` modules.
- Risks: Callers assume `ctx` invariants (initialized `args`, `main_fn`, `return_value`); misuse produces invalid IR or ABI mismatches.
- Study notes: Use this header as the function map when navigating PS/GS/Tess codegen.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_llvm_gs.c`
- Purpose: Handles merged ES/GS thread predicates and return-value packing needed to hand off data between merged parts.
- Important symbols/config: `si_is_es_thread`, `si_is_gs_thread`, `si_llvm_es_build_end`, `si_llvm_gs_build_end`.
- Dependencies: merged-wave layout (`merged_wave_info`), arg packing helpers from LLVM core.
- Integration role: Finalizes control flow and pass-through ABI for merged geometry paths.
- Risks: Hardcoded SGPR/VGPR return slot assumptions vary by `gfx_level` (notably GFX12 VGPR ordering), making this brittle to arg layout changes.
- Study notes: Compare indices here with the corresponding merged-stage declaration block in `si_shader_args.c`.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_llvm_ps.c`
- Purpose: Implements PS prolog/epilog generation and PS end-return packing for non-monolithic compilation paths.
- Important symbols/config: interpolation helpers (`interp_fs_color`), `si_alpha_test`, export packing (`si_llvm_init_ps_export_args`), `si_llvm_build_ps_prolog`, `si_llvm_build_ps_epilog`, `si_llvm_ps_build_end`.
- Dependencies: PS key state bits, `ac_*` export/conversion helpers, shader arg layout from `si_get_ps_prolog_args/epilog_args`.
- Integration role: Emulates fixed-function-like PS behaviors (interp overrides, stipple, alpha test, format conversions, dual-source blend exports).
- Risks: Color format/type packing and dual-source handling are correctness-sensitive; VGPR packing for 16-bit outputs must match consumer ABI exactly.
- Study notes: Test reading with a concrete key (e.g., alpha test + forced sample interp + dual-source blend) to see how prolog/epilog mutate IO.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_llvm_tess.c`
- Purpose: Provides LS/TCS merged-path helpers for loading/passing tessellation varyings.
- Important symbols/config: `si_nir_load_tcs_varyings`, `si_llvm_ls_build_end`, `si_llvm_init_tcs_callbacks`.
- Dependencies: IO unique-index mapping, merged arg ABI, NIR output locations.
- Integration role: Bridges LS outputs into TCS inputs through VGPR returns when `same_patch_vertices`/merged paths are used.
- Risks: Param index math depends on exact arg order and semantic mapping; guarded asserts indicate narrow valid usage assumptions.
- Study notes: Cross-read with merged LS/HS arg declarations and `same_patch_vertices` logic in `si_shader_args.c` and `si_shader_llvm.c`.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_nir.c`
- Purpose: Runs radeonsi’s NIR optimization/finalization pipeline before backend codegen.
- Important symbols/config: `si_nir_opts`, `si_nir_late_opts`, `si_finalize_nir`; includes optimize and reduced-pass non-optimize paths.
- Dependencies: NIR pass framework, screen options (`inline_uniforms`, unroll limits), IO lowering utilities.
- Integration role: Produces backend-ready NIR and refreshed shader info; removes non-resource uniforms and discovers inlinable uniforms.
- Risks: Pass ordering and conditional pass sets are regression-sensitive (comments mention specific max-wave regressions), so edits require broad performance validation.
- Study notes: Capture NIR snapshots pre/post finalize when investigating codegen or occupancy regressions.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shader_variant_info.c`
- Purpose: Computes final variant-level shader usage/config from lowered NIR and key state, including PS input/export setup and CS user-SGPR packing.
- Important symbols/config: `si_shader_update_spi_shader_formats`, `si_get_shader_variant_info`, `si_get_late_shader_variant_info`, `si_set_spi_ps_input_config_for_separate_prolog`, `si_fixup_spi_ps_input_config`, `si_get_spi_ps_input_addr_for_prolog`.
- Dependencies: NIR instruction scan, system-value masks, screen `gfx_level`, key bits, IO-location helpers.
- Integration role: Fills `shader->info` + critical register fields (`spi_ps_input_ena/addr`, export formats), directly affecting ABI args and final machine behavior.
- Risks: Heavy generation- and mode-dependent logic (monolithic vs split PS, GFX10/11/12 quirks, line-stipple filler rules); subtle changes can break correctness or occupancy.
- Study notes: This is the ABI/config hinge file; validate any change against both LLVM and ACO paths plus PS prolog/epilog selection.

