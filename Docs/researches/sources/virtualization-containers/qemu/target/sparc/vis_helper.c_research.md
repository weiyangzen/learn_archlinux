# Research: sources/virtualization-containers/qemu/target/sparc/vis_helper.c

Source group: `group-036771-2bbda54718ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/sparc/mmu_helper.c`

- **Purpose:** Implements SPARC MMU translation/fault paths for both SRMMU (sparc32) and UltraSPARC TLB-based MMUs (sparc64), plus debug translation helpers and unaligned-access fault injection.
- **Important symbols/configuration:** `get_physical_address*`, `sparc_cpu_tlb_fill`, `mmu_probe`, `dump_mmu`, `sparc_cpu_memory_rw_debug`; compile split via `#ifndef TARGET_SPARC64`; SRMMU permission tables `access_table`/`perm_table`; SPARC64 uses `SFSR/SFAR`, contexts, and TTE predicates (`TTE_IS_*`).
- **Dependencies:** QEMU memory API (`address_space_ldl_be/stl_be`), TLB API (`tlb_set_page_full`), CPU/MMU index definitions, trap constants (`TT_*`), tracing hooks from `trace.h`.
- **Integration role:** Core runtime VM→PA mapping path used by softmmu faults, debug reads, monitor MMU dump, and translator-generated memory ops through TLB refill.
- **Risks:** Behavior differences around no-fault/probe modes and TODOs (e.g., probe/FSR handling, MMU probe FSR updates); large-page entries are intentionally cached as 4KB chunks (performance/behavior tradeoff); several “should not happen” cases rely on graceful fault fallbacks.
- **Study notes:** Track fault-code encoding differences between sparc32 and sparc64; understand context selection logic (`primary/secondary/nucleus`) and how write/dirty bit updates are committed back to guest page tables.

## FILE: `sources/virtualization-containers/qemu/target/sparc/monitor.c`

- **Purpose:** Exposes `info tlb` monitor command backend for SPARC.
- **Important symbols/configuration:** `hmp_info_tlb`; `mon_get_cpu_env`; `dump_mmu`.
- **Dependencies:** HMP monitor interfaces and target MMU dump implementation.
- **Integration role:** Thin monitor bridge for operational debugging.
- **Risks:** None significant; depends entirely on `dump_mmu` correctness/availability.
- **Study notes:** Useful entrypoint when validating MMU state from QEMU monitor.

## FILE: `sources/virtualization-containers/qemu/target/sparc/trace-events`

- **Purpose:** Declares SPARC target tracepoints and format strings.
- **Important symbols/configuration:** MMU events (`*_dmiss`, `*_tfault`, `*_mmu_fault`), interrupt events (`sun4m_*`, `sparc64_cpu_check_irqs_*`), window/pstate events (`win_helper_*`).
- **Dependencies:** QEMU tracing generator; consumed via `trace.h` and `trace_*` calls in helpers/translator.
- **Integration role:** Structured observability surface for MMU, IRQ, and register-window behavior.
- **Risks:** Trace format drift if argument order/types change in call sites.
- **Study notes:** Correlate these events with `mmu_helper.c` and `win_helper.c` control flow for debugging traps and interrupt masking.

## FILE: `sources/virtualization-containers/qemu/target/sparc/trace.h`

- **Purpose:** Includes generated SPARC trace declarations.
- **Important symbols/configuration:** `#include "trace/trace-target_sparc.h"`.
- **Dependencies:** Build-time generated trace header from `trace-events`.
- **Integration role:** Single include used by SPARC target C files to emit tracepoints.
- **Risks:** Build/config issues if trace generation is disabled/misconfigured.
- **Study notes:** No logic here; treat as glue.

## FILE: `sources/virtualization-containers/qemu/target/sparc/translate.c`

- **Purpose:** Main SPARC TCG translator: decodes guest instructions and emits TCG IR, including privilege checks, traps, MMU/ASI access paths, FPU/VIS operations, and TB chaining.
- **Important symbols/configuration:** `DisasContext`, dynamic PC markers (`DYNAMIC_PC`, `JUMP_PC`, `DYNAMIC_PC_LOOKUP`), `TRANS(...)` decode pattern, `resolve_asi`, `gen_ld/st_*`, `advance_pc/advance_jump_cond`, translator ops (`sparc_tr_ops`), global TCG state setup in `sparc_tcg_init`; compile-time splits for sparc32/sparc64/user-only; feature gating via `avail_*` macros (`VIS*`, `HYPV`, `FMAF`, etc).
- **Dependencies:** TCG core ops, generated decode (`decode-insns.c.inc`), helper calls (`helper.h` info include), CPU state layout, MMU index/ASI constants, exception/trap enums, softfloat helpers.
- **Integration role:** Central execution frontend feeding runtime helpers (`mmu_helper`, `win_helper`, FP/VIS helpers); determines correctness of instruction semantics and control flow.
- **Risks:** High complexity and many architecture-mode branches; subtle correctness hazards around delayed exceptions, condition-code lifetimes, ASI privilege handling, and TB termination after side-effecting ops; multiple TODO/FIXME notes indicate known incompleteness (e.g., some privilege nuances, partial instruction stubs).
- **Study notes:** Study in slices: control-flow/delay-slot machinery first, then ASI/memory path, then integer ALU condition-code handling, then FPU/VIS families; follow a single opcode end-to-end from `TRANS` to helper for confidence.

## FILE: `sources/virtualization-containers/qemu/target/sparc/translate.h`

- **Purpose:** Defines translator-local sentinel values for dynamic PC/NPC handling.
- **Important symbols/configuration:** `DYNAMIC_PC`, `JUMP_PC`, `DYNAMIC_PC_LOOKUP`.
- **Dependencies:** Used by `translate.c` control-flow and TB-stop logic.
- **Integration role:** Small but critical contract for non-static next-PC state in delay-slot architecture.
- **Risks:** Sentinel misuse would corrupt branch chaining/exception PC state.
- **Study notes:** Keep this in mind when reading `advance_pc`, `gen_mov_pc_npc`, and `sparc_tr_tb_stop`.

## FILE: `sources/virtualization-containers/qemu/target/sparc/vis_helper.c`

- **Purpose:** Implements VIS and related multimedia/bit-manipulation helper routines not directly expressed in portable TCG ops.
- **Important symbols/configuration:** `VIS64/VIS32` unions with host-endian accessor macros; helpers like `helper_fpmerge`, `helper_fmul8*`, `helper_fcmp*`, `helper_fpack*`, `helper_bshuffle`, `helper_cmask*`, `helper_fchksm16`, `helper_fmean16`, `helper_fslas*`, `helper_xmulx*`.
- **Dependencies:** `cpu.h` types, helper ABI, `crypto/clmul.h` for carry-less multiply.
- **Integration role:** Called from translator-generated helper ops for VIS instructions and some integer media ops.
- **Risks:** Endianness-sensitive indexing is delicate; saturating/rounding behavior must match ISA precisely; vector-like semantics implemented scalar-by-scalar can hide edge-case bugs.
- **Study notes:** Validate against ISA pseudocode for lane order and signedness; especially review host-endian macro effects and the `array8` historical behavior note.

## FILE: `sources/virtualization-containers/qemu/target/sparc/win_helper.c`

- **Purpose:** Handles register window mechanics, PSR/CCR/PSTATE/CWP state transitions, and trap-return flows (`done/retry/rett/save/restore`) across sparc32 and sparc64.
- **Important symbols/configuration:** `cpu_set_cwp`, `cpu_get/put_psr*`, `cpu_get/put_ccr`, `cpu_put_cwp64`, helpers `save/restore/flushw/saved/restored`, `helper_wrpstate`, `helper_wrpil`, `helper_done`, `helper_retry`; split by `TARGET_SPARC64`.
- **Dependencies:** CPU state layout (`CPUSPARCState`), exception raisers, IRQ checking (`cpu_check_irqs`) under BQL, tracing (`trace_win_helper_*`).
- **Integration role:** Runtime backing for translator-generated privileged/window instructions; keeps architectural register-window and trap-stack invariants.
- **Risks:** Window state counters (`cansave/canrestore/cleanwin/otherwin`) are trap-critical; wrong BQL/IRQ timing can cause interrupt behavior drift; bank-switch logic differs depending on `CPU_FEATURE_GL`.
- **Study notes:** Compare sparc32 WIM-based vs sparc64 counter-based window traps; follow `done/retry` state restoration path carefully (PC/NPC, CCR, ASI, PSTATE, CWP, GL/HPSTATE).

