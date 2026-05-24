# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_descriptor_set.cc

Source group: `group-020956-fc0e94de48ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_cmd_buffer.h`

- Purpose: Central command-buffer state contract for Turnip Vulkan (render/dispatch state tracking, cache/barrier model, suspend/resume renderpass state, and command emission entry points).
- Important symbols/configuration: `tu_cmd_state`, `tu_cmd_buffer`, `tu_render_pass_state`, `tu_descriptor_state`, `tu_cache_state`, `tu_suspend_resume_state`, `tu_cmd_access_mask`, `tu_cmd_flush_bits`, `tu_stage`, `tu_cmd_ccu_state`; many inline helpers for GMEM offsets, FDM/bin offsetting, and descriptor-state access.
- Dependencies: Pulls in most driver subsystems (`tu_cs`, descriptors, device, images, pass/pipeline/tile/lrz), plus Vulkan state structs embedded in `tu_cmd_state`.
- Integration role: This header is the orchestration boundary between Vulkan recording semantics and low-level packet/flush emission; `.cc` implementations use these structs/enums to decide when/what to emit.
- Risks: Very high state complexity; pointer-bearing suspended-pass fields can become lifetime-sensitive across secondary CBs; cache/flush bit correctness is fragile; dirty-bit aliasing (`BIT(18)` used by both `TU_CMD_DIRTY_VS` and `TU_CMD_DIRTY_DRAW_STATE`) is easy to misuse if assumptions drift.
- Study notes: Read with barrier/flush implementation side-by-side; map enum bits to actual packet emission paths; trace suspend/resume state machine comments carefully since they define merge behavior across command buffers.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_common.h`

- Purpose: Driver-wide foundational header (limits, shared includes, forward declarations, common enums/macros).
- Important symbols/configuration: resource/descriptor limits (`MAX_*`, `MAX_SET_SIZE`-related constants), FDM tuning constants, predicate bits (`tu_predicate_bit`), on-chip timestamp addresses (`tu_onchip_addr`), generation dispatch macros (`TU_GENX`, `TU_CALLX`), and `for_each_layer`.
- Dependencies: Heavy Mesa/Vulkan/freedreno core headers; acts as a transitive include root for many modules.
- Integration role: Normalizes compile-time capabilities and shared conventions across command, descriptor, pipeline, and queue code.
- Risks: Hardcoded limits must track hardware/features; misuse of global constants can silently cap functionality.
- Study notes: Build a quick “limits map” from this file before reading descriptor/cmd code, since many array sizes and alignment rules originate here.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_cs.cc`

- Purpose: Implementation of command-stream buffer management (`tu_cs`) including BO growth, entry tracking, sub-stream allocation, reset/finish, and debug/tracing payload emission.
- Important symbols/configuration: `tu_cs_init*`, `tu_cs_finish`, `tu_cs_reserve_space`, `tu_cs_set_writeable`, `tu_cs_begin_sub_stream_aligned`, `tu_cs_alloc`, `tu_cs_end_sub_stream`, `tu_cs_emit_data_nop`, debug message emitters; IB size clamped by `tu_sanitize_ib_size(0x0fffff)`.
- Dependencies: `tu_cs.h`, BO/suballoc/device helpers, RMV hooks.
- Integration role: Core allocator/emitter substrate used by nearly all GPU packet recording paths; higher-level cmd buffer code depends on its growth/entry semantics.
- Risks: Conditional-exec re-emission across BO boundaries is subtle; external-mode non-grow assumptions are assertion-heavy; partial-failure paths require careful BO lifetime handling.
- Study notes: Understand `start/cur/reserved_end/end` invariants first, then track mode-specific behavior (`GROW`, `EXTERNAL`, `SUB_STREAM`).

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_cs.h`

- Purpose: Public API + inline fast-path emit helpers for command streams and PM4 packet generation.
- Important symbols/configuration: `tu_cs_mode`, `tu_cs`, `tu_cs_entry`, `tu_draw_state`; emit helpers (`tu_cs_emit_pkt4/7`, `tu_cs_emit_ib`, `tu_cs_emit_call`), conditional-exec stack helpers, patchable-state helpers, and C++ packet builders (`tu_pkt`, `tu_crb`, `with_crb`).
- Dependencies: `tu_common.h`, PM4 headers, kernel/header definitions, generated pack headers.
- Integration role: Defines the low-level “language” used by render/compute emit code; enables both raw packet emission and structured register-bunch building.
- Risks: Mixing builder API with raw emission is guarded by assertions but easy to violate during refactors; cond-exec stack depth is fixed (`TU_COND_EXEC_STACK_SIZE=4`); reserve assumptions differ by mode.
- Study notes: Treat this as the primary API contract and `tu_cs.cc` as lifecycle semantics; note architecture-conditioned helpers (`tu_scratch_reg`, descriptor/reg packing interactions).

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_cs_breadcrumbs.cc`

- Purpose: Optional last-resort GPU hang tracing via breadcrumb synchronization between GPU and CPU, with UDP reporting and optional interactive breakpointing.
- Important symbols/configuration: `breadcrumbs_context`; env parsing in `tu_breadcrumbs_init` (`TU_BREADCRUMBS` as `host:port,break=<id>:<hits>`); `tu_cs_emit_sync_breadcrumb` instrumentation.
- Dependencies: sockets/pthreads + `tu_cs`/`tu_device` global BO fields.
- Integration role: Hooks into packet emission to inject wait/write/wait sequences around selected opcodes, forcing deterministic progress reporting.
- Risks: Intentionally stalls GPU waiting for CPU ack (debug-only but intrusive); thread/socket failure handling is minimal; compile-time `TU_BREADCRUMBS_ENABLED 0` means feature is usually off unless changed.
- Study notes: Useful for unrecoverable hang triage; verify build/runtime toggles before expecting behavior.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_descriptor_set.cc`

- Purpose: Full descriptor subsystem implementation: set layout creation/support queries, pool/set alloc/free/reset, descriptor writes/copies, descriptor update templates, pipeline layout hashing, and raw descriptor encoding.
- Important symbols/configuration: `descriptor_size`, `mutable_descriptor_size`, `tu_CreateDescriptorSetLayout`, `tu_GetDescriptorSetLayoutSupport`, `tu_CreateDescriptorPool`, `tu_AllocateDescriptorSets`, `tu_update_descriptor_sets`, `tu_update_descriptor_set_with_template`, `tu_GetDescriptorEXT`; BLAKE3 hashing for pipeline-layout compatibility.
- Dependencies: Vulkan common descriptor helpers, Turnip buffer/image/sampler/BVH code, format/FDL packing, acceleration structure utilities.
- Integration role: Bridges Vulkan descriptor semantics to hardware bindless descriptor memory layout (including dynamic descriptors, immutable samplers, inline UBO blocks, mutable descriptors, subsampled metadata).
- Risks: Complex cross-binding inline-uniform update/copy logic is error-prone; pool fragmentation/offset management differs by pool mode; mutable-descriptor compatibility constraints are strict; one loop in support-check code appears suspicious (`for ... < binding->descriptorType`) and should be validated against upstream intent.
- Study notes: Follow descriptor memory layout math (`offset/size/stride/alignment`) first, then study per-type writer helpers; chip-templated paths (`TU_GENX`) are central to correctness.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_descriptor_set.h`

- Purpose: Descriptor-related type definitions and inline hardware descriptor field manipulators used by implementation code.
- Important symbols/configuration: `MAX_SETS`, `MAX_SET_SIZE`, `TU_POOL_HEAP_OFFSET`; structs for layout/pipeline layout/set/pool/update-template; helpers for immutable sampler lookup; templated descriptor bitfield accessors (`tu_desc_set_*`, `tu_desc_get_*`) with A6xx/A8xx branching.
- Dependencies: `tu_common.h`, VMA heap, Vulkan layout base types, PM4/format tables.
- Integration role: Serves as ABI-like internal schema for descriptor lifecycle and as utility layer for format/address/tile/swatch edits in encoded descriptors.
- Risks: Many architecture-specific bitfield paths must stay synchronized with pack headers/hardware docs; misuse of offsets (bytes vs dwords) can cause silent corruption.
- Study notes: Keep a unit convention cheat sheet (bytes/dwords/texel units) when reading callsites; verify A8xx vs pre-A8xx branches whenever debugging descriptor mismatches.

