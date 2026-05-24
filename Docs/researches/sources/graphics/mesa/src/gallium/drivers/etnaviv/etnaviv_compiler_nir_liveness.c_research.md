# Research: sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_compiler_nir_liveness.c

Source group: `group-021031-0ad676e235d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/README`
- **Purpose:** High-level usage note for etnaviv Gallium driver deployment modes.
- **Important symbols/config:** Describes two frontends: direct KMS clients (`kmscube`, `weston`) via renderonly path, and Xorg `xf86-video-armada` via `etnaviv_dri.so`.
- **Dependencies:** Kernel KMS device access path, renderonly infra, and X DRI loader path.
- **Integration role:** Documents why the driver has both renderonly integration and classic DRI component expectations.
- **Risks:** Very brief and potentially stale; does not capture newer compositors/Wayland stack nuances.
- **Study notes:** Use this as orientation only; verify current runtime path in `screen/context/loader` code.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_asm.c`
- **Purpose:** Final instruction assembly wrapper with etnaviv-specific validation before ISA packing.
- **Important symbols/config:** `check_uniforms()` enforces one-distinct-uniform source rule; `etna_assemble()` rejects `imm + src2` conflict and enforces opcode width.
- **Dependencies:** `etnaviv_asm.h`, debug logging (`BUG`), util helpers, and `isa_assemble_instruction()` from ISA library.
- **Integration role:** Last step from internal `etna_inst` to 4-dword machine instruction used by shader compiler.
- **Risks:** `BUG()` only logs; if illegal instruction proceeds in non-assert builds, behavior may degrade silently.
- **Study notes:** Correlate with compiler lowering that tries to collapse constants to satisfy one-const hardware limits.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_asm.h`
- **Purpose:** Assembly helper API and inline helpers for swizzles, write masks, and immediate encoding.
- **Important symbols/config:** `ETNA_INST_SIZE=4`, `inst_swiz_compose`, `inst_write_mask_compose`, `etna_rgroup_is_uniform`, immediate constructors (`etna_immediate_float/int`), `etna_assemble(...)`.
- **Dependencies:** `util/u_math.h`, ISA asm headers (`etnaviv/isa/asm.h`), float-to-bits helper `fui`.
- **Integration role:** Shared contract between NIR backend emitters and low-level assembler.
- **Risks:** Immediate assertions (`12 LSB cut`, `20-bit int`) can trap on unsupported constants.
- **Study notes:** Swizzle/write-mask composition is central to virtual sub-register packing used by RA.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_blend.c`
- **Purpose:** Builds and updates hardware blend state from Gallium blend API state.
- **Important symbols/config:** `etna_blend_state_create`, `etna_update_blend`, `etna_set_blend_color`; logic-op gating by `ETNA_FEATURE_LOGIC_OP`; dither disable rules; full-overwrite optimization bits.
- **Dependencies:** Context/screen feature checks, blend factor translation, format description helpers, half-float packing.
- **Integration role:** Converts `pipe_blend_state` + framebuffer formats into PE/PS registers for draw emission.
- **Risks:** Hardcoded magic (`0x000E4000`, dither mode comment) and format-specific heuristics may be fragile across GPU revisions.
- **Study notes:** Track interaction with MRT indexing (`current_rt` compaction) and HALTI5 colormask path.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_blend.h`
- **Purpose:** Blend-state data structures and function prototypes for compiled blend state.
- **Important symbols/config:** `etna_rt_blend_state`, `etna_blend_state`, inline cast helper `etna_blend_state(...)`.
- **Dependencies:** Gallium `p_context/p_state`.
- **Integration role:** Shared header for state creation and state emission/update pipeline.
- **Risks:** Bitfields (`alpha_enable`, etc.) depend on compiler ABI layout assumptions (common but worth awareness).
- **Study notes:** `fo_allowed` flag drives later full-overwrite optimization in update path.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_blt.c`
- **Purpose:** BLT-engine implementation for clear, copy/blit, in-place resolve, mipmap generation, and YUV tiling.
- **Important symbols/config:** `emit_blt_clearimage/copyimage/inplace/genmipmap`, `etna_try_blt_blit`, `etna_clear_blt`, `etna_generate_mipmap_blt`, `etna_emit_yuv_tiler_state_blt`, init hook `etna_clear_blit_blt_init`.
- **Dependencies:** Command stream emit API, resource metadata (TS/levels/layout), format translation helpers, XML register headers.
- **Integration role:** Fast path backend for `pipe_context` clear/blit/mipmap when `use_blt` is enabled.
- **Risks:** Many hardware-specific unknown registers (`UNK*`), asserts around TS copy destination, and strict capability checks may cause frequent fallback or edge-case failures.
- **Study notes:** Key logic is in eligibility filtering in `etna_try_blt_blit`; inspect this first when diagnosing fallback/perf issues.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_blt.h`
- **Purpose:** BLT operation descriptors and public BLT clear/blit init entry.
- **Important symbols/config:** `blt_imginfo`, `blt_clear_op`, `blt_imgcopy_op`, `blt_inplace_op`, `blt_genmipmap_op`.
- **Dependencies:** etnaviv internal reloc/tiling types, DRM IF types.
- **Integration role:** Typed payload contract between high-level clear/blit logic and low-level BLT emitters.
- **Risks:** Packed bitfields and implicit units (bytes-per-pixel, stride, offsets) are easy to misuse.
- **Study notes:** `ts_*` fields encode tile-status compression path; understand these before modifying resolve behavior.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_clear_blit.c`
- **Purpose:** Orchestrates clear/blit/copy fallback stack and resource flush/copy semantics.
- **Important symbols/config:** `etna_blit_save_state`, `etna_blit`, `etna_clear_*` helpers, `etna_copy_resource`, `etna_flush_resource`, `etna_clear_blit_init`.
- **Dependencies:** BLT/RS backends, util_blitter, resource shadowing/age tracking, YUV tiler path, format translation.
- **Integration role:** Main policy layer deciding BLT vs copy-region vs util_blitter/software fallback; also handles shared-resource byte-order fixes.
- **Risks:** Complex shadow resource and flush ordering can cause subtle stale-data bugs; RB swap paths are correctness-critical for external sharing.
- **Study notes:** Start with `etna_blit()` decision flow and `etna_flush_resource()` shared-resource logic for interop issues.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_clear_blit.h`
- **Purpose:** Public declarations for clear/blit subsystem functions.
- **Important symbols/config:** `etna_copy_resource`, `etna_copy_resource_box`, `etna_blit_save_state`, `etna_clear_blit_pack_rgba`, `etna_clear_blit_init`.
- **Dependencies:** Pipe context/resource/box types.
- **Integration role:** Cross-module interface used by context/resource code.
- **Risks:** `rb_swap` behavior is carried out-of-band and easy to overlook at call sites.
- **Study notes:** Keep function contracts aligned with BLT and RS implementations.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_compiler.c`
- **Purpose:** Compiler object lifecycle and NIR compiler options setup based on GPU features.
- **Important symbols/config:** `etna_compiler_create/destroy/get_options`, extensive `nir_shader_compiler_options` toggles, RA setup, disk cache init.
- **Dependencies:** core feature query (`etna_core_has_feature`), NIR options struct, RA and disk cache modules.
- **Integration role:** Central compiler configuration consumed during shader variant compilation.
- **Risks:** Aggressive lowering flags can impact precision/performance; feature-gated behavior must match hardware capabilities.
- **Study notes:** Compare options with actual lowering passes in `etnaviv_compiler_nir.c` to understand end-to-end transformation.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_compiler.h`
- **Purpose:** Core compiler and shader-variant data model plus compile/link APIs.
- **Important symbols/config:** limits (`ETNA_MAX_*`), `etna_compiler`, `etna_shader_variant`, uniform metadata, I/O linkage structs, cache serialization boundary macros.
- **Dependencies:** context/core-info/shader structs, disk cache API, Gallium shader enums.
- **Integration role:** Shared ABI between shader frontend/backend, disk cache, and draw-state linkage.
- **Risks:** Fixed-size limits can reject complex shaders; serialization boundary requires strict struct evolution discipline.
- **Study notes:** `VARIANT_CACHE_*` macros are critical when changing `etna_shader_variant` layout.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_compiler_nir.c`
- **Purpose:** Main NIR-to-etna machine code compilation pipeline with lowering, optimization, emission, assembly, and linking prep.
- **Important symbols/config:** `etna_compile_shader`, `emit_shader`, `lower_alu`, `const_src`, `get_src`, `emit_*`, `etna_link_shader`; extensive NIR pass sequence.
- **Dependencies:** NIR APIs/passes, assembler helpers, RA/liveness, uniform tagging scheme, GPU feature/spec flags.
- **Integration role:** Produces `etna_shader_variant` code/uniform metadata and stage-specific linkage fields consumed by draw emission.
- **Risks:** Highly complex transform pipeline; pass ordering and pass_flags side effects are brittle; uses `abort()` on compile_error.
- **Study notes:** For debugging miscompiles, inspect constant folding/uniform lowering and src-mod lowering stages first.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_compiler_nir.h`
- **Purpose:** Internal compiler backend definitions, pass flags, register model, and emitter/RA/liveness interfaces.
- **Important symbols/config:** `struct etna_compile`, `compile_error`, BYPASS/SRC_MOD pass flags, `real_def/def_for_instr`, reg classes/types/writemasks, emitter prototypes.
- **Dependencies:** NIR internals, etnaviv asm/compiler headers, util logging/macros.
- **Integration role:** Shared internal contract across NIR emit, liveness, and RA translation units.
- **Risks:** Pass flag overloading is subtle; invalid assumptions in `real_def` bypass logic can corrupt liveness/RA.
- **Study notes:** Understanding `real_def` and virtual register typing is key to all backend correctness.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_compiler_nir_emit.c`
- **Purpose:** Maps NIR ALU/TEX/control ops to etna ISA instruction encodings.
- **Important symbols/config:** `etna_ops[]` mapping table, `etna_emit_alu`, `etna_emit_tex`, `etna_emit_jump`, `etna_emit_discard`.
- **Dependencies:** ISA opcode enums and compiler helper functions for immediates/swizzles.
- **Integration role:** Final per-instruction lowering layer used during CFG emission.
- **Risks:** Unmapped ops hit `compile_error`; special-case scalarization/swizzle rules are easy to break for new ops.
- **Study notes:** This file defines semantic mapping correctness; cross-check with ISA docs when adding op support.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_compiler_nir_liveness.c`
- **Purpose:** Computes live ranges for defs via block worklist dataflow over NIR CFG.
- **Important symbols/config:** `etna_live_defs`, `live_def`, `live_map`, sparse bitset `live_in/live_out`.
- **Dependencies:** NIR block worklist utilities, sparse bitset helpers, backend pass flags.
- **Integration role:** Supplies interference data for register allocation.
- **Risks:** Depends on bypass/dead-instr flags being accurate; mistakes can under-report interference and cause register clobbering.
- **Study notes:** Source liveness treatment for constants/sysvals/deref is intentionally special-cased; verify before changing IR lowering.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_compiler_nir_ra.c`
- **Purpose:** Register-class setup and graph-coloring allocation for virtual etna register model.
- **Important symbols/config:** `etna_ra_setup`, `etna_ra_assign`, `etna_ra_finish`, class/type mapping, conflict setup from writemasks, fixed regs for inputs/depth output.
- **Dependencies:** Mesa `register_allocate` library, liveness results, backend reg typing rules.
- **Integration role:** Converts virtual NIR defs into physical etna register assignments consumed by emit path.
- **Risks:** Hardcoded heuristics/classes (including transcendentals and UBO contiguous classes) are correctness/perf sensitive.
- **Study notes:** Fragment register base offset and `REG_FRAG_DEPTH` wrap behavior are non-obvious but intentional.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_context.c`
- **Purpose:** Gallium context lifecycle and primary draw/flush/state-reset orchestration.
- **Important symbols/config:** `etna_context_create/destroy`, `etna_draw_vbo`, `etna_flush`, `etna_reset_gpu_state`, `etna_get_vs/fs`, render-condition handling.
- **Dependencies:** Almost all driver subsystems (state, shader, texture, transfer, query, blit, emit), util helpers/uploader/blitter.
- **Integration role:** Central runtime control path: chooses shader variants, tracks dirty state/resources, emits draws, manages synchronization.
- **Risks:** Large monolithic flow with many feature gates and implicit invariants; errors can manifest as hangs, stale resources, or incorrect shared-buffer ordering.
- **Study notes:** Draw path phases are: validate inputs -> shader key/variant -> state update -> resource tracking -> emit draw -> post-marking.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_context.h`
- **Purpose:** Master context/state structure and shared enums/types used across the driver.
- **Important symbols/config:** `struct etna_context`, dirty bit enum, shader uniform content enum, streamout/index/vertex/constbuf state structs.
- **Dependencies:** resource/tiling/YUV headers, Gallium state types, util slab/framebuffer/suballoc.
- **Integration role:** In-memory state backbone connecting all modules.
- **Risks:** Broad mutable state increases coupling; dirty-bit correctness is critical for both performance and correctness.
- **Study notes:** `blit_rb_swap`, `needs_gpu_state_reset`, and shared-resource tracking flags are key for external buffer interop behavior.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_debug.h`
- **Purpose:** Debug/perf flag definitions and logging/perf macros.
- **Important symbols/config:** `enum etna_dbg`, global `etna_mesa_debug`, macros `DBG_ENABLED`, `DBG`, `BUG`, `perf_debug_*`.
- **Dependencies:** Mesa util debug/log/callback infra.
- **Integration role:** Uniform diagnostic interface across driver modules.
- **Risks:** Debug flags alter behavior (not only logging), so test/perf differences can be significant.
- **Study notes:** `ETNA_DBG_NOCACHE`, `ETNA_DBG_DRAW_STALL`, `ETNA_DBG_NO_TEXDESC` directly influence key execution paths.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_disasm.c`
- **Purpose:** Wrapper around ISA disassembler for etna shader instruction dumps.
- **Important symbols/config:** `etna_disasm`, optional `pre_instr_cb` raw dword printer when `PRINT_RAW`.
- **Dependencies:** external `etnaviv_isa_disasm` API and decode options.
- **Integration role:** Developer tooling for compiler/debug inspection.
- **Risks:** Assertion checks only basic input shape (`sizedwords % 2`), not full instruction alignment expectations.
- **Study notes:** Useful for correlating emitted code from compiler backend with final ISA text.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_disasm.h`
- **Purpose:** Public disassembly API declaration and print flag enum.
- **Important symbols/config:** `enum debug_t { PRINT_RAW }`, `etna_disasm(...)`.
- **Dependencies:** stdint.
- **Integration role:** Shared interface for any module/tests needing shader disassembly.
- **Risks:** Minimal.
- **Study notes:** Keep flags extensible if adding richer disasm modes.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_disk_cache.c`
- **Purpose:** Shader variant disk-cache keying, serialization, storage, and retrieval.
- **Important symbols/config:** `etna_disk_cache_init`, `etna_disk_cache_init_shader_key`, `compute_variant_key`, `store_variant/retrieve_variant`, `etna_disk_cache_store/retrieve`.
- **Dependencies:** Mesa build-id, SHA/BLAKE3 helpers, `nir_serialize`, Mesa `disk_cache` and blob helpers, debug flags.
- **Integration role:** Avoids recompilation by caching compiled `etna_shader_variant` artifacts keyed by NIR + variant key.
- **Risks:** Serialized struct-layout coupling (`VARIANT_CACHE_*`) and manual malloc/free paths are potential compatibility/leak hazards.
- **Study notes:** Shader key hashes normalized serialized NIR (strips unnecessary info), improving isomorphic cache hits.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_disk_cache.h`
- **Purpose:** Disk-cache API declarations for compiler/shader modules.
- **Important symbols/config:** init, shader-key init, retrieve, store function prototypes.
- **Dependencies:** `etnaviv_compiler.h`.
- **Integration role:** Thin boundary between compiler flow and cache implementation.
- **Risks:** API is simple; main risk is mismatch with variant struct evolution.
- **Study notes:** Use alongside compiler variant lifecycle to ensure cached objects are fully initialized.

