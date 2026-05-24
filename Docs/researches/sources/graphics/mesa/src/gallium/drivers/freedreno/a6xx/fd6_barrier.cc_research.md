# Research: sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_barrier.cc

Source group: `group-021042-59c72640c7ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_barrier.cc`
- **Purpose:** Implements A6xx+ barrier/flush policy, mapping Gallium `texture_barrier`/`memory_barrier` flags to deferred batch barrier bits and concrete CP events/packets.
- **Important symbols/config:** `fd6_emit_flushes<CHIP>()`, `add_flushes()`, `fd6_texture_barrier()`, `fd6_memory_barrier()`, `FD6_*` flush flags; A7xx-only `FD6_BLIT_CLEAN_CACHE` and `FD6_INVALIDATE_CCHE` handling.
- **Dependencies:** `freedreno_batch/context`, `fd6_emit` (`fd6_event_write`, packet helpers), Gallium barrier enums.
- **Integration role:** Barrier bits are accumulated on the active batch (`ctx->batch_nondraw` preferred), then consumed later via `fd6_barrier_flush()` before draw/compute execution.
- **Risks:** Ordering is hardware-sensitive (CCU must clean before invalidate); indirect-draw firmware quirks require conditional `WAIT_FOR_ME`; sampler texture barrier forces full flush for correctness in GMEM paths.
- **Study notes:** Good anchor for “why barrier bit is set” vs “when packet is emitted”; cross-read with `fd6_draw.cc`/`fd6_compute.cc` where `fd6_barrier_flush()` is called.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_barrier.h`
- **Purpose:** Declares barrier flag bitfield and helper APIs.
- **Important symbols/config:** `enum fd6_flush`, `fd6_emit_flushes<CHIP>()`, inline `fd6_barrier_flush()` (emit+clear), `fd6_barrier_init()`.
- **Dependencies:** `freedreno_batch.h`, `freedreno_context.h`, `fd6_pack.h`.
- **Integration role:** Common contract between producers of barrier bits (draw/compute/blit/const paths) and emit-time consumers.
- **Risks:** Flags are split across low bits (cache/CCU ops) and high bits (wait ops); misuse can silently under/over synchronize.
- **Study notes:** Keep this enum open while reading other files; it is the synchronization vocabulary for this driver slice.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_blend.cc`
- **Purpose:** Builds blend state objects and per-sample-mask variants, translating Gallium blend/logicop into A6xx register streams.
- **Important symbols/config:** `blend_func()`, `__fd6_setup_blend_variant<CHIP>()`, `fd6_blend_state_create/delete`; `mrt_blend`, `reads_dest`, dither disable on A7xx+.
- **Dependencies:** Gallium blend structs, util blend helpers, `fd6_pack` register encoders, `fd_crb` ringbuffer builder.
- **Integration role:** Produces cached stateobj consumed by emit group `FD6_GROUP_BLEND`; also computes metadata (`reads_dest`, write mask) used by LRZ logic.
- **Risks:** Wrong `reads_dest`/MRT mask decisions can break LRZ correctness; chip-specific differences (A8xx SP MRT blend regs, A7xx dither behavior).
- **Study notes:** Variant cache strategy is simple linear search over `util_dynarray`; sample-mask normalization is in header helper.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_blend.h`
- **Purpose:** Blend state/variant data model and lookup helpers.
- **Important symbols/config:** `fd6_blend_variant`, `fd6_blend_stateobj`, `fd6_blend_variant()` template (mask-normalized variant reuse).
- **Dependencies:** `freedreno_context.h`, `freedreno_util.h`, Gallium state headers.
- **Integration role:** Public interface for emit code to fetch or lazily create the correct hw blend variant.
- **Risks:** Variant explosion is mitigated only by sample-mask masking; still dynamic allocation in hot path on first-seen masks.
- **Study notes:** `all_mrt_write_mask` and `reads_dest` fields are later consumed by LRZ calculations in `fd6_emit.cc`.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_blitter.cc`
- **Purpose:** Implements CP_BLIT (2D path) for clears, blits, resolves, LRZ/UBWC maintenance, and format-rewrite fallbacks.
- **Important symbols/config:** Capability checks (`ok_format`, `ok_dims`, `can_do_blit`), emit helpers (`emit_setup`, `emit_blit_*`), high-level ops (`fd6_clear_buffer/texture/surface`, `fd6_resolve_tile`, `fd6_blit`).
- **Dependencies:** Freedreno batch/resource/fence/trace, `fd6_barrier`, `fd6_emit`, `fd6_resource`, format utilities.
- **Integration role:** Fast-path for copy/clear/resolve integrated with batch tracking, query updates, and explicit post-op flushes.
- **Risks:** Many hardware constraints (alignment, max width, UBWC flags, MSAA limits, format reinterpretation); fallback correctness is critical for depth/stencil/compressed/snorm cases.
- **Study notes:** This file encodes a lot of “quirk knowledge” (NaN behavior, Z24 fallback on a630, indirect format rewrites); useful for debugging CTS copy/clear failures.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_blitter.h`
- **Purpose:** Declares blitter init and reusable CP_BLIT helper APIs used outside the generic blit path.
- **Important symbols/config:** `fd6_blitter_init<CHIP>()`, `fd6_tile_mode_for_format()`, `fd6_clear_lrz`, `fd6_clear_surface`, `fd6_resolve_tile`.
- **Dependencies:** `freedreno_context.h`, `fd6_pack.h`, Gallium state types.
- **Integration role:** Connects blitter services to context init and GMEM code paths.
- **Risks:** Misuse of low-level helpers without required setup/flush sequencing can corrupt CCU/cache state.
- **Study notes:** Header comment distinguishes CP_BLIT use from `CP_EVENT_WRITE::BLIT` style paths.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_compute.cc`
- **Purpose:** Compute pipeline setup and dispatch (`launch_grid`) for A6xx+ with shader variant creation, state emit, and direct/indirect execution.
- **Important symbols/config:** `cs_program_emit*`, `fd6_launch_grid<CHIP>()`, instrlen workaround, driver/user const emission, `CP_EXEC_CS` vs `CP_EXEC_CS_INDIRECT`.
- **Dependencies:** IR3 shader infra, `fd6_const`, `fd6_emit`, `fd6_barrier`, tracepoints, Gallium compute state hooks.
- **Integration role:** Registers compute callbacks in context and emits compute-specific state groups plus synchronization before dispatch.
- **Risks:** Hardware quirks (threadsize source, instrlen bug workaround), indirect dispatch synchronization, and variant lazy-init race handled via static mutex.
- **Study notes:** Compare with draw path for barrier usage and dirty-group logic; compute uses immediate `CP_SET_MODE` in emit path.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_compute.h`
- **Purpose:** Defines compute CSO wrapper and init entrypoint.
- **Important symbols/config:** `struct fd6_compute_state` (`hwcso`, cached variant `v`, prebuilt `stateobj`), `fd6_compute_init<CHIP>()`.
- **Dependencies:** Gallium context types, IR3 forward types.
- **Integration role:** Shared state container between compute CSO lifecycle and dispatch hot path.
- **Risks:** Cached `v/stateobj` lifetime must align with CSO delete and shader cache semantics.
- **Study notes:** Minimal header; real behavior is in `fd6_compute.cc` and `fd6_emit.cc`.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_const.cc`
- **Purpose:** Emits constants/UBOs/driver params for graphics and compute, with preamble-based vs inline-constant paths.
- **Important symbols/config:** `fd6_emit_const_user/bo`, `fd6_emit_ubos`, `fd6_build_user_consts`, `fd6_build_driver_params`, `fd6_emit_cs_driver_params`, `wait_mem_writes()`.
- **Dependencies:** IR3 const analysis/builders, uploader APIs, `fd6_barrier` flags, `fd6_emit` stage mapping.
- **Integration role:** Produces draw-state objects for constant data and driver params; compute path emits constants directly into command stream.
- **Risks:** Dual-path logic (preamble UBO vs ST6 constants) can desync if base indices/alloc info are wrong; indirect parameter copies require explicit memory-write waits.
- **Study notes:** Key place to understand how shader compiler const allocation maps to CP packets and UBO descriptors.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_const.h`
- **Purpose:** Declares constant/driver-param emit/build APIs for graphics and compute.
- **Important symbols/config:** `fd6_build_tess_consts`, `fd6_user_consts_cmdstream_size`, `fd6_build_user_consts`, `fd6_build_driver_params`, compute const emit helpers.
- **Dependencies:** `fd6_emit.h`.
- **Integration role:** Shared interface used by draw emit (`fd6_emit.cc`) and compute dispatch (`fd6_compute.cc`).
- **Risks:** Template parameterization by `PIPELINE` and `CHIP` means call sites must match correct pipeline variant.
- **Study notes:** Use as function map when tracing constant emission flow.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_context.cc`
- **Purpose:** A6xx context construction/destruction and core callback wiring; initializes subsystems and state-dirty mapping.
- **Important symbols/config:** `fd6_context_create/destroy`, `setup_state_map()`, `fd6_set_framebuffer_state()`, vertex element state creation/deletion.
- **Dependencies:** Almost all A6xx modules (`draw`, `compute`, `gmem`, `texture`, `program`, `query`, `image`, `barrier`, `blitter`), common freedreno context init.
- **Integration role:** Central composition point that binds Gallium API hooks to fd6 implementations and allocates persistent BO/stateobjs.
- **Risks:** Ordering-sensitive init overrides (`image_init`, then `barrier_init`), resource lifetime complexity, and large dirty-map correctness surface.
- **Study notes:** `setup_state_map()` is the key dependency graph between Gallium dirty bits and fd6 state groups.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_context.h`
- **Purpose:** Defines A6xx context extension data, descriptor-set caches, LRZ state representation, and control-buffer layout.
- **Important symbols/config:** `fd6_context` fields (VSC buffers, control BO, preambles, program cache ptrs, bindless descriptor sets), `fd6_lrz_state`, `fd6_control`.
- **Dependencies:** `freedreno_context/resource`, IR3 shader/descriptor, `fd6_hw/pack`.
- **Integration role:** Shared runtime state backing draw/compute/emit/blitter paths.
- **Risks:** Large mutable state with cache invalidation requirements (`fd6_descriptor_set_invalidate`), plus BO lifetime and seqno synchronization.
- **Study notes:** `control_mem`/`seqno` ties directly to event-write fence semantics in `fd6_emit.h`.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_draw.cc`
- **Purpose:** Draw submission path covering direct/indirect/indexed/XFB modes, program selection, state emission, and fast-clear policy.
- **Important symbols/config:** `draw_type` enum, `draw_emit*`, `draw_vbos<>` templates, `get_program_state()`, `fd6_clear()`, `fd6_update_draw()`.
- **Dependencies:** `fd6_emit`, `fd6_program`, `fd6_barrier`, `fd6_vsc`, `fd6_blitter`, IR3 cache, streamout resources.
- **Integration role:** Main graphics execution path that converts Gallium draw calls into CP draw packets with correct state groups and synchronization.
- **Risks:** Indirect draw packet variants are firmware-sensitive; state dirty/group logic and multi-draw loops are correctness-critical; LRZ/clear interactions can regress depth behavior.
- **Study notes:** Excellent file to trace full draw lifecycle: key derivation -> state groups -> barrier flush -> packet emit.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_draw.h`
- **Purpose:** Declares draw subsystem init.
- **Important symbols/config:** `fd6_draw_init<CHIP>()`.
- **Dependencies:** `freedreno_draw.h`, `fd6_context.h`.
- **Integration role:** Hook point called from context creation.
- **Risks:** None locally; behavior entirely in implementation.
- **Study notes:** Thin API surface by design.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_emit.cc`
- **Purpose:** Central state emission engine for graphics/compute, static register restore, cache/CCU mode setup, LRZ/scissor/blend/const/texture group assembly.
- **Important symbols/config:** `fd6_emit_3d_state`, `fd6_emit_cs_state`, `fd6_emit_gmem_cache_cntl`, `fd6_emit_static_regs`, `fd6_emit_restore`, helper builders (`build_lrz`, `build_prog_fb_rast`, `build_prim_mode`, etc.).
- **Dependencies:** Nearly all state modules (`blend/const/program/texture/zsa/rasterizer/image/compute`), tracepoints, screen props/magic registers.
- **Integration role:** Executes dirty-group to command-stream translation and restores hardware baseline at command buffer boundaries.
- **Risks:** Heavily chip-conditional register programming; LRZ validity logic is subtle; wrong static register init/restore sequence can cause cross-process state leakage or hangs.
- **Study notes:** Treat as the “state orchestration core”; pair with `fd6_emit.h` for group semantics and packet utilities.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a6xx/fd6_emit.h`
- **Purpose:** Declares state-group model, emit context structs, packet/event helper inlines, and major emit API entrypoints.
- **Important symbols/config:** `enum fd6_state_id`, `fd6_state`/`fd6_state_emit`, `fd6_emit` struct, `fd6_event_write`, `fd6_cache_inv`, `fd6_lrz_inv`, `fd6_set_render_mode`, shader-stage mapping helpers.
- **Dependencies:** `fd6_context.h`, `fd6_program.h`, format tables, GPU event tables, IR3 interfaces.
- **Integration role:** Shared contract used by draw/compute/blitter/const code to build and emit command streams consistently.
- **Risks:** Group enable masks and ordering are foundational; incorrect helper use can break synchronization or program state routing.
- **Study notes:** Start here to decode terminology used across all A6xx source files (`group`, `stateobj`, `CP_SET_DRAW_STATE`, event sequencing).

