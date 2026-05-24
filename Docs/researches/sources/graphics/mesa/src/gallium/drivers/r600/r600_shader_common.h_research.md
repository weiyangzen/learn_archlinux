# Research: sources/graphics/mesa/src/gallium/drivers/r600/r600_shader_common.h

Source group: `group-021108-6f767395a6a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/src/gallium/drivers/r600/r600_query.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r600/r600_query.c)
- **Purpose:** Full query subsystem for r600 Gallium: software queries, hardware query buffer management, predication, suspend/resume, result reads (CPU and GPU-side), and query metadata exposure to Gallium clients.
- **Important symbols/config:** `r600_query_sw_*`, `r600_query_hw_*`, `winsys_id_from_type`, `r600_query_hw_ops`, `R600_MAX_STREAMS`, `R600_QUERY_HW_FLAG_NO_START`, `R600_QUERY_HW_FLAG_BEGIN_RESUMES`, `r600_driver_query_list`.
- **Dependencies:** Winsys (`query_value`, `buffer_map`, `buffer_wait`), command submission/event helpers (`radeon_emit`, `r600_gfx_write_event_eop`, reloc emits), Gallium query APIs, TGSI text parser for the compute reduction shader.
- **Integration role:** Wires into context/screen hooks via `r600_query_init` and `r600_init_screen_query_functions`; bridges front-end query API to hardware events/counters and to driver-specific diagnostics.
- **Risks:** heavy reliance on fence/status-bit conventions; possible divide-by-zero sensitivity in rate-style queries if time delta is zero; silent query disablement on buffer allocation/map failure; complex shader-based `get_result_resource` path is fragile to state-save/restore mistakes.
- **Study notes:** Track the two result paths separately: CPU map accumulation (`r600_query_hw_get_result`) vs compute shader accumulation (`r600_query_hw_get_result_resource`). Also follow query lifetime through `active_queries` + suspend/resume for mid-command-buffer flush behavior.

### [sources/graphics/mesa/src/gallium/drivers/r600/r600_query.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r600/r600_query.h)
- **Purpose:** Public/internal query interface definitions for r600: enums, object layouts, ops vtables, hardware query buffer model, and perf-counter framework declarations.
- **Important symbols/config:** `R600_QUERY_*` enum block, `r600_query_ops`, `r600_query_hw_ops`, `r600_query`, `r600_query_hw`, `r600_query_buffer`, `r600_perfcounters`, `r600_qbo_state`.
- **Dependencies:** Gallium query/result types, threaded context query wrapper (`threaded_query`), `r600_resource`, list infrastructure, perf-counter implementation files.
- **Integration role:** Contract layer consumed by `r600_query.c` and perfcounter modules; defines the stable query type IDs and function signatures used by context/screen setup.
- **Risks:** Enum ordering/value stability matters for driver-specific query IDs and userspace expectations; ops pointers imply strict lifetime/ownership discipline.
- **Study notes:** Read this before `r600_query.c` to map which fields are control-plane (`flags`, `num_cs_dw_*`) vs data-plane (`buffer.results_end`, `result_size`).

### [sources/graphics/mesa/src/gallium/drivers/r600/r600_sfn.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r600/r600_sfn.cpp)
- **Purpose:** NIR-to-r600 shader compilation entry for the SFN backend (translate, optimize, schedule, assemble, and fill `r600_shader` metadata).
- **Important symbols/config:** `r600_finalize_nir`, `r600_shader_from_nir`, RAII `MallocPoolRelease`, `r600::Shader::translate_from_nir`, `r600_schedule_shader`, `r600::Assembler`.
- **Dependencies:** NIR infrastructure, SFN backend modules (`sfn_*`), r600 ISA/pipe types, TGSI dump utilities for failure diagnostics.
- **Integration role:** Called by shader creation flow to produce executable bytecode and shader metadata, including GS copy shader generation and stage-specific flags.
- **Risks:** Hard `assert(0)` on critical translation/lowering failures (debug-hostile behavior in production debug builds); backend assumes NIR lowering invariants are satisfied.
- **Study notes:** The pipeline is clone NIR -> lower/optimize -> translate -> schedule -> assemble; failures can occur at each boundary, so debug flags are essential for triage.

### [sources/graphics/mesa/src/gallium/drivers/r600/r600_sfn.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r600/r600_sfn.h)
- **Purpose:** C/C++ boundary header exposing SFN entry points.
- **Important symbols/config:** `r600_finalize_nir`, `r600_shader_from_nir`, `extern "C"` guards.
- **Dependencies:** `r600_pipe.h`, `r600_shader.h`, `pipe/p_screen.h`.
- **Integration role:** Minimal API surface used by C-side shader management (`r600_shader.c`) to invoke C++ SFN compilation.
- **Risks:** ABI/signature mismatch risk across C/C++ boundary if structs/functions drift.
- **Study notes:** Treat as thin bridge; all real behavior lives in `r600_sfn.cpp`.

### [sources/graphics/mesa/src/gallium/drivers/r600/r600_shader.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r600/r600_shader.c)
- **Purpose:** Core shader lifecycle and legacy bytecode generation utilities: create/destroy pipe shaders, serialize/store bytecode BOs, build vertex fetch shaders, and generate GS copy shaders.
- **Important symbols/config:** `r600_pipe_shader_create`, `store_shader`, `r600_pipe_shader_destroy`, `r600_create_vertex_fetch_shader`, `generate_gs_copy_shader`, `r600_get_lds_unique_index`.
- **Dependencies:** TGSI/NIR conversion and scanning, bytecode builder/disassembler, stage-state update functions (`evergreen_update_*`, `r600_update_*`), allocator/suballocator helpers.
- **Integration role:** Main bridge from Gallium shader selectors to hardware-ready program/state; orchestrates backend output (`r600_shader_from_nir`) with register/config programming.
- **Risks:** Complex mixed IR path (TGSI and NIR) with many cleanup branches; manual bytecode construction for fetch/copy shaders is hardware-quirk-heavy; one notable API smell is `generate_gs_copy_shader` returning `0` on allocation failure.
- **Study notes:** Follow `r600_pipe_shader_create` first (it is the control hub), then deep-dive `r600_create_vertex_fetch_shader` and `generate_gs_copy_shader` for low-level emission logic.

### [sources/graphics/mesa/src/gallium/drivers/r600/r600_shader.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r600/r600_shader.h)
- **Purpose:** Shader object definition and public helpers for r600 shader handling.
- **Important symbols/config:** `struct r600_pipe_shader`, `r600_create_vertex_fetch_shader`, `eg_get_interpolator_index`, `generate_gs_copy_shader`, static asserts on input/output limits.
- **Dependencies:** `r600_pipe.h`, `r600_shader_common.h`.
- **Integration role:** Shared interface between compilation code, draw state setup, and shader variant management.
- **Risks:** Variant chaining (`next_variant`) and auxiliary shader ownership (`gs_copy_shader`) require strict destruction order.
- **Study notes:** Use together with `r600_shader_common.h` to understand what metadata compilation populates and state upload consumes.

### [sources/graphics/mesa/src/gallium/drivers/r600/r600_shader_common.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r600/r600_shader_common.h)
- **Purpose:** Shared data model for r600 shaders: IO descriptors, atomics, compiled shader metadata, and shader-key specialization bits.
- **Important symbols/config:** `r600_shader_io`, `r600_shader`, `r600_shader_atomic`, `union r600_shader_key`, `R600_SHADER_MAX_INPUTS/OUTPUTS`.
- **Dependencies:** Bytecode and atomic headers plus Mesa shader enums.
- **Integration role:** Common contract used across compiler, state emitters, and runtime binding paths; key structure drives variant specialization.
- **Risks:** Bitfield-based key layout is compiler/ABI sensitive (though typically internal); many flags imply high coupling between compiler output and state programming.
- **Study notes:** Map key bits (`ps/vs/tes/tcs/gs`) to branch points in shader creation and stage-state update functions.

### [sources/graphics/mesa/src/gallium/drivers/r600/r600_sq.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r600/r600_sq.h)
- **Purpose:** Large register/packet field macro header for r600/evergreen SQ instruction encoding and decoding.
- **Important symbols/config:** `S_/G_/C_` bitfield macros for CF/ALU/VTX/TEX words, opcode/value constants, fetch mode constants, RAT operation constants.
- **Dependencies:** Consumed by assembler/bytecode emit paths (`r600_asm`, shader emit code); no runtime logic by itself.
- **Integration role:** Fundamental encoding vocabulary that lets compiler/assembler produce valid hardware words.
- **Risks:** Macro-only interface has no type safety; easy to misuse shifts/masks or mix generation-specific constants; correctness bugs here are catastrophic but hard to debug.
- **Study notes:** Learn the naming pattern first: `S_` set-field, `G_` get-field, `C_` clear-mask. Then focus on subsets actually used by current emission paths (CF + ALU + VTX).

