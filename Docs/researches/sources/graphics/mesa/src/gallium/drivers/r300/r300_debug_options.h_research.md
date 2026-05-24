# Research: sources/graphics/mesa/src/gallium/drivers/r300/r300_debug_options.h

Source group: `group-021095-3b2a7e6cb7a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/r300/.editorconfig`
- **Purpose:** Enforces local style for C headers/sources.
- **Important config:** `indent_style = space`, `indent_size = 4` for `*.{c,h}`.
- **Dependencies:** Editor/tooling only; no build/runtime effect.
- **Integration role:** Keeps formatting consistent across r300 driver files.
- **Risks:** Limited scope; files outside this glob may diverge in style.
- **Study notes:** Low-priority technically, but useful when patching legacy code to minimize noisy diffs.

## `sources/graphics/mesa/src/gallium/drivers/r300/driinfo_r300.h`
- **Purpose:** Registers r300-specific DRI config options in debug section.
- **Important symbols/config:** `OPT_BOOL` macro prefixing options with `r300_`; includes `r300_debug_options.h`.
- **Dependencies:** DRI config macros (`DRI_CONF_*`), option list file.
- **Integration role:** Exposes runtime toggles (e.g., HyperZ/ZMASK behavior) through Mesa config system.
- **Risks:** Macro indirection can hide naming mismatches if option keys drift.
- **Study notes:** Track this with `r300_debug_options.h` and any option reads in screen/context init.

## `sources/graphics/mesa/src/gallium/drivers/r300/meson.build`
- **Purpose:** Build manifest for the r300 Gallium driver static library and dependency export.
- **Important symbols/config:** `files_r300`, `r300_nir_algebraic_c` custom target, `libr300`, `driver_r300`.
- **Dependencies:** NIR python generator, LLVM, `mesautil`, NIR, xmlconfig, `libradeonwinsys`.
- **Integration role:** Central compilation/link wiring and defines `-DGALLIUM_R300`.
- **Risks:** File list drift can silently omit new source files; generated algebraic source is a build-time dependency hotspot.
- **Study notes:** When adding compiler passes/shader code, update both source list and generator deps.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_blit.c`
- **Purpose:** Implements clear, blit, copy, decompress, and MSAA resolve paths.
- **Important symbols/config:** `r300_blitter_begin/end`, `r300_clear`, fast-clear eligibility (`r300_fast_zclear_allowed`, `r300_hiz_clear_allowed`, CBZB/CMASK paths), `r300_decompress_zmask*`, `r300_resource_copy_region`, `r300_blit`.
- **Dependencies:** Gallium `util_blitter`, framebuffer/texture state from `r300_context`, HyperZ/CMASK feature requests via winsys, emit/flush atoms.
- **Integration role:** Bridges high-level Gallium operations to r300-specific fast paths and state/atom dirtying.
- **Risks:** Hardware-specific edge cases (e.g., RV530 zmask limit), state save/restore correctness around queries/render conditions, format reinterpretation for compressed/depth-stencil copies.
- **Study notes:** Core performance/robustness file; follow interactions with `r300_emit_*clear`, `r300_hyperz.c`, and texture cache invalidation logic.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_cb.h`
- **Purpose:** Macros for building in-memory command-buffer tables (not immediate CS submit).
- **Important symbols/config:** `CB_LOCALS`, `BEGIN_CB/NEW_CB/END_CB`, `OUT_CB*`, `OUT_CB_REG*`, debug-time `cs_count` tracking.
- **Dependencies:** `r300_reg.h`, `malloc`, `memcpy`, debug helpers.
- **Integration role:** Used to prebuild atom state blobs consumed later by CS emission.
- **Risks:** Macro-heavy API can hide bounds errors if `size` math is wrong; allocations need lifecycle discipline.
- **Study notes:** Understand distinction vs `r300_cs.h`: this file is staging tables, not direct packet submission.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_chipset.c`
- **Purpose:** Maps PCI IDs to chip families and derives capability flags.
- **Important symbols/config:** `r300_parse_chipset`, family switch blocks, derived flags (`is_r400/is_r500/is_rv350`, `z_compress`, `has_tcl`, etc.).
- **Dependencies:** `pci_ids/r300_pci_ids.h`, capability constants from `r300_chipset.h`.
- **Integration role:** Foundational capability source used across state emission, shader paths, HyperZ, and feature enablement.
- **Risks:** Unknown PCI ID aborts process; guessed flags (`has_cmask` comments) may be brittle on rare SKUs.
- **Study notes:** Capability correctness is critical; many later conditionals assume these flags are authoritative.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_chipset.h`
- **Purpose:** Declares r300 capability model and chipset-related constants.
- **Important symbols/config:** RAM limits (`R300_HIZ_LIMIT`, `RV530_HIZ_LIMIT`, `PIPE_ZMASK_SIZE`), `enum r300_zmask_compression`, `struct r300_capabilities`.
- **Dependencies:** `util/compiler.h` for types/bool.
- **Integration role:** Shared contract for per-family behavior across driver subsystems.
- **Risks:** Dense capability struct; adding fields requires auditing many feature gates.
- **Study notes:** Read alongside `r300_parse_chipset` to understand default vs derived semantics.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_context.c`
- **Purpose:** Context lifecycle: creation, atom allocation/init, state bootstrap, teardown.
- **Important symbols/config:** `r300_create_context`, `r300_setup_atoms`, `r300_init_states`, `r300_destroy_context`, atom init/alloc macros, `r300_hiz_clear_atom_size`.
- **Dependencies:** winsys context/CS APIs, draw module for SWTCL, upload managers, blitter, shader regalloc, multiple `r300_init_*_functions`.
- **Integration role:** Constructs runtime object graph and initial HW state; wires Gallium vtable callbacks.
- **Risks:** Complex fail-path cleanup; atom size/allocation mismatches can corrupt CS generation; feature ownership release (HyperZ/CMASK) must match acquisition.
- **Study notes:** Best entry point for architecture overview and dirty-atom pipeline setup.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_context.h`
- **Purpose:** Primary internal header: state structures, atom definitions, context fields, helpers, and function prototypes.
- **Important symbols/config:** `struct r300_context`, `struct r300_atom`, many state structs (`r300_dsa_state`, `r300_hyperz_state`, textures, resources), `r300_mark_atom_dirty`, `foreach_atom`.
- **Dependencies:** Gallium core types, draw, uploader, screen definitions, compiler structs.
- **Integration role:** The central contract linking all r300 modules.
- **Risks:** Very broad mutable state surface; order-sensitive atom layout and dirty-range logic can create subtle bugs.
- **Study notes:** Keep this open while reading any `.c`; most cross-file semantics are encoded here.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_cs.h`
- **Purpose:** Macros for immediate command stream submission.
- **Important symbols/config:** `CS_LOCALS`, `BEGIN_CS/END_CS`, `OUT_CS*`, `OUT_CS_RELOC`, `WRITE_CS_TABLE`.
- **Dependencies:** `r300_context.h`, winsys cmdbuf layout, packet macros in `r300_reg.h`.
- **Integration role:** Low-level emission substrate used by `r300_emit.c` and flush paths.
- **Risks:** Macro misuse can under/overrun CS; debug counters only catch issues in debug builds.
- **Study notes:** Pair with `r300_cb.h` to distinguish “build table first” vs “emit now”.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_debug.c`
- **Purpose:** Debug flag registry and RS block dump helper.
- **Important symbols/config:** `r300_debug_options[]`, `r300_init_debug`, `r500_dump_rs_block`.
- **Dependencies:** `util/u_debug.h`, stderr logging.
- **Integration role:** Controls runtime verbosity/features through `RADEON_DEBUG`; supports diagnosing rasterizer setup.
- **Risks:** Option description typo/mismatch can mislead users; verbose logs can be noisy in heavy draws.
- **Study notes:** Useful when tracing register programming and shader compile behavior.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_debug_options.h`
- **Purpose:** Defines DRI-exposed boolean options specific to r300.
- **Important symbols/config:** `nohiz`, `nozmask`, `ieeemath`, `ffmath`; `OPT_BOOL` macro usage contract.
- **Dependencies:** Included via `driinfo_r300.h` with macro predefinition.
- **Integration role:** Declarative option table feeding Mesa config generation.
- **Risks:** Option list is short; behavior depends on consumers elsewhere (not visible here).
- **Study notes:** Verify each key has a corresponding runtime check before assuming effect.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_defines.h`
- **Purpose:** Small shared constant/flag definitions.
- **Important symbols/config:** `R300_MAX_TEXTURE_LEVELS`, `R300_MAX_DRAW_VBO_SIZE`, resource private flags, `R300_INVALID_FORMAT`.
- **Dependencies:** `pipe/p_defines.h`.
- **Integration role:** Shared limits and driver-private resource flags across modules.
- **Risks:** Flag bit assumptions tied to `PIPE_RESOURCE_FLAG_DRV_PRIV`; collisions if upstream changes semantics.
- **Study notes:** Low complexity; important when reasoning about tiling-forced resources and texture descriptors.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_emit.c`
- **Purpose:** Emits dirty atoms/state into Radeon command stream; validates buffers.
- **Important symbols/config:** Many `r300_emit_*` functions, `pack_float24`, query emission, clear packet emission (`hiz/zmask/cmask`), `r300_emit_buffer_validate`, dirty dword estimators.
- **Dependencies:** `r300_cs.h` macros, atom/state structs, shader code structs, winsys buffer validation APIs.
- **Integration role:** Core translation layer from driver state to hardware packets.
- **Risks:** Emission order and size accounting are correctness-critical; chip-family branches (r300/r400/r500) increase bug surface; endian/packing and constant remap paths are fragile.
- **Study notes:** This is the command-stream heart of the driver; study with `r300_context.c` atom setup and `r300_reg.h` register definitions.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_emit.h`
- **Purpose:** Public internal declarations for emit subsystem.
- **Important symbols/config:** Prototypes for all emitters, validation helpers, dword estimators.
- **Dependencies:** `r300_context.h`.
- **Integration role:** Connects state/update modules to emission implementation.
- **Risks:** Interface drift risk if atom prototypes/sizes change without synchronized updates.
- **Study notes:** Good map of emission responsibilities before deep-diving `r300_emit.c`.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_flush.c`
- **Purpose:** Flushes command stream, performs end-of-batch cleanup and HyperZ ownership policy.
- **Important symbols/config:** `r300_flush_and_cleanup`, `r300_flush`, `r300_flush_wrapped`, dirty-atom re-marking, 2-second HyperZ revoke logic.
- **Dependencies:** emit helpers (`r300_emit_hyperz_end`, `r300_emit_query_end`), winsys flush/fence APIs, time API.
- **Integration role:** Batch boundary manager; ensures post-flush state is ready for next draw.
- **Risks:** Time comparison logic around HyperZ revocation is subtle; forced decompression during revoke can trigger extra flushes and fence handling complexity.
- **Study notes:** Important for hangs/perf regressions and query/HyperZ interactions.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_fs.c`
- **Purpose:** Fragment shader pipeline: semantic analysis, TGSI/NIR translation, RC compilation, code buffer emission, shader variant selection.
- **Important symbols/config:** `r300_shader_read_fs_inputs`, `r300_fragment_program_get_external_state`, `r300_translate_fragment_shader`, `r300_emit_fs_code_to_buffer`, `r300_pick_fragment_shader`, dummy shader fallback.
- **Dependencies:** TGSI/NIR tooling, Radeon compiler backend (`rc_*`, `r3xx_compile_fragment_program`), texture/sampler external state, emit packing helpers.
- **Integration role:** Converts frontend shaders to hardware-specific microcode/state payloads and caches variants by external compare state.
- **Risks:** Complex compile/fallback paths, variant explosion by compare/swizzle state, legacy backend limits (inst/temp/constants) can fail unexpectedly.
- **Study notes:** Key file for shader correctness/performance; understand RC constant handling and r300 vs r500 divergence.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_fs.h`
- **Purpose:** Fragment-shader data model and public helper declarations.
- **Important symbols/config:** `struct r300_fragment_shader_code`, `struct r300_fragment_shader`, depth/write-all inline helpers.
- **Dependencies:** TGSI scan info, Radeon code structures, shader semantics.
- **Integration role:** Shared shader object contract used by compile, emit, and state validation paths.
- **Risks:** Ownership of linked variant list (`next`) and `error/cb_code` memory must be managed carefully (cleanup code not shown here).
- **Study notes:** Read before `r300_fs.c` to track lifetime and variant semantics.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_hyperz.c`
- **Purpose:** Computes and updates HyperZ and ZTOP enable/disable policy based on current render state.
- **Important symbols/config:** `r300_update_hyperz_state`, `r300_update_hyperz`, `r300_update_ztop`, HiZ function derivation/validity checks.
- **Dependencies:** DSA state, fragment shader properties, query state, framebuffer depth resource metadata.
- **Integration role:** Encodes safety/performance rules for compressed depth/HiZ acceleration.
- **Risks:** Rule interactions are hardware-sensitive; wrong enablement causes corruption/hangs, over-disabling hurts performance.
- **Study notes:** Pair with clear/decompress code in `r300_blit.c` and HyperZ emission in `r300_emit.c`.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_public.h`
- **Purpose:** Minimal external API for creating r300 `pipe_screen`.
- **Important symbols/config:** `r300_screen_create`.
- **Dependencies:** `radeon_winsys`, `pipe_screen_config`.
- **Integration role:** Entry point used by loader/frontends to instantiate this Gallium driver.
- **Risks:** Very small surface; ABI stability depends on surrounding Mesa interfaces.
- **Study notes:** Useful only as top-level linkage point; real behavior lives in screen/context implementation files.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_query.c`
- **Purpose:** Implements occlusion and GPU-finished query lifecycle and conditional rendering.
- **Important symbols/config:** `r300_create_query/destroy_query`, `r300_begin_query/end_query`, `r300_get_query_result`, `r300_render_condition`, `r300_set_active_query_state`, `r300_resume_query/stop_query`.
- **Dependencies:** query packet emission (`r300_emit_query_*`), winsys buffer/fence map/wait, context skip-rendering flag.
- **Integration role:** Connects Gallium query API to hardware counters and drives conditional rendering behavior used by draw/blit paths.
- **Risks:** Query state conflicts (`query_current` singleton), buffer rewind heuristic, wait/non-wait map semantics can impact correctness/latency.
- **Study notes:** Cross-check with blitter begin/end logic, which temporarily suspends queries for transparent utility operations.

