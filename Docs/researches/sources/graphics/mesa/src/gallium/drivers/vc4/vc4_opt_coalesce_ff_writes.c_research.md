# Research: sources/graphics/mesa/src/gallium/drivers/vc4/vc4_opt_coalesce_ff_writes.c

Source group: `group-021154-89ec31a7eaef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/.dir-locals.el`
- Purpose: Emacs-local coding style for VC4 driver sources.
- Important config: `indent-tabs-mode=nil`, `tab-width=8`, `c-basic-offset=8`, `c-file-style="stroustrup"`, `fill-column=78`; custom offsets for `innamespace` and `inline-open`.
- Dependencies: Emacs `prog-mode`/`makefile-mode`, cc-mode hooks.
- Integration role: Keeps contributor formatting aligned with Mesa VC4 conventions.
- Risks: Divergence from project-wide formatter/tooling if editors ignore Emacs locals.
- Study notes: Confirms intentional 8-space C indentation and tabs in Makefiles.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/.editorconfig`
- Purpose: Cross-editor indentation policy for VC4 C headers/sources.
- Important config: `indent_style=space`, `indent_size=8` for `*.{c,h}`.
- Dependencies: EditorConfig-aware editors.
- Integration role: Mirrors `.dir-locals.el` style outside Emacs.
- Risks: Limited scope (only C/H), so other file types rely on other conventions.
- Study notes: Reinforces that 8-space indentation is not accidental.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/meson.build`
- Purpose: Build definition for Gallium VC4 static library and dependency export.
- Important symbols/config: `files_libvc4` source list; `vc4_deps`; optional `libvc4_neon` on ARM with `-mfpu=neon -DV3D_BUILD_NEON`; `-DUSE_VC4_SIMULATOR` when `dep_simpenrose` exists; exported `driver_vc4`.
- Dependencies: `libdrm`, `valgrind`, NIR headers/util, Broadcom CLE/V3D libs, Gallium includes.
- Integration role: Produces `libvc4` and declares compile/link interface for upper Gallium targets.
- Risks: Arch-conditional NEON path and simulator define can alter behavior/perf; large explicit source list must stay synchronized.
- Study notes: Good map of module boundaries (kernel UABI, QIR/QPU pipeline, state/resource/job subsystems).

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_blit.c`
- Purpose: VC4 blit implementation with fast-path selection (tile, copy-region, stencil reinterpret, render-blitter, YUV special path).
- Important symbols/config: `vc4_tile_blit`, `vc4_yuv_blit`, `vc4_render_blit`, `vc4_stencil_blit`, top-level `vc4_blit`; dynamic NIR shader builders `vc4_get_yuv_vs/fs`; `vc4_blitter_save`.
- Dependencies: Gallium blitter/copy helpers, NIR builder, VC4 job submission/resource sync APIs.
- Integration role: Central transfer path between textures/surfaces and key fallback dispatcher.
- Risks: Many strict fast-path preconditions (tiling/stride/format/alignment); mutable `info->mask` sequencing is correctness-critical; stencil reinterpretation depends on format hacks.
- Study notes: Execution order matters: YUV -> tile -> copy_region -> stencil -> render; unsupported leftovers log error.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_bufmgr.c`
- Purpose: BO lifecycle management (alloc/import/export/map/wait/cache/purge/stats).
- Important symbols/config: `vc4_bo_alloc`, `vc4_bo_from_cache`, `vc4_bo_last_unreference_locked_timed`, `vc4_bo_open_*`, `vc4_bo_get_dmabuf`, `vc4_bo_map(_unsynchronized)`, `vc4_wait_seqno`, `vc4_bo_wait`; cache aging via `free_time`; optional `DRM_IOCTL_VC4_GEM_MADVISE`.
- Dependencies: DRM ioctls (`CREATE_BO`, `CREATE_SHADER_BO`, `WAIT_BO`, `WAIT_SEQNO`, `GEM_OPEN/CLOSE/FLINK`), PRIME import/export, Mesa hash/list/ralloc utilities.
- Integration role: Shared memory backend for shaders, resources, CL BO references, and synchronization throttling.
- Risks: Concurrency around handle table/cache locking; purgeable BO revival failure path; hard aborts on many ioctl/map failures; stale-cache retention policy affects memory pressure.
- Study notes: Private vs shared BOs drives cache eligibility; simulator path alters map/free behavior.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_bufmgr.h`
- Purpose: Public BO manager interface/types for VC4 driver.
- Important symbols/config: `struct vc4_bo` fields (`handle`, `size`, `last_hindex`, cache list nodes, `private`); inline ref/unref helpers with lock split (`private` fast path vs shared lock path).
- Dependencies: Mesa reference counting, hash table utilities, VC4 QIR types.
- Integration role: Contract used by resource, job, shader, and CL emission code for BO ownership and synchronization.
- Risks: `volatile last_hindex` is intentionally racy optimization; misuse of locked/unlocked unref APIs can corrupt handle table/cache.
- Study notes: Read comments around `last_hindex` and shared BO unref path for threading assumptions.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_cl.c`
- Purpose: Command-list buffer allocation/reset plus BO handle indexing for relocations.
- Important symbols/config: `vc4_init_cl`, `cl_ensure_space`, `vc4_reset_cl`, `vc4_gem_hindex`.
- Dependencies: ralloc resizing, `vc4_bo_reference`, CL helper macros/types from `vc4_cl.h`.
- Integration role: Underpins all BCL/shader-rec/uniform/BO-handle streams in jobs.
- Risks: Correctness relies on synchronized growth and accurate `bo_handles`/`bo_pointers` parallel arrays; stale `last_hindex` fallback search must succeed.
- Study notes: `vc4_gem_hindex` is key to deduplicating GEM handle entries and BO memory accounting.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_cl.h`
- Purpose: Core CL packing API/macros and relocation mechanics for VC4 packet emission.
- Important symbols/config: `struct vc4_cl`, `struct vc4_cl_reloc`, `cl_emit` macro, `cl_start_shader_reloc`, `cl_reloc`, `cl_pack_emit_reloc`, packet naming macros for V3D21.
- Dependencies: Generated packet headers (`kernel/vc4_packet.h`, `v3d_packet_v21_pack.h`), Mesa math/macros.
- Integration role: Shared low-level encoding layer used across draw/emit/job setup.
- Risks: Macro-heavy API is powerful but fragile (alignment, relocation count, implicit state); debug-only relocation assertions vanish in release builds.
- Study notes: Understand distinction between writing offset payload and separate pre-reserved hindex words.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_cl_dump.c`
- Purpose: Human-readable decoder for VC4 CL binaries.
- Important symbols/config: `vc4_dump_cl`, wrappers `vc4_dump_cli`/`vc4_dump_cle`; fixed `devinfo.ver = 21`; stop packets `HALT`/`STORE_MS_TILE_BUFFER_AND_EOF`.
- Dependencies: Broadcom V3D spec/decoder + CLIF dump infra, Mesa log streams.
- Integration role: Debug aid for emitted bin/render CL inspection.
- Risks: Hardcoded spec version can misdecode if packet layout diverges; unknown packet aborts dump early.
- Study notes: `hw_offset` excludes `VC4_PACKET_GEM_HANDLES`, matching hardware stream semantics.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_cl_dump.h`
- Purpose: Public prototypes for CL dump helpers.
- Important symbols/config: `vc4_dump_cli`, `vc4_dump_cle`.
- Dependencies: `<stdbool.h>`.
- Integration role: Decouples dump call sites from implementation.
- Risks: Minimal.
- Study notes: `is_render` parameter currently passed through, useful for future mode-specific decode.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_context.c`
- Purpose: Pipe-context creation, flush behavior, resource invalidation, and teardown.
- Important symbols/config: `vc4_context_create`, `vc4_flush`, `vc4_pipe_flush`, `vc4_texture_barrier`, `vc4_invalidate_resource`, `vc4_context_destroy`.
- Dependencies: draw/state/program/query/resource init modules, uploader/blitter, fence/job subsystems, DRM syncobj API.
- Integration role: Entry point binding Gallium callbacks to VC4 implementations.
- Risks: Partial init failures rely on destroy-path robustness; syncobj/fence lifetime handling must match kernel capabilities.
- Study notes: Temporarily disables shader-db debug during setup; restores after initialization.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_context.h`
- Purpose: Master VC4 driver state/types/prototypes (context, job, shader/state objects, dirty bits).
- Important symbols/config: `VC4_DIRTY_*` flags, `struct vc4_context`, `struct vc4_job`, shader structs (`vc4_compiled_shader`, uniforms, fs inputs), rasterizer/ZSA packed state, helper casts, `vc4_ioctl` abstraction.
- Dependencies: Gallium pipe headers, VC4 DRM uapi, bufmgr/resource/CL/QIR headers.
- Integration role: Central contract linking almost all VC4 modules.
- Risks: Large shared struct surface means tight coupling; dirty-bit correctness is critical to avoid stale hardware state.
- Study notes: Job model captures full tile-based scene state and per-FBO batching.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_draw.c`
- Purpose: Draw/clear command generation and key hardware workarounds.
- Important symbols/config: `vc4_draw_vbo`, `vc4_emit_gl_shader_state`, `vc4_start_draw`, `vc4_hw_2116_workaround`, `vc4_draw_workaround_line_loop_2`, `vc4_clear`, `vc4_draw_init`.
- Dependencies: CL emit helpers, shader update/uniform writing, resource/shadow texture/index helpers, util draw/blitter/uploader.
- Integration role: Main render path translating Gallium draw calls into VC4 BCL + shader records.
- Risks: Multiple HW workaround paths (HW-2116, GFXH-515/SW-5891) are correctness-sensitive; indexed vs drawarrays splitting is complex; OOM throttling heuristics may impact throughput.
- Study notes: Tracks `job->bo_space`, `draw_calls_queued`, and dirty state to decide flushing and shader-state re-emission.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_emit.c`
- Purpose: Emits pipeline state packets to BCL when dirty flags require updates.
- Important symbols/config: `vc4_emit_state`; handles clip window, config bits (including early-Z and oversample masks), packed rasterizer state, viewport packets, flat-shade flags.
- Dependencies: `vc4_context` state structs, CL emit macros/packets.
- Integration role: Shared state emission step called before draw primitives.
- Risks: Viewport/scissor clipping math directly affects draw bounds and tile coverage; incorrect mask logic can trigger HW bugs or wrong rasterization.
- Study notes: Explicitly works around HW-2905 by disabling early-Z in some MSAA cases.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_fence.c`
- Purpose: Fence abstraction on top of VC4 seqno and native sync FD paths.
- Important symbols/config: `struct vc4_fence`, `vc4_fence_finish`, `vc4_fence_create_fd`, `vc4_fence_server_sync`, `vc4_fence_get_fd`, `vc4_fence_context_init`, `vc4_fence_screen_init`.
- Dependencies: libsync, DRM syncobj import/export, Mesa fence hooks.
- Integration role: Synchronization bridge between Gallium API and VC4 kernel mechanisms.
- Risks: Dual mode (seqno vs sync FD) increases edge-case surface; FD ownership/lifetime must remain exact.
- Study notes: Server-sync accumulates incoming fences into `in_fence_fd` for next submit.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_formats.c`
- Purpose: VC4 format capability table and accessors for RT/texture/swizzle behavior.
- Important symbols/config: `vc4_format_table`, `vc4_rt_format_supported`, `vc4_rt_format_is_565`, `vc4_tex_format_supported`, `vc4_get_tex_format`, `vc4_get_format_swizzle`.
- Dependencies: Gallium format metadata and VC4 texture type enums.
- Integration role: Shared source of truth for format support and shader-side swizzle emulation.
- Risks: Incomplete table coverage falls back/unsupported; swizzle mistakes propagate into blending/texturing correctness bugs.
- Study notes: Distinguishes very limited RT formats from broader texture support with shader emulation.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_job.c`
- Purpose: Job creation/tracking, hazard flushing, CL submission to kernel.
- Important symbols/config: `vc4_get_job`, `vc4_get_job_for_fbo`, `vc4_flush_jobs_{reading,writing}_resource`, `vc4_job_submit`, `vc4_submit_setup_rcl_*`, `vc4_job_init`.
- Dependencies: hash tables, CL helpers, bufmgr BO refs, DRM `DRM_IOCTL_VC4_SUBMIT_CL`, optional syncobj, CL dump in debug.
- Integration role: Core scheduler for per-FBO tile jobs and final kernel submit packet assembly.
- Risks: Resource hazard tracking across jobs is subtle; submit surface setup for MSAA/non-MSAA/read-vs-write is error-prone; throttling logic depends on seqno progress.
- Study notes: Submission appends semaphore increment + flush to BCL and populates submit struct from job state.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_nir_lower_blend.c`
- Purpose: Lowers fixed-function blend/logicop/color-mask/sample-coverage behavior into fragment NIR.
- Important symbols/config: `vc4_nir_lower_blend`, `vc4_nir_blend_pipeline`, float/int blend paths (`vc4_do_blending_f/i`), `vc4_logicop`, per-sample MSAA handling via TLB color loads.
- Dependencies: NIR builder/intrinsics, VC4 compile keys (`fs_key`), format swizzle helpers.
- Integration role: Compensates for missing VC4 fixed-function blending hardware.
- Risks: Complex blend-factor/function combinations, sRGB conversion path, and per-sample output logic can introduce subtle color mismatches.
- Study notes: Enables `msaa_per_sample_output` when blending depends on destination in MSAA mode.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_nir_lower_io.c`
- Purpose: NIR IO lowering tailored to VC4 architecture and QIR backend needs.
- Important symbols/config: `vc4_nir_lower_io`; handlers for vertex attr unpacking, FS point-coord lowering, coord-shader output stripping, uniform load scalarization/address fixup.
- Dependencies: NIR builder, Gallium format descriptions/helpers, VC4 compile stage/key data.
- Integration role: Normalizes shader IO before QIR generation and later scalar passes.
- Risks: Attribute format unpack correctness is high-impact; unsupported formats emit warnings and zero substitutes.
- Study notes: Uniform lowering converts offsets to bytes and emits per-component scalar loads.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_nir_lower_txf_ms.c`
- Purpose: Rewrites `nir_texop_txf_ms` into address-computed `nir_texop_txf` reads over MSAA layout.
- Important symbols/config: `vc4_nir_lower_txf_ms`, address math using 32x32 tiles, sample/pixel/subspan/tile offsets, `msaa_width` from compile key texture metadata.
- Dependencies: NIR lowering APIs, VC4 packet constants (`VC4_MAX_SAMPLES`).
- Integration role: Enables MSAA texture fetches on hardware lacking native linear MSAA sampling path.
- Risks: Layout math must exactly match memory tiling; any mismatch causes sampling corruption.
- Study notes: Treats MSAA texture effectively as byte-addressed buffer encoded in tex coordinates.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_opt_algebraic.c`
- Purpose: Algebraic simplification pass for QIR instructions.
- Important symbols/config: `qir_opt_algebraic`; helper predicates (`is_zero`, `is_1f`) and rewrites (add/sub/mul/and/or/rcp/min/max patterns).
- Dependencies: QIR IR helpers, uniform constant metadata.
- Integration role: Early cleanup to expose copy-prop/dead-code opportunities.
- Risks: Must preserve instruction class constraints (e.g., explicit comment about `QOP_ADD` for kernel validation).
- Study notes: Follows MOV chains before constant tests, improving hit rate.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_opt_coalesce_ff_writes.c`
- Purpose: Coalesces producer instructions directly into fixed-function write destinations (VPM/TLB/TMU coords).
- Important symbols/config: `qir_opt_coalesce_ff_writes`; single-block-only; use-count analysis; safety filters for side effects/flags/uniform constraints.
- Dependencies: QIR def-use metadata and instruction classification helpers.
- Integration role: Reduces MOV overhead and register pressure near FF boundaries.
- Risks: Reordering must respect side effects and implicit texture uniform semantics.
- Study notes: Especially avoids folding uniform-using ALU into texture op due to later lowering constraints.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_opt_constant_folding.c`
- Purpose: Simple compile-time constant folding for QIR.
- Important symbols/config: `qir_opt_constant_folding`; currently folds `QOP_SHR` when all sources are constants/uniform immediates.
- Dependencies: QIR uniform constant tracking.
- Integration role: Post-lowering cleanup for generated constant expressions.
- Risks: Narrow opcode coverage limits impact; correctness straightforward but incomplete.
- Study notes: Rewrites folded ops into `QOP_MOV` with a synthesized constant uniform.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_opt_copy_propagation.c`
- Purpose: Local/SSA-aware copy propagation for QIR.
- Important symbols/config: `qir_opt_copy_propagation`, `is_copy_mov`, `try_copy_prop`, `apply_kills`.
- Dependencies: QIR block iteration, def tables, operand/packing semantics.
- Integration role: Shrinks temporary chains and unlocks later DCE.
- Risks: Must preserve unpack/pack constraints, tex/uniform special cases, flag-dependent ops, and `ROT_MUL` accumulator requirements.
- Study notes: Tracks block-local MOV availability plus SSA fallback from global defs.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_opt_dead_code.c`
- Purpose: Dead code elimination for unused SSA temps in QIR.
- Important symbols/config: `qir_opt_dead_code`, `has_nonremovable_reads`, `dce`.
- Dependencies: QIR side-effect analysis, shader input metadata (`vattr_sizes`, `input_slots`).
- Integration role: Removes leftover useless instructions after other optimizations.
- Risks: Some reads cannot be removed (VPM FIFO/simulator constraints, varyings with sentinel slot); may only null destination instead of deleting instruction.
- Study notes: Updates input accounting when removing final VPM reads.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_opt_peephole_sf.c`
- Purpose: Eliminates dead/redundant status-flag (`sf`) updates.
- Important symbols/config: `qir_opt_peephole_sf`, `inst_result_equals`, reverse block walk tracking `sf_live` and `last_sf`.
- Dependencies: QIR flag dependency queries and source comparators.
- Integration role: Reduces unnecessary flag writes and instruction pressure.
- Risks: Conservative assumptions around varying/VPM rereads and block boundaries; no cross-block flag liveness.
- Study notes: Drops later duplicate SF writer when earlier equivalent writer already exists and inputs unchanged.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_opt_small_immediates.c`
- Purpose: Replaces constant uniform operands with encodable QPU small immediates.
- Important symbols/config: `qir_opt_small_immediates`; `qpu_encode_small_immediate`; guards against two small-imms/instruction and `QOP_MIN_NOIMM`.
- Dependencies: QIR uniform metadata, QPU encoding helpers.
- Integration role: Improves instruction encoding efficiency and uniform pressure.
- Risks: Kernel validation constraints explicitly prevent certain substitutions (indirect UBO bound check path).
- Study notes: Skips implicit texture uniform sources to preserve required uniform channel behavior.

### FILE: `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_opt_vpm.c`
- Purpose: Reorders instructions to consume VPM reads directly instead of via temp when safe.
- Important symbols/config: `qir_opt_vpm`; non-fragment and single-block restriction; one-use temp check; side-effect/flag/tex safety checks.
- Dependencies: QIR def-use analysis and instruction movement support.
- Integration role: Reduces temporary traffic around vertex/coord-stage VPM input consumption.
- Risks: VPM FIFO semantics mean each read is single-use; incorrect propagation can desynchronize stream.
- Study notes: Only moves when other instruction sources are independent enough (`temps == 1` heuristic).

