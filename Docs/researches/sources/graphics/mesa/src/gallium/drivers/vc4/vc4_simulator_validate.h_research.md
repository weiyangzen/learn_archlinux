# Research: sources/graphics/mesa/src/gallium/drivers/vc4/vc4_simulator_validate.h

Source group: `group-021156-ce005a295ed9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qpu_disasm.c`
- Purpose: Converts encoded VC4 QPU 64-bit instructions into readable assembly strings for logs/debugging.
- Important symbols/configuration: Opcode/signal/pack/unpack lookup tables, `DESC()` bounds-safe formatter, `print_alu_src()`, `print_alu_dst()`, `print_add_op()`, `print_mul_op()`, `print_load_imm()`, `vc4_qpu_disasm*()`.
- Dependencies: `vc4_qpu.h`/`vc4_qpu_defines.h` field macros and enums; Mesa `log_stream`.
- Integration role: Used by compile/schedule/validate debug paths (`vc4_dump_program`, scheduler dumps, validation failures).
- Risks: Table drift vs enum definitions can silently print `"???"`; special register naming differs by file A/B and is easy to misread during debugging.
- Study notes: Good reference for immediate encoding semantics and how packed/unpacked modifiers are expected to print.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qpu_emit.c`
- Purpose: Lowers QIR instructions into queued QPU instructions, then finalizes shader stream (thread end, stage-specific signals, validation).
- Important symbols/configuration: `queue()`, `fixup_raddr_conflict()`, `setup_for_vpm_read()`, `set_last_dst_pack()`, `handle_r4_qpu_write()`, `vc4_generate_code_block()`, `vc4_generate_code()`.
- Dependencies: QIR (`vc4_qir.h`), QPU builders/bitfields (`vc4_qpu.h`), register allocation output, scheduler (`qpu_schedule_instructions`), validator (`vc4_qpu_validate`).
- Integration role: Core backend emission stage between IR/regalloc and final machine code submission.
- Risks: Strong implicit contracts (reserved `ra14/rb14`, unpack/pack legality, VPM FIFO sequencing, thread-end hazards) enforced mostly by asserts.
- Study notes: Start with `switch (qinst->op)` to map each QOP to emitted sequences and side effects on condition flags/signals.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qpu_schedule.c`
- Purpose: DAG-based list scheduler that enforces hardware hazards and tries to pair ADD/MUL operations into single QPU instructions.
- Important symbols/configuration: `schedule_node`, `schedule_state`, forward+reverse dependency construction, `choose_instruction_to_schedule()`, latency model (`waddr_latency()`), `emit_thrsw()`, branch target patching.
- Dependencies: `util/dag`, QPU helpers (`qpu_merge_inst`, field macros), QIR blocks/uniform arrays.
- Integration role: Consumes per-block queued instructions from emit stage and produces final ordered `c->qpu_insts` plus uniform reorder.
- Risks: Heuristic latency (notably TMU=100) is approximate; branch delay slots are NOP-filled; wrong dependency modeling can create invalid or underperforming schedules.
- Study notes: Understand WAR edge handling (`pre_remove_head`) and scoreboard checks (`reads_too_soon_after_write`) first.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qpu_validate.c`
- Purpose: Debug-build validator for VC4 QPU instruction restrictions from hardware spec.
- Important symbols/configuration: `vc4_qpu_validate()`, `fail_instr()`, helpers for read/write detection, checks for thread-end rules, scoreboard timing, SFU/R4 hazards, rotate constraints, threaded FS constraints.
- Dependencies: QPU bitfield macros, `qpu_inst_is_tlb()`, disassembler for error dumps.
- Integration role: Final safety gate in codegen (`vc4_generate_code`) to catch backend/scheduler regressions.
- Risks: Compiled out in non-`MESA_DEBUG` builds; a few areas are marked TODO/partial, so not all hardware constraints are exhaustively modeled.
- Study notes: Use this file as executable documentation of VC4 hazard rules.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_query.c`
- Purpose: Implements Gallium query API for VC4 perf counters and minimal non-HW query behavior.
- Important symbols/configuration: `struct vc4_query`, `v3d_counter_names[]`, `vc4_create_batch_query()`, `vc4_begin_query()`, `vc4_end_query()`, `vc4_get_query_result()`, `vc4_query_init()`.
- Dependencies: VC4 perfmon ioctls (`CREATE/DESTROY/GET_VALUES`), context flush/wait paths, Gallium pipe query interfaces.
- Integration role: Wired into `pipe_screen`/`pipe_context` when `has_perfmon_ioctl` is available.
- Risks: Only one active perfmon per context; mixed HW/non-HW batch queries are rejected; non-HW query path returns zeroed results by design.
- Study notes: Query IDs are `PIPE_QUERY_DRIVER_SPECIFIC + index` and map directly into `events[]`.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_register_allocate.c`
- Purpose: Allocates QIR temps to VC4 physical sources/register files under many hardware-specific constraints.
- Important symbols/configuration: `vc4_regs[]` universe, register classes (`reg_class_*`), class bitmask filtering, selector callback preferring `r4` then accumulators then A/B files, `vc4_register_allocate()`.
- Dependencies: `util/register_allocate`, QIR liveness (`qir_calculate_live_intervals`), VC4 opcode semantics.
- Integration role: Produces `temp_registers[]` mapping consumed directly by QPU emission.
- Risks: O(n²) interference build for temps; threaded FS class restrictions can fail allocation; strict coupling with emitter assumptions (reserved `addr==14`).
- Study notes: Follow per-instruction class-bit pruning (R4 writes, packs/unpacks, THRSW, ROT_MUL) to understand allocation failures.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_reorder_uniforms.c`
- Purpose: Renumbers uniform reads in QIR so reads are sequential and each logical fetch is consumed exactly once.
- Important symbols/configuration: `qir_reorder_uniforms()`, `uniform_index` remap table, rewrite of `inst->src[i].index`, rebuild of `c->uniform_data` and `c->uniform_contents`.
- Dependencies: QIR instruction walk and compile object uniform arrays.
- Integration role: Decouples optimization/code motion from VC4’s auto-incrementing uniform read behavior.
- Risks: Relies on invariant that two uniform refs in one instruction are same original uniform (asserted); realloc failure handling is not explicit.
- Study notes: Distinguish this IR-level canonicalization from scheduler-time uniform array reordering.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_resource.c`
- Purpose: Full VC4 resource lifecycle: allocation, tiling layout, mapping/unmapping, sharing/import/export, debug dumping, shadow resource maintenance.
- Important symbols/configuration: `vc4_resource_bo_alloc()`, `vc4_map_usage_prep()`, transfer map/unmap, `vc4_setup_slices()`, `vc4_resource_create_with_modifiers()`, `vc4_resource_from_handle()`, `vc4_flush_resource()`, shadow texture/index helpers.
- Dependencies: Gallium transfer/resource helpers, VC4 BO/ioctl layer, tiling helpers, renderonly scanout interop, blit path.
- Integration role: Memory/data-plane backbone used by virtually all drawing/upload/interop flows.
- Risks: Sync correctness around map/discard/flush is subtle; modifier/stride/import mismatches can hard-fail; tiled map path copies through temp buffers with extra memory cost.
- Study notes: `vc4_setup_slices()` is the key for mip offsets/stride/tiling decisions and shared-resource constraints.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_resource.h`
- Purpose: Declares VC4 resource/transfer structs and resource subsystem entry points.
- Important symbols/configuration: `struct vc4_resource`, `struct vc4_resource_slice`, `writes` and `initialized_buffers` tracking, inline helpers `vc4_surface_get_offset()`/`vc4_surface_get_tiling()`.
- Dependencies: `vc4_screen.h`, packet definitions, Gallium transfer types.
- Integration role: Shared contract between resource, context, draw, and state setup code.
- Risks: Consumers must honor assumptions on slice offsets/cubemap stride and `writes` counter semantics.
- Study notes: Useful quick map of what per-resource metadata exists at runtime.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_screen.c`
- Purpose: Creates/destroys VC4 `pipe_screen`, probes kernel features, advertises caps/formats/modifiers, and wires driver callbacks.
- Important symbols/configuration: `vc4_debug_options`, `vc4_screen_create()`, `vc4_init_shader_caps()`, `vc4_init_screen_caps()`, format support checks, dmabuf modifier query paths, chip version probing.
- Dependencies: DRM ioctls/caps, Gallium screen APIs, VC4 context/resource/fence initialization.
- Integration role: Top-level driver bootstrap and capability surface exposed to Mesa/Gallium frontends.
- Risks: Capability/format whitelists are manual and can drift from hardware reality; behavior depends strongly on probed feature bits and ioctl availability.
- Study notes: Track where `screen->has_*` flags are set here and consumed across resource/query/shader paths.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_screen.h`
- Purpose: Defines global VC4 screen state, feature flags, debug bits, and public screen-level declarations.
- Important symbols/configuration: `struct vc4_screen`, `VC4_DBG()` macro, debug flag constants, `VC4_MAX_MIP_LEVELS`, `VC4_MAX_TEXTURE_SAMPLERS`.
- Dependencies: Gallium screen, renderonly, threading/list/slab utilities.
- Integration role: Central shared state header for most VC4 driver modules.
- Risks: Lock-protected structures (`bo_cache`, `bo_handles`) require disciplined access patterns across modules.
- Study notes: Read with `vc4_screen.c` to match field initialization/ownership/lifetime.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_simulator.c`
- Purpose: Implements VC4 ioctl behavior on non-VC4 hosts using simpenrose, including BO tracking, CL submission, and memory mirroring.
- Important symbols/configuration: Global `sim_state`, per-fd `vc4_simulator_file`, per-BO `vc4_simulator_bo`, ioctl dispatcher `vc4_simulator_ioctl()`, pin/unpin copy-in/out, shader BO validation, dump support.
- Dependencies: `USE_VC4_SIMULATOR`, simpenrose, DRM backends (i915/amdgpu/dumb), VC4 CL validation shim.
- Integration role: Development/test backend enabling VC4 driver execution without native VC4 hardware.
- Risks: Intentional persistent global memory, synchronous wait simplifications, limited ioctl support, and BO size/layout assumptions for import paths.
- Study notes: The key mental model is dual storage per BO (host GEM + simulator memory) with copies at submit boundaries.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_simulator_validate.h`
- Purpose: Userspace compatibility shim to compile/reuse kernel-style VC4 CL validation logic in simulator builds.
- Important symbols/configuration: Kernel-like macros/types (`kmalloc`, `BUG_ON`, bitmap helpers), minimal DRM object structs, `drm_gem_cma_create()` and `vc4_cl_validate()` declarations.
- Dependencies: `vc4_context.h`, `vc4_qpu_defines.h`, standard C headers.
- Integration role: Bridges simulator code with validator code that expects kernel interfaces.
- Risks: Macro/type divergence from upstream kernel semantics can hide or introduce simulator-only behavior differences.
- Study notes: Treat as ABI adaptation glue, not core validation logic itself.

