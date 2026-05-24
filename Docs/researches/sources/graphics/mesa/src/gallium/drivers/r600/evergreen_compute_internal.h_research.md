# Research: sources/graphics/mesa/src/gallium/drivers/r600/evergreen_compute_internal.h

Source group: `group-021103-9f60537919d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/.dir-locals.el`
- **Purpose:** Emacs directory-local editing policy for r600 driver sources.
- **Important config:** `indent-tabs-mode=t`, `tab-width=8`, `c-basic-offset=8`, `c-file-style="stroustrup"`, `fill-column=78`, and custom C offsets for `innamespace` / `inline-open`.
- **Dependencies:** Emacs `prog-mode` and CC mode (`c-set-offset`).
- **Integration role:** Keeps local formatting consistent with legacy Mesa/r600 style expectations.
- **Risks:** Uses `(eval ...)` in dir-locals; contributors with stricter Emacs security prompts may not apply offsets automatically.
- **Study notes:** Treat as editor guidance only; no runtime impact.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/.editorconfig`
- **Purpose:** Cross-editor indentation rules.
- **Important config:** Tabs for `*.c,*.h`; spaces for `r600_sfn.{cpp,h}`.
- **Dependencies:** `.editorconfig` support in IDE/editor plugins.
- **Integration role:** Prevents accidental whitespace churn across mixed C and C++ shader backend files.
- **Risks:** Divergence with per-editor defaults if EditorConfig is disabled.
- **Study notes:** Confirms split style between classic C path and SFN C++ path.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/cayman_msaa.c`
- **Purpose:** Defines Cayman/Evergreen MSAA sample locations and emits MSAA hardware state.
- **Important symbols/config:**
  - Sample tables: `eg_sample_locs_2x/4x`, `cm_sample_locs_8x/16x`.
  - Distance caps: `eg_max_dist_2x/4x`, `cm_max_dist_8x/16x`.
  - Core functions: `cayman_get_sample_position`, `cayman_init_msaa`, `cayman_emit_msaa_state`.
- **Dependencies:** `r600_cs.h`, `evergreend.h`, register pack macros (`S_...`, `CM_R_...`, `EG_R_...`), command emission helpers.
- **Integration role:** Bridges API sample counts/iteration settings to concrete PA/DB register programming and cached sample-position arrays in `r600_common_context`.
- **Risks:** Bitfield decode/sign handling is subtle (`int idx:4`); incorrect table packing or index math can silently shift sample patterns. 8x path emits sparse register sequence with zeros, easy to break when refactoring.
- **Study notes:** Track interaction among `nr_samples`, `ps_iter_samples`, and `overrast_samples`; they influence both line AA and `DB_EQAA`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/compute_memory_pool.c`
- **Purpose:** Implements pooled allocation for compute global buffers with promotion/demotion, growth, and defragmentation.
- **Important symbols/config:**
  - `ITEM_ALIGNMENT=1024` dwords.
  - Pool lifecycle: `compute_memory_pool_new/delete`, `compute_memory_grow_defrag_pool`.
  - Placement flow: `compute_memory_finalize_pending`, `compute_memory_promote_item`, `compute_memory_demote_item`, `compute_memory_defrag`.
  - Data movement: `compute_memory_transfer`, `compute_memory_move_item`, `compute_memory_shadow`.
- **Dependencies:** Gallium pipe APIs (`buffer_map`, `resource_copy_region`), Mesa list utilities, `r600_compute_buffer_alloc_vram`.
- **Integration role:** Central allocator backing `PIPE_BIND_GLOBAL` compute resources, enabling shared BO packing and rebinding via offsets.
- **Risks:**
  - `compute_memory_transfer` does pointer arithmetic on `uint32_t*` using byte-like offsets (`map + internal_offset`), which is error-prone and may over-scale offsets.
  - Heavy reliance on list ordering and fragmentation flags; corruption or ordering bugs can cause overlap/copy hazards.
  - Multiple fallback paths (`tmp` BO, host shadow, mapped memmove) increase edge-case surface.
- **Study notes:** Verify invariants: item list sorted by `start_in_dw`, pending items have `start_in_dw=-1`, and aligned sizes drive all placement math.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/compute_memory_pool.h`
- **Purpose:** Public data model and API for compute memory pool/item management.
- **Important symbols/config:**
  - Item flags: `ITEM_MAPPED_FOR_READING/WRITING`, `ITEM_FOR_PROMOTING/DEMOTING`.
  - Pool flag: `POOL_FRAGMENTED`.
  - Structs: `compute_memory_item`, `compute_memory_pool`.
  - Helpers: `is_item_in_pool`, `is_item_user_ptr`.
- **Dependencies:** `r600_resource`, `r600_screen`, `list_head` definitions from included headers in consumers.
- **Integration role:** Contract used by compute resource creation, map/unmap, and binding code (`evergreen_compute.c`).
- **Risks:** `is_item_user_ptr` asserts `real_buffer`; callers must ensure allocation happened first.
- **Study notes:** `start_in_dw == -1` is the authoritative “not in pool” sentinel across the subsystem.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/eg_asm.c`
- **Purpose:** Encodes Evergreen/Cayman shader bytecode words (CF, ALU, GDS) from internal IR structures.
- **Important symbols/config:**
  - Builders: `eg_bytecode_cf_build`, `eg_bytecode_gds_build`, `eg_bytecode_alu_build`.
  - Uses ISA queries: `r600_isa_cf/opcode`, `r600_isa_fetch_opcode`, `r600_isa_alu_opcode`.
  - Bit packing via `S_SQ_*` macros from `eg_sq.h`.
- **Dependencies:** `r600_asm.h`, `r600_opcodes.h`, `r600_shader_common.h`, `eg_sq.h`.
- **Integration role:** Final lowering step from shader compiler structures into GPU-consumable instruction dwords.
- **Risks:** Encoding branches are architecture- and opcode-class-specific; wrong flags/opclass mapping yields invalid shader binaries. In RAT CF path, `MARK` appears set from two fields, so field ownership must remain consistent.
- **Study notes:** Distinguish CF classes (`CF_ALU`, `CF_CLAUSE`, `CF_EXP`, `CF_RAT`, `CF_MEM`) before debugging bytecode mismatches.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/eg_debug.c`
- **Purpose:** Pretty-printer/parser for Evergreen command streams (IBs) and register writes.
- **Important symbols/config:**
  - Packet parsing: `ac_parse_packet3`, `eg_parse_ib`.
  - Register decode: `eg_dump_reg` using `egd_tables.h` metadata.
  - Debug entrypoint: `eg_dump_debug_state`.
  - ANSI color constants and trace-point helpers (`0xcafe...` markers).
- **Dependencies:** `r600_pipe.h`, `evergreend.h`, autogenerated `egd_tables.h` data.
- **Integration role:** Used for hang/debug workflows to inspect last submitted IB and identify last reached trace point.
- **Risks:** Parser assumes packet lengths/opcodes are sane; malformed IB can desync parse state (`num_dw < 0` abort path). Colorized output is less readable in non-ANSI sinks.
- **Study notes:** High-value when correlating CP progress with injected NOP trace points.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/eg_sq.h`
- **Purpose:** Bitfield macro definitions and constants for Evergreen shader queue instruction encoding.
- **Important symbols/config:** Large `S_/G_/C_` macro families for CF/ALU/VTX/TEX/GDS words plus enums/constants (e.g., `V_SQ_ALU_SRC_*`, LDS opcodes, CF conditions).
- **Dependencies:** Consumed by assembler/encoder code (`eg_asm.c` and related).
- **Integration role:** Single source of truth for packing/unpacking instruction dwords.
- **Risks:** Macro-level mistakes are systemic and hard to detect; naming collisions or wrong masks shift bit encodings globally.
- **Study notes:** Treat as hardware ABI header; changes require cross-check against ISA docs and disassembly tests.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/egd_tables.py`
- **Purpose:** Generates `egd_tables.h` register/field/packet decode tables from headers like `evergreend.h`.
- **Important symbols/config:**
  - Dedup helpers: `StringTable`, `IntTable`.
  - Parse model: `Reg`, `Field`, `parse()`, `write_tables()`.
  - Field propagation from indexed `...0...` registers to sibling indexed registers.
- **Dependencies:** Python stdlib (`sys`, `re`) and input headers with `#define R_/S_/V_/PKT3_` patterns.
- **Integration role:** Feeds runtime debug decode in `eg_debug.c` without reloc-heavy string arrays.
- **Risks:** Parser state depends on define ordering (current `reg`/`field` context); unexpected header layout can mis-associate values.
- **Study notes:** Regenerate tables whenever register header definitions change.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/evergreen_compute.c`
- **Purpose:** Core Evergreen/Cayman compute pipeline implementation: shader state, dispatch emission, global buffer binding/mapping.
- **Important symbols/config:**
  - Buffer helper: `r600_compute_buffer_alloc_vram`.
  - Compute state hooks: `evergreen_create/bind/delete_compute_state`, `evergreen_init_compute_state_functions`.
  - Dispatch path: `compute_emit_cs`, `evergreen_emit_dispatch`, `evergreen_emit_cs_shader`.
  - Global memory path: `evergreen_set_global_binding`, `r600_compute_global_buffer_create/destroy`, `r600_compute_global_transfer_map`.
  - Compute CS init: `evergreen_init_atom_start_compute_cs`.
- **Dependencies:** Extensive Gallium and r600 internals (`r600_pipe.h`, shader selection, atom system, command emission, compute memory pool).
- **Integration role:** Connects Gallium compute API calls (`launch_grid`, global bindings, maps) to command stream packets/register programming on r600-class GPUs.
- **Risks:**
  - Many HW-specific limits/workarounds (LDS, dealloc-state, partial flush ordering); regressions can cause hangs.
  - Indirect grid read assumes mapped data availability; failure handling is minimal.
  - Global buffer mapping demotes pooled allocations, increasing fragmentation/perf sensitivity.
- **Study notes:** Follow end-to-end flow: bind compute shader -> prepare constants/resources -> emit start-compute atom -> dispatch -> flush/sync.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/evergreen_compute.h`
- **Purpose:** Public interface for Evergreen compute support and compute-global resource wrapper type.
- **Important symbols/config:**
  - `struct r600_resource_global` extends `r600_resource` with pool `chunk`.
  - API declarations for compute state setup, global buffer create/destroy/map, and VRAM allocation.
- **Dependencies:** `r600_pipe.h`, compute pool types (opaque here).
- **Integration role:** Header boundary used by other driver units to access compute-global resource operations.
- **Risks:** Mixed ownership semantics (`CALLOC` wrappers vs real `r600_resource`) require matching destroy path.
- **Study notes:** `PIPE_BIND_GLOBAL` resources are virtualized through `compute_memory_item` indirection.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/evergreen_compute_internal.h`
- **Purpose:** Internal compute-only struct/type declarations.
- **Important symbols/config:** `struct r600_pipe_compute` (`ctx`, shader selector `sel`, `local_size`) and internal alloc prototype.
- **Dependencies:** `ac_binary.h`, broader r600 types from including C units.
- **Integration role:** Keeps internal compute shader state shape shared across compute implementation files.
- **Risks:** Minimal; small header but tightly coupled to shader selector lifetime logic.
- **Study notes:** `local_size` maps to static shared memory footprint used in LDS allocation math.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/evergreen_hw_context.c`
- **Purpose:** Low-level buffer copy/clear operations using DMA engines (DMA ring and CP DMA).
- **Important symbols/config:**
  - `evergreen_dma_copy_buffer`: chunked DMA_PACKET copy with dword/byte alignment mode.
  - `evergreen_cp_dma_clear_buffer`: CP DMA fill with cache flush/sync handling.
  - `CP_DMA_MAX_BYTE_COUNT` packet limit.
- **Dependencies:** `r600_pipe.h`, `evergreend.h`, command submission helpers, buffer list/reloc tracking.
- **Integration role:** Shared hw-context utilities for efficient memory moves/clears with proper coherency flags and synchronization.
- **Risks:** Coherency/sync sequencing errors can produce stale reads or GPU stalls; packet chunking logic must stay aligned with hardware limits.
- **Study notes:** Observe deliberate `util_range_add` updates and post-CP-DMA `PFP_SYNC_ME` for index-buffer safety.

