# Research: sources/graphics/mesa/src/gallium/drivers/r600/r600_pipe_common.h

Source group: `group-021107-95d150a737a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_isa.h`
- **Purpose:** Defines the logical ISA model for r600-class GPUs: ALU/FETCH/CF op IDs, capability flags, per-chip opcode tables, and lookup helpers.
- **Important symbols/config:**
  - `enum alu_op_flags`, `fetch_op_flags`, `cf_op_flags` encode scheduling/semantics (slot constraints, predication, LDS, compare type, etc.).
  - `struct alu_op_info`, `fetch_op_info`, `cf_op_info` hold name/opcode/flags metadata.
  - `enum r600_chip_class` and `struct r600_isa` support forward and reverse opcode mapping.
  - Inline helpers like `r600_isa_alu_opcode` and `r600_isa_cf_by_opcode` enforce validity via `assert`.
- **Dependencies:** `amd_family.h`, `util/u_debug.h`, and runtime table implementations elsewhere (`r600_isa_init`, `r600_isa_*` accessors).
- **Integration role:** Core contract between shader bytecode generation/decoding and hardware-specific opcode encodings; created/destroyed in context lifecycle.
- **Risks:** Large manual opcode/flag inventory can drift from hardware tables; assert-based guards catch invalid use only in debug-style flows.
- **Study notes:** Trace one op end-to-end: symbolic op define -> table entry -> inline opcode lookup -> packet emission site.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_opcodes.h`
- **Purpose:** Hardware bitfield packing/unpacking macros plus numeric opcode constants for R600 vs EG/CM encodings.
- **Important symbols/config:**
  - Field macros: `R600_S_*`, `R600_G_*`, `EG_S_*`, `EG_G_*`.
  - Opcode constant families: `V_SQ_CF_*`, `V_SQ_ALU_WORD1_OP2/OP3_*`, `EG_*`, `CM_*`.
  - `BC_INST` / `CTX_INST` choose R600 vs EG variant by `gfx_level`.
- **Dependencies:** Consumed by bytecode emit/encode paths; tightly coupled to ISA metadata in `r600_isa.h`.
- **Integration role:** Lowest-level constant source for writing instruction words into command streams.
- **Risks:** Heavy duplication and chip-specific exceptions (reserved/remapped ops) increase maintenance error risk.
- **Study notes:** Compare one opcode across R600 and EG namespaces to understand generation-switch logic.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_perfcounter.c`
- **Purpose:** Implements performance counter query infrastructure (enumeration, grouping, batch query creation, emission, result accumulation).
- **Important symbols/config:**
  - Lookup helpers: `lookup_counter`, `lookup_group`.
  - Query internals: `r600_pc_group`, `r600_pc_counter`, `r600_query_pc`.
  - Emit paths: `r600_pc_query_emit_start/stop` program selectors and read counters across SE/instance dimensions.
  - Env-driven behavior: `RADEON_PC_SEPARATE_SE`, `RADEON_PC_SEPARATE_INSTANCE`.
- **Dependencies:** `r600_query` HW query framework, `r600_perfcounters` block callbacks (`emit_select`, `emit_read`, `get_size`, etc.), screen info (`max_se`).
- **Integration role:** Bridges Gallium driver-query API and GPU block-specific counter programming.
- **Risks:** Group compatibility constraints (shader-group mixing) can fail query creation; dynamic naming/allocation paths must remain consistent with group math.
- **Study notes:** Follow `r600_create_batch_query` in two passes: selector collection/grouping, then result-layout mapping.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_pipe.c`
- **Purpose:** r600 driver’s primary screen/context creation/destruction and capability initialization.
- **Important symbols/config:**
  - Lifecycle: `r600_create_context`, `r600_destroy_context`, `r600_screen_create`.
  - Capability setup: `r600_init_shader_caps`, `r600_init_compute_caps`, `r600_init_screen_caps`.
  - Debug/env controls: `R600_DEBUG`, `R600_DEBUG_COMPUTE`, `R600_DUMP_SHADERS`, `R600_HYPERZ`.
  - Chip-level switches for R600/R700 vs EVERGREEN/CAYMAN.
- **Dependencies:** Common layer (`r600_pipe_common.*`), ISA layer (`r600_isa_*`), state/BLT/video/compute modules.
- **Integration role:** Top-level assembly point wiring function tables, hardware generation behaviors, and aux context.
- **Risks:** Large generation/family condition matrix is brittle; mis-gated caps can expose unsupported features.
- **Study notes:** Inspect fail-path cleanup discipline in `r600_create_context` and cap gating tied to `family`/DRM version.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_pipe.h`
- **Purpose:** Main private header for r600 driver state, constants, packet helpers, and cross-module declarations.
- **Important symbols/config:**
  - Cache/flush flags (`R600_CONTEXT_*`), const-buffer limits, HW stage enums.
  - Core structs: `r600_context`, state atoms, shader/sampler/image/CB/DB state containers.
  - Command-buffer builders: `PKT3`, `r600_store_*` helpers, compute-mode packet flagging.
  - Dirty-state helpers: `r600_set_atom_dirty`, `r600_emit_atom`.
- **Dependencies:** `r600_pipe_common.h` base types plus many module implementations declared here.
- **Integration role:** Shared internal contract across nearly all r600 compilation units.
- **Risks:** Very high coupling and many magic constants; structure/layout changes can ripple broadly.
- **Study notes:** Use as a map: locate a state struct here, then find its emit/update function in corresponding `.c`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_pipe_common.c`
- **Purpose:** Common runtime for r600-family drivers: fencing, flush, DMA scheduling, context/screen init, debug/NIR setup.
- **Important symbols/config:**
  - Sync primitives: `r600_gfx_write_event_eop`, `r600_gfx_wait_fence`, `r600_multi_fence`.
  - Flush path: `r600_flush_from_st` merges gfx+sdma fences and supports deferred fence flush.
  - DMA flow control: `r600_need_dma_space`, `r600_dma_emit_wait_idle`.
  - Init/teardown: `r600_common_context_init/cleanup`, `r600_common_screen_init`, `r600_destroy_common_screen`.
  - Compiler config: `rscreen->nir_options` population.
- **Dependencies:** Winsys CS/fence APIs, Gallium upload/slab/threaded-context helpers, query/streamout/texture subsystems.
- **Integration role:** Shared infrastructure layer beneath `r600_pipe.c` feature wiring.
- **Risks:** Concurrency-sensitive fence/deferred-flush behavior; heuristic thresholds may trade latency vs throughput.
- **Study notes:** Read flush ordering comments carefully (SDMA before GFX); they explain implicit dependency model.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_pipe_common.h`
- **Purpose:** Shared type/flag declarations for common r600/radeonsi infrastructure.
- **Important symbols/config:**
  - Debug flag bitfield (`DBG_*`), context flag namespace (`R600_CONTEXT_*`), resource flags.
  - Core objects: `r600_resource`, `r600_texture`, `r600_common_screen`, `r600_common_context`, `r600_atom`, streamout structs.
  - Utility inline helpers for references, sampler priority, wavefront size, clip-discard tuning.
- **Dependencies:** Gallium/winsys/NIR utility headers; implemented by multiple common and driver-specific source files.
- **Integration role:** Defines the common ABI-like internal surface used across initialization, submission, resource, and query code.
- **Risks:** Flag-space overlap or semantic drift can cause subtle synchronization bugs; large shared structs complicate safe refactoring.
- **Study notes:** Track `barrier_flags` and `flags` flow to understand cache coherency semantics end-to-end.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_public.h`
- **Purpose:** Minimal external header exposing r600 screen creation entrypoint.
- **Important symbols/config:** `r600_screen_create(struct radeon_winsys*, const struct pipe_screen_config*)`.
- **Dependencies:** Forward declarations only (`radeon_winsys`, `pipe_screen_config`).
- **Integration role:** Loader/winsys-facing boundary for instantiating the driver.
- **Risks:** Small surface, but signature stability is critical for integration.
- **Study notes:** Treat as the public API seam; all complexity is intentionally hidden behind this constructor.

