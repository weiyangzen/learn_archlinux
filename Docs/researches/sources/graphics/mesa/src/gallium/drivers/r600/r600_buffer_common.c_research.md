# Research: sources/graphics/mesa/src/gallium/drivers/r600/r600_buffer_common.c

Source group: `group-021106-f8d18860e859`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_asm.c`
- **Purpose:** Core R600-family shader bytecode assembler/disassembler. Builds CF/ALU/TEX/VTX/GDS clauses, allocates constants/kcache, applies scheduling/swizzle rules, serializes to ISA words.
- **Important symbols/config:**
  - `R600_DUMMY_GPR` reserved scratch destination for PS/PV-only op3 write cases.
  - `r600_bytecode_init`, `r600_bytecode_add_*`, `r600_bytecode_build`, `r600_bytecode_disasm`.
  - ALU grouping logic: `assign_alu_units`, `check_and_set_bank_swizzle`, `merge_inst_groups`, `replace_gpr_with_pv_ps`.
  - Chip-specific behavior: `ar_handling`, `r6xx_nop_after_rel_dst`, `stack_entry_size`, gfx-level branches (`R600/R700/EVERGREEN/CAYMAN`).
- **Dependencies:** `r600_asm.h`, ISA tables/helpers (`r600_isa_*`), register bitfield macros (`r600d*.h`, `r600_sq.h`), format helpers (`r600_formats.h`), util list/memory/math.
- **Integration role:** Midpoint between shader translation and command submission: collects logical instructions into hardware clauses and emits final dword stream consumed by command buffers.
- **Risks/edge cases:**
  - Extremely hazard-sensitive code (relative addressing, MOVA, LDS, literals, trans/vector slot packing).
  - Kcache allocation failures trigger clause splitting; wrong assumptions can cause hard-to-debug shader miscompiles.
  - In provided text, `merge_inst_groups` appears to contain an unconditional `return 0` inside a `slots[i]` branch; if real, merge optimization is effectively disabled there.
  - `r600_bytecode_clear` ends with `list_inithead(&cf->list)` after freeing loop; if literal source matches, that looks suspicious.
- **Study notes:** Start from `r600_bytecode_add_alu_type` and `r600_bytecode_build`; then trace bank-swizzle + literal packing + kcache path.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_asm.h`
- **Purpose:** Public assembler data model and API for R600 bytecode generation.
- **Important symbols/config:** Struct graph (`r600_bytecode`, `r600_bytecode_cf`, ALU/TEX/VTX/GDS/output/kcache), AR handling constants, stack bookkeeping, pending outputs, ack-wait tracking.
- **Dependencies:** `util/list.h`, `u_format.h`, `amd_family.h`, `r600_isa.h`.
- **Integration role:** Contract shared by compiler/lowering code and architecture-specific builders (`r600_asm.c`, `r700_asm.c`, `eg_asm.c`).
- **Risks:** Large mutable state object; many fields must remain coherent (`ndw`, clause heads, dirty masks, index_loaded[]).
- **Study notes:** Treat this as the canonical map of assembler state; pair with call sites in `r600_shader` paths.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_atomics.h`
- **Purpose:** Atomic counter limits/constants for CM and EG paths.
- **Important symbols/config:** `CM_MAX_ATOMIC_COUNTERS`, `EG_MAX_ATOMIC_COUNTERS`, `EG_MAX_ATOMIC_BUFFERS`, compile-time equality check.
- **Dependencies:** None beyond preprocessor.
- **Integration role:** Shared guardrails for shader/resource atomic handling.
- **Risks:** Hardcoded limits; mismatch with hardware/compiler assumptions would break binding validation.
- **Study notes:** Cross-check with shader atomic allocation logic (`nhwatomic`, RAT/GDS usage).

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_blit.c`
- **Purpose:** Blit/clear/copy/decompress implementation for color/depth and buffer operations, including fast-clear and resolve paths.
- **Important symbols/config:**
  - State-save bitmask enum `r600_blitter_op`.
  - Decompression helpers: `r600_blit_decompress_depth(_in_place)`, `r600_blit_decompress_color`, `r600_decompress_*`.
  - Fast clear: `evergreen_do_fast_color_clear`, HyperZ handling in `r600_clear`.
  - Copy/blit entrypoints: `r600_resource_copy_region`, `r600_blit`, `r600_clear_buffer`.
- **Dependencies:** `r600_pipe.h`, `util_blitter`, format utilities, compute memory pool, family/gfx-level feature checks.
- **Integration role:** Main resource transfer/clear backend wired into `pipe_context` via `r600_init_blit_functions`.
- **Risks/edge cases:**
  - Many generation-specific restrictions (R600 MSAA depth decompress skip/hardlock note).
  - Correctness depends on explicit decompression before blitter usage.
  - Multiple fallback paths (CP DMA, streamout trick, CPU map) with alignment/format constraints.
- **Study notes:** Follow `r600_blit` and `r600_resource_copy_region` for dispatch policy; then inspect decompress helpers for metadata coherency behavior.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_buffer_common.c`
- **Purpose:** Common buffer/resource allocation, mapping, invalidation, staging transfers, and user-memory wrapping.
- **Important symbols/config:**
  - Synchronizing maps with active rings: `r600_buffer_map_sync_with_rings`.
  - Transfer map policy: discard-range invalidation, staging upload/download, DMA eligibility.
  - Allocation/init: `r600_init_resource_fields`, `r600_alloc_resource`, `r600_buffer_create`.
- **Dependencies:** winsys (`buffer_map`, `cs_is_buffer_referenced`, `buffer_wait`), upload manager, DMA copy hooks, compute global buffer helpers.
- **Integration role:** Core memory behavior for buffer resources used by draws, compute, and transfers.
- **Risks/edge cases:**
  - Complex map flag interactions; wrong path can stall GPU or return stale data.
  - Shared/sparse/user-ptr resources intentionally bypass reallocation logic.
  - Valid-range tracking is critical for unsynchronized map inference.
- **Study notes:** Map/unmap path is the highest-value reading target (`r600_buffer_transfer_map` + flush/unmap).

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_cs.h`
- **Purpose:** Inline command-stream emission helpers and buffer-list/memory-budget checks.
- **Important symbols/config:** `radeon_cs_memory_below_limit`, `radeon_add_to_buffer_list(_check_mem)`, register packet emit helpers (`radeon_set_*_reg*`), `r600_emit_reloc`.
- **Dependencies:** `r600_pipe_common.h`, `r600d_common.h`, winsys CS API.
- **Integration role:** Shared low-level packet writer used across state emit/draw/flush code.
- **Risks:** Mis-sized packet sequences or wrong reg space can corrupt CS; helpers rely on strict assertions.
- **Study notes:** Useful to understand packet format conventions and when context flushes are permitted.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_dump.c`
- **Purpose:** Debug dumping utilities that print shader and TGSI info as reconstructable C-style assignments.
- **Important symbols/config:** `print_shader_info`, `print_pipe_info`, heavy macro-based conditional field printing.
- **Dependencies:** `r600_shader.h`, `tgsi_strings.h`.
- **Integration role:** Diagnostic tool for reproducing shader metadata/state.
- **Risks:** Mixed `fprintf(f,...)` and `fprintf(stderr,...)` usage suggests output-stream inconsistency in some blocks.
- **Study notes:** Good for reverse-engineering what frontend/compiler metadata the backend consumed.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_dump.h`
- **Purpose:** Header for dump helpers.
- **Important symbols/config:** Declarations for `print_shader_info`, `print_pipe_info`.
- **Dependencies:** forward declarations only.
- **Integration role:** Exposes debug dump API.
- **Risks:** Minimal.
- **Study notes:** Pair with `r600_dump.c`.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_formats.h`
- **Purpose:** R600 hardware format enums and format support predicates.
- **Important symbols/config:**
  - `FMT_*` hardware format IDs.
  - Endianness mapping via `r600_endian_swap`.
  - Capability checks: `r600_is_buffer_format_supported`, `r600_is_index_format_supported`.
  - PBO workaround enum for family-specific quirks.
- **Dependencies:** Gallium format descriptions and endian macros.
- **Integration role:** Shared translation/validation layer for vertex/texture/buffer format setup.
- **Risks:** Format acceptance is hardware- and usage-specific (`for_vbo`, workaround mode); misuse can produce invalid fetch interpretation.
- **Study notes:** Cross-read with `r600_vertex_data_type` in `r600_asm.c`.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_gpu_load.c`
- **Purpose:** Software GPU-load sampling via periodic MMIO polling and busy/idle counters.
- **Important symbols/config:**
  - Sampling rate: `SAMPLES_PER_SEC = 10000`.
  - Thread lifecycle: `r600_gpu_load_thread`, `r600_gpu_load_kill_thread`.
  - Query API: `r600_begin_counter`, `r600_end_counter`.
- **Dependencies:** winsys `read_registers`, atomics, threading/time utils, query type enums.
- **Integration role:** Implements GPU busy percentage queries used by performance reporting.
- **Risks/notes:**
  - Accuracy depends on sampling cadence; comment notes degradation at very high FPS.
  - Current update path reads `GRBM_STATUS`; many defined secondary masks are present but not updated in shown routine.
- **Study notes:** Validate how `union r600_mmio_counters` is defined/used elsewhere for per-block metrics.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_hw_context.c`
- **Purpose:** Command buffer space management, flush emission, CS lifecycle reset, and DMA/CP copy helpers.
- **Important symbols/config:**
  - Space accounting: `r600_need_cs_space`.
  - Flush packet emission: `r600_flush_emit` with many `R600_CONTEXT_*` flags.
  - CS flush/reset: `r600_context_gfx_flush`, `r600_begin_new_cs`.
  - Copy engines: `r600_cp_dma_copy_buffer`, `r600_dma_copy_buffer`, sync via `r600_emit_pfp_sync_me`.
- **Dependencies:** `r600_pipe.h`, packet macros, flush flag helpers, allocator/suballocator, winsys fencing.
- **Integration role:** Central execution/control path between high-level state changes and submitted GPU command streams.
- **Risks/edge cases:**
  - Ordering-sensitive cache flush logic across generations.
  - Family-specific workarounds (e.g., R6xx coherency bugs, Cayman clear-state packet).
  - CS space misaccounting can force unsafe overflows or premature flush churn.
- **Study notes:** Trace flag-setting callsites to understand why each flush bit is toggled.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_inline.h`
- **Purpose:** Tiny inline helper for cliprect rule state emission.
- **Important symbols/config:** `r600_disable_cliprect_rule`.
- **Dependencies:** Register write helpers/macros from CS headers.
- **Integration role:** Reusable convenience in state emit paths.
- **Risks:** Minimal.
- **Study notes:** Straightforward.

---

### `sources/graphics/mesa/src/gallium/drivers/r600/r600_isa.c`
- **Purpose:** Static ISA metadata tables plus initialization of opcode reverse maps.
- **Important symbols/config:**
  - Large tables: `r600_alu_op_table`, `fetch_op_table`, `cf_op_table`.
  - Query helpers: `r600_isa_alu/fetch/cf`.
  - Init/destroy: `r600_isa_init`, `r600_isa_destroy` (builds `alu_op2_map`, `alu_op3_map`, `fetch_map`, `cf_map`).
- **Dependencies:** `r600_isa.h`, util macros, gfx-level enum mapping.
- **Integration role:** Fundamental decoding/encoding authority used by assembler, disassembler, and parser paths.
- **Risks:** Table correctness is critical; wrong flags/opcodes propagate into scheduling constraints and binary encoding.
- **Study notes:** For behavior debugging, inspect op flags (`AF_*`, `FF_*`, `CF_*`) first, then per-generation opcode columns.

