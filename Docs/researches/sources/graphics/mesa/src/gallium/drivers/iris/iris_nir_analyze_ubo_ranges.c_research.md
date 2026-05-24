# Research: sources/graphics/mesa/src/gallium/drivers/iris/iris_nir_analyze_ubo_ranges.c

Source group: `group-021049-1a56e6fb20c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_context.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_context.c)
- **Purpose:** Core Iris context lifecycle and hook wiring (`create`, `destroy`, debug/reset callbacks, sample positions, dirty dmabuf tracking).
- **Important symbols/config:** `iris_create_context`, `iris_destroy_context`, `iris_lost_context_state`, `genX_call`, `PIPE_CONTEXT_*` flag handling, threaded context gating.
- **Dependencies:** Gallium `pipe_context`, upload managers (`u_upload_*`), screen vtbl callbacks, batch system, utrace/perf/measure subsystems.
- **Integration role:** Entry point from Gallium into Iris runtime; initializes per-context allocators/state and per-generation init (`init_state/init_blorp/init_query`).
- **Risks:** Partial-init failure paths are numerous; correctness depends on consistent cleanup and vtbl init order; reset recovery relies on broad dirtying (`~0ull`) and gen-specific reset hooks.
- **Study notes:** Track how `dirty`/`stage_dirty` are bootstrapped and reset; inspect interplay with `threaded_context_create` and dmabuf flushing on context flush.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_context.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_context.h)
- **Purpose:** Primary Iris driver state contract: dirty flags, shader keys/data, context struct, and cross-module prototypes.
- **Important symbols/config:** `IRIS_DIRTY_*`, `IRIS_STAGE_DIRTY_*`, `enum pipe_control_flags`, `iris_context`, `iris_compiled_shader`, `iris_uncompiled_shader`, `iris_binding_table`.
- **Dependencies:** Gallium core types, Intel compiler/prog-data structures, BLORP, threaded context, batch/binder/resource/screen modules.
- **Integration role:** Shared ABI across `iris_state`, `iris_draw`, `iris_program`, `iris_pipe_control`, and generation-specific code.
- **Risks:** Many structs are memcmp’d/serialized; padding/bitfields are correctness-critical. Dirty-bit misuse can cause stale GPU state or over-emission.
- **Study notes:** Read alongside `iris_state.c`/`iris_program.c`; map each dirty bit to actual packet emission path.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_defines.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_defines.h)
- **Purpose:** Hardware command/register constants not sourced from genxml.
- **Important symbols/config:** `MI_PREDICATE*` op fields, `MI_PREDICATE_*` registers, `CS_GPR(n)`, `SO_BUFFER_INDEX_0_CMD`.
- **Dependencies:** Used by draw/indirect/predicate paths and command emission logic.
- **Integration role:** Lightweight constants layer bridging generic logic and MI/3D command details.
- **Risks:** Raw opcode/register drift across gens can be dangerous; comments indicate intentional opcode reuse for Gfx12 streamout.
- **Study notes:** Correlate with predicate handling in `iris_draw.c` and command building in genx files.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_disk_cache.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_disk_cache.c)
- **Purpose:** Persist/reload compiled shader variants to/from on-disk cache.
- **Important symbols/config:** `iris_disk_cache_compute_key`, `iris_disk_cache_store`, `iris_disk_cache_retrieve`, `ENABLE_SHADER_CACHE`, build-id + compiler-config cache namespace.
- **Dependencies:** Mesa disk cache/blob APIs, BLAKE3/SHA1, BRW/ELK prog data layouts, shader finalize/upload paths.
- **Integration role:** Reduces compile latency by hydrating in-memory program cache from serialized variants.
- **Risks:** Serialization format tightly coupled to prog_data structs; incompatibility risk if layout changes without key/version changes. Pointer fields must stay zeroed.
- **Study notes:** Compare store/retrieve ordering exactly; verify how `program_string_id` is normalized and restored via upload path.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_draw.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_draw.c)
- **Purpose:** Main draw and compute launch hooks (`draw_vbo`, `launch_grid`) and indirect draw strategy selection.
- **Important symbols/config:** `iris_update_draw_info`, `iris_update_draw_parameters`, `iris_indirect_draw_vbo`, `iris_use_draw_indirect_generation`, binder reservation logic.
- **Dependencies:** Batch/vtbl upload routines, shader update, resolve/flush helpers, predicate registers, uploader buffers.
- **Integration role:** Central execution scheduler from Gallium commands to render/compute batch emission.
- **Risks:** Indirect fallback loops mutate dirty state temporarily; must restore correctly. Predicate register save/restore ordering is fragile.
- **Study notes:** Trace three indirect modes (native indirect, generation shader, CPU-side loop emission) and when each triggers.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_fence.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_fence.c)
- **Purpose:** Fence/syncobj plumbing for flush, wait, signal, import/export FD, and cross-batch dependency insertion.
- **Important symbols/config:** `iris_fence_flush`, `iris_fence_await`, `iris_fence_finish`, `PIPE_FLUSH_DEFERRED`, `DRM_SYNCOBJ_WAIT_FLAGS_WAIT_FOR_SUBMIT`.
- **Dependencies:** DRM syncobj ioctls, batch internals, fine fences, threaded-context unwrap, intel_ds processing.
- **Integration role:** Implements Gallium fence hooks and connects user-visible sync to per-engine batch execution.
- **Risks:** Deferred flush from other contexts is only best-effort; correctness depends on kernel support. Complex ownership around imported syncobj/fine fence lifetimes.
- **Study notes:** Follow fence composition across `IRIS_BATCH_COUNT`; inspect stale wait dependency pruning (`clear_stale_syncobjs`).

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_fence.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_fence.h)
- **Purpose:** Public fence/syncobj declarations and refcount helpers.
- **Important symbols/config:** `struct iris_syncobj`, `iris_syncobj_reference`, context/screen fence init entry points.
- **Dependencies:** `pipe_reference` semantics from Gallium util layer.
- **Integration role:** Shared API used by batch/fine fence/context fence implementations.
- **Risks:** Refcount misuse here propagates into kernel handle leaks or UAF in fence code.
- **Study notes:** Keep this aligned with lifetime behavior in `iris_fence.c` and `iris_fine_fence.c`.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_fine_fence.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_fine_fence.c)
- **Purpose:** Lightweight in-batch sequence fences backed by PIPE_CONTROL immediate writes.
- **Important symbols/config:** `iris_fine_fence_new`, `iris_fine_fence_reset`, seqno wrap handling, PC bits for write+flush.
- **Dependencies:** Upload manager for mapped seqno storage, syncobj from batch signal object, pipe-control emit helper.
- **Integration role:** Enables finer-grained completion checks than end-of-batch syncobj alone.
- **Risks:** Seqno wrap/reset logic must match consumer comparison semantics; incorrect flush bits can lead to false-ready fences.
- **Study notes:** Cross-check with `iris_fine_fence_signaled` read path and where fine fences are attached to `pipe_fence_handle`.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_fine_fence.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_fine_fence.h)
- **Purpose:** Fine fence struct and inline helpers.
- **Important symbols/config:** `struct iris_fine_fence`, `iris_fine_fence_reference`, `iris_fine_fence_signaled`.
- **Dependencies:** Iris state refs/resources + syncobj.
- **Integration role:** Shared fence primitive used by broader fence subsystem.
- **Risks:** `iris_fine_fence_reference` assumes non-null `*dst`/`src` in its current inline form; call-site discipline is critical.
- **Study notes:** Verify all call sites guarantee non-null pointers before reference updates.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_formats.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_formats.c)
- **Purpose:** Pipe-format to ISL-format mapping and capability checks.
- **Important symbols/config:** `iris_format_for_usage`, `iris_is_format_supported`, swizzle rewrites, RGBX→RGBA render fallback, MSAA limit rules.
- **Dependencies:** ISL format/layout capability helpers, Gallium format utilities, device generation info.
- **Integration role:** Governs advertised format support and runtime format/surface-state behavior.
- **Risks:** Format advertising must match real render/sampling paths; mismatch causes API-visible regressions or invalid clears/blends.
- **Study notes:** Focus on special cases: A/LA renderability, RGB 3-component suppression for non-buffer textures, Gfx9 ASTC 5x5 exclusion.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_genx_macros.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_genx_macros.h)
- **Purpose:** Per-generation genxml integration macros and address-combine behavior for Iris batches.
- **Important symbols/config:** `__gen_combine_address`, `iris_emit_cmd`, `iris_pack_command`, `IRIS_BT_OFFSET_SHIFT`, `MI_BUILDER_NUM_ALLOC_GPRS`.
- **Dependencies:** genxml `genX_pack.h`, batch command-space allocators, BO pin/validation helpers.
- **Integration role:** Core infrastructure used by all genX command emission codepaths.
- **Risks:** Address combination must preserve access-domain tracking; wrong shifts/macros can corrupt command streams.
- **Study notes:** Understand constructor helpers (`ro_bo`, `rw_bo`) and why CSO-time pinning is avoided.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_genx_protos.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_genx_protos.h)
- **Purpose:** Multi-include prototype bridge for generation-specialized functions.
- **Important symbols/config:** `genX(init_state/init_blorp/init_query)`, `genX(emit_urb_config)`, indirect generation prototype.
- **Dependencies:** `genX` macro remapping in including translation units.
- **Integration role:** Enforces consistent signatures for per-gen implementations called through dispatch macros.
- **Risks:** Signature drift between prototypes and implementations can silently break multi-gen builds.
- **Study notes:** Read with include pattern in `iris_context.h` to understand emitted symbol sets.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_indirect_gen.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_indirect_gen.c)
- **Purpose:** GPU-side indirect draw command generation via fragment shader + ring BO.
- **Important symbols/config:** `genX(emit_indirect_generate)`, `emit_indirect_generate_draw`, `iris_gen_indirect_params`, `RING_SIZE`, generated command stride/flags packing.
- **Dependencies:** NIR builder + libintel_shaders entrypoint, genxml command macros, binder/null-RT workarounds, batch pinning.
- **Integration role:** Alternative indirect path when native execute-indirect is unsupported or threshold favors generated draws.
- **Risks:** Very state-destructive setup; relies on forcing most dirty bits afterward. Ring sizing/stride math and predicate/base/drawid flag encoding are correctness-critical.
- **Study notes:** Trace lifecycle: ensure shader/ring -> upload params -> emit setup draw -> restore by dirtying; especially Gfx8/9 binding table handling.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_kmd_backend.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_kmd_backend.c)
- **Purpose:** Select kernel backend implementation (`i915` vs `xe`).
- **Important symbols/config:** `iris_kmd_backend_get`, `enum intel_kmd_type`.
- **Dependencies:** Backend provider functions `i915_get_backend`, `xe_get_backend`.
- **Integration role:** Narrow dispatch layer for KMD-specific BO/submit/reset ops.
- **Risks:** Unknown type returns `NULL`; callers must handle gracefully.
- **Study notes:** Pair with backend interface in header and concrete backend files.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_kmd_backend.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_kmd_backend.h)
- **Purpose:** Vtable definition for kernel-mode-driver backend operations.
- **Important symbols/config:** `struct iris_kmd_backend` function pointers (`gem_create`, `batch_submit`, `batch_check_for_reset`, vm_bind/unbind, etc.).
- **Dependencies:** Iris BO/batch/bufmgr types, Intel device/kmd enums, Gallium reset status.
- **Integration role:** Abstracts i915/xe differences behind a common driver-internal API.
- **Risks:** ABI mismatch between callers and backend impls can break allocation/submission semantics.
- **Study notes:** Audit call paths for each pointer to ensure feature parity between i915 and xe backends.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_measure.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_measure.c)
- **Purpose:** Runtime GPU/CPU event measurement snapshots and frame/batch reporting integration.
- **Important symbols/config:** `iris_init_screen_measure`, `_iris_measure_snapshot`, `iris_measure_batch_end`, `INTEL_MEASURE_*` config flags, renderpass CRC hashing.
- **Dependencies:** `intel_measure` subsystem, pipe-control timestamp writes, shader hash extraction, batch lifecycle.
- **Integration role:** Optional instrumentation path for profiling draw/compute events and collecting timing/state metadata.
- **Risks:** Snapshot buffer overflow drops data (warns once). Behavior depends heavily on config (`event_interval`, CPU mode, filters).
- **Study notes:** Understand start/end snapshot pairing and how batch handoff to queued snapshots is synchronized.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_measure.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_measure.h)
- **Purpose:** Measurement data structures and API declarations.
- **Important symbols/config:** `struct iris_measure_batch`, `iris_measure_snapshot` macro guard on `screen->measure.config`.
- **Dependencies:** `intel_measure` types and pipe draw structs.
- **Integration role:** Shared interface between batch/context code and measurement implementation.
- **Risks:** Macro-based conditional call hides side effects; callers must not depend on execution when config is absent.
- **Study notes:** Follow all call sites to see where measurements are injected (draw/compute/batch-end/frame-end).

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_monitor.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_monitor.c)
- **Purpose:** Implements Gallium monitor/AMD_performance_monitor-style metric groups and query objects.
- **Important symbols/config:** `iris_get_monitor_info`, `iris_get_monitor_group_info`, `iris_create_monitor_object`, `iris_get_monitor_result`.
- **Dependencies:** Intel perf config/context/query APIs, render batch for readiness/waits, `PIPE_QUERY_DRIVER_SPECIFIC`.
- **Integration role:** Exposes OA and related counters through Gallium monitor interfaces.
- **Risks:** Assumes all selected counters are in one group; assertion-driven checks may hard-fail debug builds on misuse.
- **Study notes:** Compare monitor path with Intel perfquery path (`iris_performance_query.c`) to avoid duplicative misunderstanding.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_monitor.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_monitor.h)
- **Purpose:** Declarations for monitor metadata/object lifecycle and result retrieval.
- **Important symbols/config:** create/begin/end/get/destroy monitor APIs.
- **Dependencies:** Pipe screen/context query interfaces.
- **Integration role:** Interface consumed by context/screen setup code to register monitor capabilities.
- **Risks:** Opaque object contract means lifetime correctness depends on strict API usage order.
- **Study notes:** Keep aligned with monitor object internal fields in `.c` when extending result formats.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_nir_analyze_ubo_ranges.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_nir_analyze_ubo_ranges.c)
- **Purpose:** Analyze NIR `load_ubo` usage to choose up to 4 push-constant UBO ranges; optionally lower qualifying loads to push-data loads.
- **Important symbols/config:** `iris_nir_analyze_ubo_ranges`, `iris_nir_lower_ubo_ranges`, scoring `2*benefit-length`, GRF-size-aware scaling.
- **Dependencies:** NIR traversal/builder passes, hash table/dynarray utilities, `intel_device_info->grf_size`.
- **Integration role:** Compiler optimization pass influencing constant-buffer packet programming and shader payload efficiency.
- **Risks:** Heuristic can miss global optimum (TODO notes); only handles constant block/offset loads; partial vector handling deliberately lossy for >64 chunks.
- **Study notes:** Validate how Xe2 GRF size scaling is normalized back to legacy 32-byte units for downstream compiler code.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_perf.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_perf.c)
- **Purpose:** Fill Intel perf vtable with Iris-specific BO, flush, and register-write callbacks.
- **Important symbols/config:** `iris_perf_init_vtbl`, OA BO allocator, report-count emitter, batch flush/store-register hooks.
- **Dependencies:** Perf config API, render batch vtbl functions, Iris BO/batch helpers.
- **Integration role:** Adapter layer making generic `intel_perf` query code operate on Iris internals.
- **Risks:** Function pointer casts assume compatible signatures; mismatch could be subtle runtime UB.
- **Study notes:** Trace each callback consumption in `intel_perf` to understand required ordering/side effects.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_perf.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_perf.h)
- **Purpose:** Minimal declaration for perf vtable initialization.
- **Important symbols/config:** `iris_perf_init_vtbl`.
- **Dependencies:** Intel perf headers.
- **Integration role:** Shared include for monitor/perfquery initialization paths.
- **Risks:** Low; primarily interface drift risk.
- **Study notes:** Keep header stable as perf init entry point expands.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_performance_query.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_performance_query.c)
- **Purpose:** Implements Intel perf query Gallium hooks (create/start/end/wait/read metadata/data).
- **Important symbols/config:** `iris_init_perfquery_functions`, `iris_init_perf_query_info`, `iris_perf_query` wrapper with `begin_succeeded`.
- **Dependencies:** Intel perf context/config/query APIs, render batch for readiness checks, Gallium perf query callback slots.
- **Integration role:** GL/Gallium-facing performance query API surface parallel to monitor support.
- **Risks:** Uses `begin_succeeded` guard to avoid invalid end/read; if begin fails frequently, user-facing query behavior may look like empty data.
- **Study notes:** Distinguish query-group metadata path from data collection path; check static asserts locking enum compatibility.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_pipe.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_pipe.h)
- **Purpose:** Small utility for swizzle enum conversion.
- **Important symbols/config:** `pipe_swizzle_to_isl_channel`.
- **Dependencies:** Gallium swizzle enum and ISL channel select enum.
- **Integration role:** Shared helper in format/surface setup codepaths.
- **Risks:** Tiny but fundamental; incorrect mapping corrupts sampled/rendered channels.
- **Study notes:** Mapping is intentionally arithmetic (`(swizzle + 4) & 7`); keep this invariant with enum definitions.

### [sources/graphics/mesa/src/gallium/drivers/iris/iris_pipe_control.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/iris/iris_pipe_control.c)
- **Purpose:** High-level safe emission of PIPE_CONTROL sync/flush/invalidate operations and API barrier hooks.
- **Important symbols/config:** `iris_emit_pipe_control_flush`, `iris_emit_end_of_pipe_sync`, `iris_emit_buffer_barrier_for`, `iris_memory_barrier`, cache-domain bit tables.
- **Dependencies:** Batch cache tracking seqnos/domains, per-gen raw pipe-control emitter (`screen->vtbl.emit_raw_pipe_control`), Gallium barrier flags.
- **Integration role:** Critical memory ordering/caching correctness layer across render/compute/buffer hazards.
- **Risks:** Domain/seqno logic is subtle; wrong bit selection can cause stale reads, corruption, or hangs. Compute special-case stall sequence must remain generation-correct.
- **Study notes:** Study with `iris_bo` domain tracking and batch seqno updates; this file encodes core coherency model for Iris.

