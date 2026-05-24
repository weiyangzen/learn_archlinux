# Research: sources/graphics/mesa/src/amd/vulkan/radv_radeon_winsys.h

Source group: `group-020774-03da85d1f1b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vulkan/radv_query.c`

- **Purpose:** Implements RADV Vulkan query lifecycle end-to-end: pool create/reset/destroy, begin/end for many query types, GPU-side result copy paths, and CPU-side `vkGetQueryPoolResults` fallback/polling.
- **Important symbols/config:** `TIMESTAMP_NOT_READY`, `radv_query_shader()`, per-type shader builders (`build_occlusion_query_shader`, `build_pipeline_statistics_query_shader`, `build_tfb_query_shader`, `build_timestamp_query_shader`, `build_pg_query_shader`, `build_ms_prim_gen_query_shader`), `pipeline_statistics_indices`, query stride constants (`RADV_PGQ_STRIDE`, `RADV_PGQ_STRIDE_EMU`), per-query `uses_emulated_queries/uses_ace/uses_shader_query_buf`.
- **Dependencies:** Deeply tied to command emission and cache control (`radv_cs`, `sid.h`, CP event/write/wait helpers), NIR meta shader infrastructure (`nir_builder`, `radv_meta_nir`), perf counter path (`radv_perfcounter`), queue/gang support (`cmd_buffer->gang`), and BO/winsys VA mapping.
- **Integration role:** Bridges Vulkan query semantics to hardware behavior across gfx generations (GFX6→GFX12), including emulation for NGG/mesh/task counters, ACE follower synchronization, and shader-based result materialization used by `CmdCopyQueryPoolResults*`.
- **Key risks:** Subtle synchronization hazards (flush bits, wait conditions, availability markers), generation-specific paths diverging (GFX11+ vs older), mixed hardware+emulated counter composition errors, and timeout path converting waits into device-lost in `GetQueryPoolResults`.
- **Study notes:** Trace one query type fully (begin/end/copy/get/reset), then compare emulated vs native pipeline-stat and primitive-generated flows; pay attention to where availability is stored (inline high bit vs separate availability buffer).

## `sources/graphics/mesa/src/amd/vulkan/radv_query.h`

- **Purpose:** Declares query pool data model and shared query utilities used by query implementation and other modules.
- **Important symbols/config:** `struct radv_query_pool` (BO, stride, availability offset, mapping pointer, emulation/ACE/shader-query-buf flags), handle casts macro, `radv_get_tdr_timeout_for_ip()`, `radv_write_timestamp()` declaration.
- **Dependencies:** Vulkan common query base (`vk_query_pool.h`), AMD IP taxonomy (`amd_family.h`), and command buffer type coupling.
- **Integration role:** Defines the canonical in-driver layout metadata required by both GPU-copy paths and CPU result decoding.
- **Key risks:** Header comment says “GFX12+” for `uses_shader_query_buf` while `.c` checks `gfx_level >= GFX11`; readers must trust code over stale comment.
- **Study notes:** Keep this struct in sync mentally with `radv_create_query_pool()` stride/size decisions in `.c`; most query bugs reduce to layout mismatch.

## `sources/graphics/mesa/src/amd/vulkan/radv_queue.c`

- **Purpose:** Owns queue submission plumbing: sparse binding submit, normal submit, preamble/postamble generation, ring/scratch/descriptor BO lifecycle, gang (GFX+ACE) orchestration, and perf-counter locking.
- **Important symbols/config:** `radv_update_preamble_cs`, `radv_update_preambles`, `radv_queue_submit_normal`, `radv_create_gang_wait_preambles_postambles`, `radv_create_flush_postamble`, ring emit helpers (`radv_emit_*`), `radv_queue_ring_info` growth logic, `radv_queue_family_to_ring`.
- **Dependencies:** Winsys submission API (`cs_submit`, BO create/map/residency), AC PM4 helpers, shader/ring descriptors, shadow-reg infra, sync objects (`vk_sync_wait/signal`), RMV logging hooks.
- **Integration role:** Central execution coordinator that converts command buffers plus queue state into safe, ordered hardware submissions with correct pre/post synchronization across queue families and GPU generations.
- **Key risks:** Resource lifetime and failure unwinding complexity, chaining order issues (especially gang follower vs leader), secure/TMZ ring allocation mismatches, and subtle state reuse assumptions in preamble cache.
- **Study notes:** Read submit path in this order: preamble update → optional gang update → preamble arrays assembly → CS chaining → `ws->cs_submit`; then inspect fail path cleanup symmetry.

## `sources/graphics/mesa/src/amd/vulkan/radv_queue.h`

- **Purpose:** Declares queue-family model, per-queue runtime state, and public queue helpers.
- **Important symbols/config:** `enum radv_queue_family`, `struct radv_queue_ring_info`, `struct radv_queue_state`, `struct radv_queue`, priority mapping `vk_to_radeon_priority`, ring mapping APIs.
- **Dependencies:** Vulkan queue base (`vk_queue.h`) and winsys types.
- **Integration role:** Contract between queue submit logic, device init/teardown, and command buffer state aggregation.
- **Key risks:** Large mutable `radv_queue_state` makes partial initialization/teardown correctness critical; follower queue state sharing (task rings) requires careful ownership discipline.
- **Study notes:** Pair each field in `radv_queue_state` with where it is allocated, emitted, and destroyed in `radv_queue.c` to understand lifetime guarantees.

## `sources/graphics/mesa/src/amd/vulkan/radv_radeon_winsys.h`

- **Purpose:** Defines RADV↔winsys interface for BOs, command streams, submission, synchronization, and metadata.
- **Important symbols/config:** BO domains/flags/priorities, `struct radeon_winsys_bo`, `struct radv_winsys_submit_info`, and `struct radeon_winsys` vtable (`buffer_*`, `cs_*`, `ctx_*`, `copy_sync_payloads`, etc.).
- **Dependencies:** AC command buffer types, Vulkan sync abstractions, AMD family/IP enums.
- **Integration role:** Hardware/backend abstraction layer that all higher RADV modules (queries, queues, memory tracing) rely on for actual kernel/driver interactions.
- **Key risks:** Semantics are spread across flags and helper inlines (`radv_cs_add_buffer` skips resident BOs); misuse can create invisible sync/memory bugs.
- **Study notes:** Treat this as the ABI surface: understand submit struct fields and BO flags first, then map callsites in `radv_queue.c` and `radv_query.c`.

## `sources/graphics/mesa/src/amd/vulkan/radv_rmv.c`

- **Purpose:** Implements RMV (Radeon Memory Visualizer) tracing: ftrace event ingestion for page-table updates and structured token logging for RADV resource lifecycle events.
- **Important symbols/config:** ftrace path `RADV_FTRACE_INSTANCE_PATH`, trace parser structs (`trace_page_header`, `trace_event_header`, `trace_event_amdgpu_vm_update_ptes`), `radv_memory_trace_init/finish`, token emitters like `radv_rmv_log_*`.
- **Dependencies:** Linux tracing filesystem, RMV common token API, many RADV object types (buffers/images/pipelines/query pools/events), winsys BO VA/domain info.
- **Integration role:** Observability layer that records GPU memory/resource behavior for tooling without affecting core execution logic.
- **Key risks:** Linux-specific I/O assumptions, parser fragility against kernel trace format changes, PID filtering correctness, and lock discipline around token emission.
- **Study notes:** Follow one lifecycle (e.g., query pool create/bind/destroy) through RMV functions to see how resource IDs and virtual addresses are paired.

## `sources/graphics/mesa/src/amd/vulkan/radv_rmv.h`

- **Purpose:** Public declarations for RMV tracing hooks and device-info filling used across the driver.
- **Important symbols/config:** `radv_memory_trace_init/finish`, `radv_rmv_collect_trace_events`, `radv_rmv_fill_device_info`, and the full set of `radv_rmv_log_*` entry points.
- **Dependencies:** RMV common headers and winsys types.
- **Integration role:** Central logging API surface; other subsystems call these hooks at resource allocation/bind/submit/destruction points.
- **Key risks:** Logging coverage gaps if callsites are missed; API growth requires keeping declarations aligned with implementation and call usage.
- **Study notes:** Use this header as an index of traceable resource classes; then grep callsites to assess trace completeness per subsystem.

