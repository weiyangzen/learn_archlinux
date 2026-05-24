# Research: sources/graphics/mesa/src/gallium/drivers/crocus/crocus_defines.h

Source group: `group-021010-10982b7a2d4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_batch.c`
- **Purpose:** Core batchbuffer lifecycle and submission path (`execbuffer2`), including validation list/relocs, BO tracking, sync fences, flush/reset, and hang recovery.
- **Important symbols/config:** `BATCH_RESERVED`, `crocus_init_batch`, `crocus_use_bo`, `emit_reloc`, `crocus_grow_buffer`, `submit_batch`, `_crocus_batch_flush`, `crocus_batch_prepare_noop`.
- **Dependencies:** i915 DRM UAPI (`DRM_IOCTL_I915_GEM_EXECBUFFER2`, reset stats), `crocus_bufmgr` BO/context APIs, `crocus_fence`/fine-fence, Mesa util dynarray/hash/set, optional batch decoder.
- **Integration role:** Central synchronization point between draw/clear/blorp emitters and kernel execution; enforces inter-batch BO hazards and carries context-loss signaling back to `crocus_context`.
- **Risks:** BO index tracking is heuristic across multiple active batches; grow-buffer BO “transmutation” is subtle and brittle; submit failure path aborts on persistent error; shadow-copy mode adds copy coherence complexity.
- **Study notes:** Trace path `crocus_command_reloc`/`crocus_state_reloc` → `submit_batch`; inspect inter-batch hazard logic in `crocus_use_bo`; review `-EIO` context replacement behavior.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_batch.h`
- **Purpose:** Batch data model and inline command/state allocation helpers.
- **Important symbols/config:** `MAX_BATCH_SIZE`, `MAX_STATE_SIZE`, `BATCH_SZ`, `STATE_SZ`, `struct crocus_batch`, `crocus_require_command_space`, `crocus_get_command_space`, `crocus_require_statebuffer_space`, reloc flag aliases.
- **Dependencies:** i915 exec object/reloc structs, decoder hooks, dynarray, fence/fine-fence and bufmgr types.
- **Integration role:** Shared contract used by command emitters (draw/blorp/blt/clear) and submit logic.
- **Risks:** Limit constants directly affect flush/grow frequency; `RELOC_32BIT` is intentionally inverted semantics (easy to misuse); `no_wrap` correctness is critical during complex emits.
- **Study notes:** Read with `crocus_batch.c`; focus on command-vs-state space ownership and syncobj/fence list semantics.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_blit.c`
- **Purpose:** Implements Gallium blit/copy hooks with routing across BLT (older gens), BLORP, or util_blitter fallback.
- **Important symbols/config:** `crocus_blitter_begin`, scissor/mirror helpers (`apply_mirror`, `apply_blit_scissor`), `crocus_blorp_surf_for_resource`, `tex_cache_flush_hack`, `crocus_blit`, `crocus_copy_region`.
- **Dependencies:** util_blitter, BLORP API, Crocus resource aux/prepare/finish helpers, batch flush/hazard checks.
- **Integration role:** High-level copy/scale/resolve frontend that translates Gallium `pipe_blit_info` into hardware-appropriate paths.
- **Risks:** Gen-specific fallback matrix is complex; depth/stencil split handling has many branches; cache-flush workaround for redescribed surfaces is targeted and may miss edge reinterpret cases.
- **Study notes:** Follow decision tree by GPU gen and resource type; examine per-aspect loop and aux usage transitions for correctness.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_blorp.c`
- **Purpose:** GenX BLORP backend hooks for state streaming, reloc emission, and execution wrapping.
- **Important symbols/config:** `stream_state`, `blorp_emit_reloc`, `blorp_surface_reloc`, `blorp_alloc_binding_table`, `crocus_blorp_exec`, `genX(crocus_init_blorp)`.
- **Dependencies:** BLORP genX exec layer, batch/state allocators, cache flush helpers, URB setup paths.
- **Integration role:** Adapter layer between BLORP generic operations (blits/clears/resolves) and Crocus batch/state infrastructure.
- **Risks:** `batch->no_wrap` section assumes bounded emissions; broad dirty-bit invalidation after BLORP must stay aligned with state upload code; several hooks are stubs/dummy.
- **Study notes:** Inspect pre/post cache operations and dirty-bit skip masks; verify relocation path differences for state buffer on older gens.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_blt.c`
- **Purpose:** Gen4/5 BLT-engine command emission for copy/blit fast paths.
- **Important symbols/config:** `emit_copy_blt`, `crocus_emit_blt`, `validate_blit_for_blt`, `blt_set_alpha_to_one`, `genX(crocus_init_blt)`.
- **Dependencies:** GenX command macros (`XY_SRC_COPY_BLT`, `XY_COLOR_BLT`), ISL tiling helpers, resource layout/format helpers.
- **Integration role:** Optional fast path used by `crocus_blit.c`/copy-region on old hardware before BLORP/util fallback.
- **Risks:** Strict HW constraints (tiling, pitch alignment, max extents) and chunking logic; only enabled for `GFX_VER <= 5`; format/tile rejection leads to fallback sensitivity.
- **Study notes:** Useful for debugging legacy hardware copy failures; compare rejection conditions with fallback behavior.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_bufmgr.c`
- **Purpose:** Full GEM buffer manager: BO allocation/reuse, mapping policies, import/export, lifetime, and HW context management.
- **Important symbols/config:** `bucket_for_size`, `bo_alloc_internal`, BO cache/zombie handling, `crocus_bo_map_*`, `crocus_bo_wait`, `crocus_create_hw_context`/`clone`/`destroy`, `crocus_bufmgr_get_for_fd`.
- **Dependencies:** i915 DRM ioctls, `intel_gem` helpers, atomic/list/hash utilities, virtio mapping support.
- **Integration role:** Foundational memory/context service used by batch submission, resource management, and interop paths.
- **Risks:** External/shared handle lifetime is delicate; CPU/WC/GTT mapping coherence rules are complex; cache purging/reuse heuristics can cause subtle performance/correctness issues.
- **Study notes:** Map decision flow (`can_map_cpu`) and BO state transitions (live → cache/zombie → close) are key to understanding stalls and corruption reports.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_bufmgr.h`
- **Purpose:** Public BO/bufmgr API and `struct crocus_bo` contract.
- **Important symbols/config:** `struct crocus_bo` fields (`gtt_offset`, `index`, `kflags`, map pointers, sharing flags), map flag macros, alloc/map/wait/import/export/context-priority APIs.
- **Dependencies:** Gallium map flags, util atomics/lists, i915 priority constants.
- **Integration role:** Shared interface across batch, resources, and interop; defines invariants consumed by relocation/submission code.
- **Risks:** `bo->index` is global and acknowledged as imperfect with multiple batches; `crocus_bo_unmap` no-op may hide expectations of explicit unmap behavior.
- **Study notes:** Cross-check `kflags`/`index` usage in batch relocation logic and external sharing transitions.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_clear.c`
- **Purpose:** Implements clear operations (framebuffer, texture, RT, depth/stencil) with fast-clear heuristics and BLORP fallback.
- **Important symbols/config:** `can_fast_clear_color/depth`, `convert_fast_clear_color`, `fast_clear_color/depth`, `clear_color`, `clear_depth_stencil`, context hook installers.
- **Dependencies:** BLORP clear ops, resource aux-state tracking, HiZ operations, format conversion utilities, conditional-render predicate state.
- **Integration role:** Bridges Gallium clear hooks to resource-aware aux/resolve workflows and batch synchronization.
- **Risks:** Fast-clear color/depth value changes trigger cross-slice resolves (expensive and correctness-critical); conditional rendering intentionally blocks fast clears in some modes; `clear_depth_stencil` hook body is effectively stubbed (`return` early).
- **Study notes:** Track aux-state transitions (`CLEAR`, `RESOLVED`, etc.) and where end-of-pipe sync is required around fast clears.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_context.c`
- **Purpose:** Context creation/destruction, callback wiring, reset reporting, sample positions, and batch/context bootstrap.
- **Important symbols/config:** `crocus_create_context`, `crocus_destroy_context`, `crocus_lost_context_state`, `crocus_get_device_reset_status`, `genX_call` dispatch macro.
- **Dependencies:** Initializes blit/clear/program/resource/flush/perfquery modules, BLORP init, batch init, uploader/slab utilities.
- **Integration role:** Top-level orchestrator connecting Gallium `pipe_context` lifecycle to Crocus subsystems.
- **Risks:** Multiple early-failure returns during creation require careful cleanup paths; reset status is consumed while recreating hw contexts (report-once behavior).
- **Study notes:** Understand initialization order (workaround BO, genX state init, batch init) and lost-context dirtying behavior.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_context.h`
- **Purpose:** Central driver state/header: dirty flags, predicate/cache/pipe-control enums, shader/context structs, and cross-module prototypes.
- **Important symbols/config:** `CROCUS_DIRTY_*`, `CROCUS_STAGE_DIRTY_*`, `pipe_control_flags`, `crocus_predicate_state`, `struct crocus_context`, shader/cache structs, binding table helpers.
- **Dependencies:** Pulls in most Crocus subsystems plus BLORP, Gallium, compiler, screen/resource interfaces.
- **Integration role:** Primary internal ABI for state tracking and module coordination.
- **Risks:** High coupling and large mutable state surface; dirty-bit definitions must stay synchronized with upload/emit code; legacy/TODO comments indicate technical debt.
- **Study notes:** Use as the “map” before reading draw/state upload files; dirty-bit groups are essential for reasoning about re-emission behavior.

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_defines.h`
- **Purpose:** Hand-maintained hardware constants not represented via genxml.
- **Important symbols/config:** `MI_PREDICATE` op fields, predicate register addresses (`MI_PREDICATE_*`), `CS_GPR(n)`, `TIMESTAMP_BITS`.
- **Dependencies:** Consumed by command emission and query/predicate logic elsewhere.
- **Integration role:** Low-level constant source for MI predicate and timestamp handling.
- **Risks:** Hardcoded register/bit definitions can drift from generation-specific behavior if not guarded carefully.
- **Study notes:** Reference while reading conditional render and query command emission paths.

