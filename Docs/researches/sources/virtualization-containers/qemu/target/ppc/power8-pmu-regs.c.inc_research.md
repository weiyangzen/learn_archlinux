# Research: sources/virtualization-containers/qemu/target/ppc/power8-pmu-regs.c.inc

Source group: `group-036747-1dbcfb2c9ae3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-radix64.c`
- **Purpose:** Implements PPC64 ISA 3.x Radix MMU translation path (effective address -> guest/host real address), including permission checks, R/C-bit behavior, and exception injection.
- **Important symbols/config:**
  - Radix field masks: `PATE*`, `PRTBE_*`, `R_PTE_*`, quadrant constants from header.
  - Core flow: `ppc_radix64_xlate_impl()` orchestrates process-scoped and partition-scoped translations.
  - Walk helpers: `ppc_radix64_walk_tree()`, `ppc_radix64_next_level()`, `ppc_radix64_is_valid_level()`.
  - Fault helpers: `ppc_radix64_raise_segi/si/hsi()`.
  - Permission logic: `ppc_radix64_check_prot()`, AMR/IAMR and EAA interactions.
- **Dependencies:**
  - CPU state (`CPUPPCState`, SPRs, MSR bits), QEMU memory access (`ldq_phys`), MMU index helpers, Book3s v3 support (`ppc64_v3_get_pate`), virtual hypervisor hooks (`cpu->vhyp_class->get_pate`).
- **Integration role:** Selected from generic translation dispatcher (`ppc_xlate`) for `POWERPC_MMU_3_00` with radix mode; feeds `tlb_set_page()` via `ppc_cpu_tlb_fill`.
- **Risks/edge cases:**
  - Highly stateful behavior on `MSR[HV]`, relocation mode, LPID/PID quadrant rules.
  - R/C-bit fault semantics differ for partition-scoped + LPID=0 case; easy regression zone.
  - Valid-level checks are explicitly POWER9/POWER10-specific; future CPUs may need new logic.
  - Misalignment in table bases is logged and masked, potentially hiding guest configuration issues.
- **Study notes:** Track translation as two-stage pipeline (process-scoped then partition-scoped) and separately trace “guest-visible” vs probe behavior, since exception side effects depend on it.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-radix64.h`
- **Purpose:** Public interface/constants for radix MMU translation.
- **Important symbols/config:**
  - Quadrant and effective-address masks: `R_EADDR_*`.
  - API: `ppc_radix64_xlate(...)`.
  - Guarded by `#ifdef TARGET_PPC64` and non-user-mode build.
- **Dependencies:** Included by common MMU dispatcher/helpers.
- **Integration role:** Thin contract layer between generic MMU code and radix implementation.
- **Risks:** Small surface; main risk is mismatched assumptions about quadrant masks in callers.
- **Study notes:** Use this file as the canonical bit layout reference before reading radix walk logic.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/mmu_common.c`
- **Purpose:** Core PPC MMU translation dispatcher plus legacy 6xx/40x translation paths and MMU dump/debug facilities.
- **Important symbols/config:**
  - Dispatcher: `ppc_xlate()` selects radix/hash/booke/soft MMU path by `env->mmu_model`.
  - 6xx path: `mmu6xx_get_physical_address()`, BAT + software TLB + segment/hash logic.
  - Real mode fast-path: `ppc_real_mode_xlate()`.
  - Debug surface: `dump_mmu()`, `ppc_cpu_get_phys_addr_debug()`.
- **Dependencies:**
  - Hash MMU modules (`mmu-hash64.h`, `mmu-hash32.h`), booke path, radix API, CPU SPR/MSR state.
- **Integration role:** Central translation entry for target/ppc; most memory accesses eventually depend on this selection logic.
- **Risks/edge cases:**
  - Mixed old/new MMU models in one file increases regression chance.
  - Return-code-to-exception mapping in 6xx/40x logic is subtle and model-specific.
  - Real-mode and guest-visible/probe differences can produce silent behavior differences.
- **Study notes:** When diagnosing faults, start at `ppc_xlate()` branch decision, then inspect model-specific return/exception mapping.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/mmu_helper.c`
- **Purpose:** TCG/MMU helper implementations for TLB invalidation, BAT updates, software TLB maintenance, and tlbie/tlbwe instruction semantics.
- **Important symbols/config:**
  - Global/local invalidation: `ppc_tlb_invalidate_all()`, `ppc_tlb_invalidate_one()`.
  - ISA 3.0 tlbie: `helper_tlbie_isa300()` with RIC/PRS/AP decoding.
  - Software TLB writers/readers for 6xx/4xx/BookE families.
  - Fill path: `ppc_cpu_tlb_fill()` calls `ppc_xlate()` then `tlb_set_page()`.
- **Dependencies:**
  - QEMU TLB APIs (`tlb_flush*`, `tlb_set_page`), per-model MMU data structures, exception helpers.
- **Integration role:** Bridges architected MMU/TLB instructions and QEMU’s internal TLB cache behavior.
- **Risks/edge cases:**
  - Invalid instruction-form handling in `helper_tlbie_isa300()` must match ISA expectations.
  - Some operations intentionally fall back to full flush due to unsupported granularity.
  - Comments note missing LPID handling in parts of BookE206 invalidation.
- **Study notes:** For performance issues, inspect where partial invalidations degrade to full flushes.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/monitor.c`
- **Purpose:** HMP command hook to show PPC MMU/TLB state.
- **Important symbols/config:** `hmp_info_tlb()` -> `dump_mmu(env1)`.
- **Dependencies:** monitor API (`Monitor`, `QDict`) and target MMU dump implementation.
- **Integration role:** Debug/operator entry point (`info tlb`) for PPC targets.
- **Risks:** Minimal; depends on `dump_mmu()` quality/coverage per MMU model.
- **Study notes:** Useful as first-line introspection when validating guest translation state.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/power8-pmu-regs.c.inc`
- **Purpose:** Translator-time SPR read/write handlers for POWER8-style PMU registers, including userspace access gating.
- **Important symbols/config:**
  - Access policy helpers: `spr_groupA_read_allowed()`, `spr_groupA_write_allowed()` based on MMCR0 PMCC bits.
  - Masked ureg writes: `masked_gprn_for_spr_write()`.
  - MMCR0 special write path: `write_MMCR0_common()` uses `translator_io_start()` and forces TB exit.
- **Dependencies:** TCG IR generation (`tcg_*`), translator context (`DisasContext`), PMU helpers (`gen_helper_store_mmcr*`, `gen_helper_{read,store}_pmc`).
- **Integration role:** Enforces ISA-defined privilege/filtering before runtime PMU helper execution.
- **Risks/edge cases:**
  - Incorrect PMCC gating would leak or over-restrict PMU access.
  - Missing `translator_io_start()` before helpers can break icount timing correctness.
- **Study notes:** Distinguish translator-time permission faults (generated exceptions) from runtime PMU state updates.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/power8-pmu.c`
- **Purpose:** Runtime PMU emulation for PPC64 TCG: counter updates, overflow detection/timers, MMCR side effects, EBB/perf interrupt behavior.
- **Important symbols/config:**
  - Summary computation: `pmu_update_summaries()` derives `pmc_ins_cnt`/`pmc_cyc_cnt`.
  - Counter update paths: `pmu_increment_insns()`, `pmu_update_cycles()`.
  - Overflow/timer management: `pmc_update_overflow_timer()`, `pmu_update_overflow_timers()`, `pmu_delete_timers()`.
  - Alert path: `perfm_alert()` handles freeze-on-overflow (`MMCR0_FCECE`), PMAO/PMAE transitions, and EBB escalation.
- **Dependencies:** virtual clock/timer APIs, PPC IRQ routing (`ppc_set_irq`), exception helpers (`raise_ebb_perfm_exception`).
- **Integration role:** Back-end state machine for PMU SPR helpers and translator-generated PMU accesses.
- **Risks/edge cases:**
  - Timer/base-time synchronization errors can skew cycle counters.
  - Overflow semantics differ by PMC and MMCR bits; subtle off-by-one bugs are possible.
  - PMC5 lacks cycle timer by design in this implementation (`NULL` timer path).
- **Study notes:** Follow lifecycle: MMCR write -> summaries/hflags -> timer recalculation -> runtime increment/overflow callbacks.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/power8-pmu.h`
- **Purpose:** PMU constants and public helper declarations.
- **Important symbols/config:**
  - BHRB filter flags (`BHRB_TYPE_*`).
  - `PMC_COUNTER_NEGATIVE_VAL` overflow threshold.
  - APIs: `cpu_ppc_pmu_init()`, `pmu_mmcr01a_updated()` with no-op stubs outside PPC64 system mode.
- **Dependencies:** consumed by PMU source and CPU init paths.
- **Integration role:** Compile-time contract separating PMU-enabled vs stubbed builds.
- **Risks:** Low; incorrect compile guards could cause missing symbol/runtime mismatch.
- **Study notes:** Useful to quickly identify PMU feature availability by build mode.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/ppc-qmp-cmds.c`
- **Purpose:** PPC QMP command handlers for CPU model queries.
- **Important symbols/config:**
  - `qmp_query_cpu_model_expansion()` explicitly unsupported.
  - `qmp_query_cpu_definitions()` enumerates CPU classes and aliases.
- **Dependencies:** QAPI machine commands, object model (`object_class_get_list`), PPC CPU alias tables.
- **Integration role:** Management-plane introspection for available PPC CPU models.
- **Risks:** Alias list/class drift can expose stale or missing model names.
- **Study notes:** Expansion unsupported here; tooling should rely on definitions list only.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/spr_common.h`
- **Purpose:** Central SPR callback registration macros and callback prototypes across privilege domains (user/supervisor/hypervisor/KVM).
- **Important symbols/config:**
  - Registration pipeline: `_spr_register()` and wrapper macros `spr_register*`.
  - Build-dependent arg macros: `USR_ARG`, `SYS_ARG`, `KVM_ARG`.
  - Large prototype surface for MMU/PMU/timebase/debug SPR handlers.
- **Dependencies:** compile-time feature flags (`CONFIG_TCG`, `CONFIG_KVM`, `CONFIG_USER_ONLY`, `TARGET_PPC64`), decoder/translator code.
- **Integration role:** Shared ABI-like header tying instruction decode to helper implementations.
- **Risks/edge cases:**
  - Macro indirection can obscure missing callbacks in certain build combinations.
  - Prototype drift is high-risk because many files rely on this contract.
- **Study notes:** Treat as index of SPR behavior entry points and build-variant exposure.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/tcg-excp_helper.c`
- **Purpose:** TCG-side exception, debug, and selected privileged helper behaviors (trap instructions, hashing ops, doorbells, RFI variants, machine-check pathways).
- **Important symbols/config:**
  - Core raisers: `raise_exception_err_ra()`, `helper_raise_exception*`.
  - Trap helpers: `helper_TW`, `helper_TD`.
  - Program hash ops: `HELPER_HASH(...)` generated helpers with DEXCR/HDEXCR gating (PPC64).
  - Fault handlers: `ppc_cpu_do_unaligned_access()`, `ppc_cpu_do_transaction_failed()`.
  - Return/interrupt flow: `do_rfi()`, `helper_rfi/rfid/hrfid/...`.
  - Doorbell messaging and debug watch/breakpoint checks.
- **Dependencies:** CPU loop exit APIs, MMU load/store helpers, IRQ routing, trace hooks, system runstate.
- **Integration role:** Central runtime exception plumbing used by translated code and emulated privileged instructions.
- **Risks/edge cases:**
  - Privilege/facility gating (MSR/FSCR/HFSCR/DEXCR) is subtle and security-sensitive.
  - SMP doorbell paths rely on CPU iteration and locking discipline.
  - Machine-check encoding is explicitly model-specific and partial for non-POWER8+.
- **Study notes:** For exception bugs, verify both `exception_index` and side-register updates (`DAR/DSISR/...`) in the exact helper path.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/tcg-stub.c`
- **Purpose:** Stub implementations of opcode table lifecycle when full TCG opcode setup is not provided in this build/unit.
- **Important symbols/config:** Empty `create_ppc_opcodes()` and `destroy_ppc_opcodes()`.
- **Dependencies:** CPU/internal headers only.
- **Integration role:** Link-time placeholder to satisfy common interfaces.
- **Risks:** If accidentally linked in contexts expecting real opcode registration, functionality gaps can be silent.
- **Study notes:** Check build configuration/path selection when opcode behavior appears missing.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/timebase_helper.c`
- **Purpose:** Timebase/decrementer/PURR/TFMR and embedded timer SPR helpers, including cross-thread synchronization behavior.
- **Important symbols/config:**
  - Basic loads/stores: `helper_load/store_{tbl,tbu,atbl,atbu,vtb,decr,hdecr,purr}`.
  - Sibling-thread propagation for shared-core semantics via `THREAD_SIBLING_FOREACH`.
  - POWER TFMR/TBST state-machine emulation (`helper_load_tfmr`, `helper_store_tfmr`, `tb_state_machine_step`) for pnv TOD sync flow.
  - DCR access helpers with exception-on-error behavior.
- **Dependencies:** low-level CPU timebase functions (`cpu_ppc_*`), pnv core/chip types (PPC64 system mode), logging, exception helper.
- **Integration role:** Backs SPR accesses for timing/clock control and firmware-visible TB synchronization flows.
- **Risks/edge cases:**
  - TFMR model is intentionally simplified; comments note non-modeled behavior.
  - Multi-thread propagation correctness depends on topology helpers and lock assumptions.
  - DCR helper errors escalate to program exceptions.
- **Study notes:** For powernv boot/firmware issues, inspect TBST transitions and TFMR control-bit interactions first.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/trace-events`
- **Purpose:** Declarative tracepoint definitions for PPC target.
- **Important symbols/config:**
  - KVM SPR/VPA/SLB/DTL failures.
  - Exception traces like `ppc_excp_rfi`, `ppc_excp_dsi`, `ppc_excp_isi`.
- **Dependencies:** QEMU tracing infrastructure (`trace/trace-target_ppc.h` generation).
- **Integration role:** Runtime observability surface used by PPC code paths and debugging sessions.
- **Risks:** Missing/incorrect format strings degrade diagnostics but not core execution.
- **Study notes:** Map helper calls to tracepoints to build reproducible fault timelines.

---

### FILE: `sources/virtualization-containers/qemu/target/ppc/trace.h`
- **Purpose:** Thin include wrapper to generated PPC trace header.
- **Important symbols/config:** `#include "trace/trace-target_ppc.h"`.
- **Dependencies:** build-generated trace headers.
- **Integration role:** Compile-time bridge allowing PPC sources to emit trace events.
- **Risks:** Build-system generation issues surface here as include failures.
- **Study notes:** If trace symbols are missing, verify trace event generation step first.

