# Research: sources/virtualization-containers/qemu/target/mips/tcg/system/semihosting-stub.c

Source group: `group-036740-77a18bb373d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/mips/tcg/system/cp0_helper.c`

- **Purpose**: Implements most CP0 read/write helpers and MIPS MT/VPE/VP control behavior for TCG system emulation, including register masking, synchronization, wake/sleep behavior, and side effects (TLB flushes, hflags recompute).
- **Important symbols/config**
  - `mips_cpu_map_tc()`: maps global TC index to target `CPUMIPSState`; gated by `CP0_VPEConf0.MVP`.
  - Sync helpers: `sync_c0_tcstatus()`, `sync_c0_entryhi()` keep shared fields coherent across `Status`, `TCStatus`, `EntryHi`.
  - Random/TLB: `cpu_mips_get_random()` uses static LCG + `CP0_Wired` range.
  - Large helper surface: `helper_mfc0_*`, `helper_mtc0_*`, `helper_mftc0_*`, `helper_mttc0_*`, plus 64-bit forms under `TARGET_MIPS64`.
  - Privilege/feature gates heavily depend on `insn_flags` (`ISA_MIPS_R6`, `ASE_MICROMIPS`), `CP0_Config*`, rw bitmasks, and `CP0_EntryHi_ASID_mask`.
- **Dependencies**
  - CPU core/runtime: `cpu.h`, `internal.h`, `compute_hflags()`, `cpu_mips_store_*`, `cpu_mips_tlb_flush()`, `tlb_flush()`.
  - Scheduler/interrupt path: `cpu_interrupt`, `cpu_reset_interrupt`, BQL lock/unlock.
  - Uses many CP0 bitfield constants/macros from MIPS target headers.
- **Integration role**
  - Central write-side semantics for CP0 state machine; translator-generated helper calls depend on these exact masks/side effects.
  - Feeds MMU/TLB correctness (`EntryHi`, `PageMask`, `Wired`, `MemoryMapID`, `Status`) and MT cross-thread register access.
- **Risks**
  - Multiple explicit `TODO/FIXME/XXX` blocks (TC scheduling, EJTAG correctness, shared TLB/VPE enable logic, 1k pages unsupported) indicate spec gaps.
  - `cpu_mips_get_random()` uses global static seed/index (non-per-CPU), flagged in-code as undesirable.
  - Repeated cross-TC access pattern is error-prone; incorrect target-TC decoding or masking could silently corrupt another thread context.
- **Study notes**
  - Read alongside TLB code (`tlb_helper.c`) and status/hflags logic in `cpu.h` to understand side effects.
  - Track which helpers only stage register values vs. those that must flush TLB / recompute hflags / wake CPUs.

---

## `sources/virtualization-containers/qemu/target/mips/tcg/system/lcsr_helper.c`

- **Purpose**: Implements Loongson CSR read/write helpers as IO-CSR address-space accesses (`ldl/ldq/stl/stq`).
- **Important symbols/config**
  - `GET_MEMTXATTRS(cas)`: sets `MemTxAttrs.requester_id` to vCPU index.
  - Helpers: `helper_lcsr_rdcsr`, `helper_lcsr_drdcsr`, `helper_lcsr_wrcsr`, `helper_lcsr_dwrcsr`.
- **Dependencies**
  - `env->iocsr.as` address space must be initialized elsewhere.
  - Memory API: `address_space_ldl/ldq/stl/stq`.
- **Integration role**
  - Bridges translated LCSR instructions to QEMU memory transaction layer; requester ID propagation enables per-CPU attribution/routing.
- **Risks**
  - No explicit fault/error handling in helper (passes `NULL` `MemTxResult`), so behavior relies on lower-level handling.
- **Study notes**
  - Pair with Loongson CSR decode/translation sites to confirm address width and call selection (32 vs 64-bit).

---

## `sources/virtualization-containers/qemu/target/mips/tcg/system/meson.build`

- **Purpose**: Build wiring for MIPS TCG system helper sources.
- **Important symbols/config**
  - Always built: `cp0_helper.c`, `special_helper.c`, `tlb_helper.c`.
  - `CONFIG_SEMIHOSTING`: selects `mips-semi.c` or `semihosting-stub.c`.
  - `TARGET_MIPS64`: conditionally adds `lcsr_helper.c`.
- **Dependencies**
  - Meson feature options and target config symbols from QEMU build system.
- **Integration role**
  - Compile-time feature gating point; defines which runtime helper entrypoints exist in a given binary.
- **Risks**
  - Feature mismatches can produce missing functionality at runtime (e.g., semihosting trap reaches stub).
- **Study notes**
  - Use this file first to understand why symbols may be absent in a specific build.

---

## `sources/virtualization-containers/qemu/target/mips/tcg/system/mips-semi.c`

- **Purpose**: Implements MIPS UHI semihosting syscall dispatcher and callbacks.
- **Important symbols/config**
  - `UHIOp` enum: operation IDs (`open/read/write/fstat/argc/argn/plog/assert/...`).
  - `UHIStat`: guest ABI struct for `fstat` marshaling.
  - `uhi_cb()`: errno mapping host/GDB errors to UHI errno space.
  - `uhi_fstat_cb()`: converts `gdb_stat` to `UHIStat`, handles endian swap based on guest endianness.
  - `mips_semihosting()`: main dispatcher using guest GPR convention (`gpr[25]` op, args in `gpr[4..]`, returns in `gpr[2]/gpr[3]`).
- **Dependencies**
  - GDB syscall bridge: `gdbstub/syscalls.h`, `gdbstub/helpers.h`.
  - Semihosting layer: `semihosting/syscalls.h`, `uaccess.h`, `console.h`.
  - Guest memory access helpers: `lock_user*`, `target_strlen`.
- **Integration role**
  - Called from interrupt path on `EXCP_SEMIHOST`; can exit process, forward filesystem/syscall actions, or write console output.
- **Risks**
  - Several `abort()` paths on unknown op or guest-memory fault (`report_fault`), making semihost misuse fatal.
  - In-code FIXME: `/dev/std*` special-casing + guest FD reuse may be semantically questionable.
  - `UHI_plog` does ad-hoc `%d` substitution only; format behavior intentionally narrow.
- **Study notes**
  - Verify guest ABI assumptions (register usage, struct layout) against toolchain runtime expectations.
  - Check behavior differences when `use_gdb_syscalls()` is enabled vs direct semihosting console path.

---

## `sources/virtualization-containers/qemu/target/mips/tcg/system/semihosting-stub.c`

- **Purpose**: Stub implementation when semihosting is disabled.
- **Important symbols/config**
  - `mips_semihosting(CPUMIPSState *env)` only calls `g_assert_not_reached()`.
- **Dependencies**
  - Selected by Meson when `CONFIG_SEMIHOSTING` is false.
- **Integration role**
  - Provides link-time symbol compatibility while intentionally failing if semihosting trap is reached.
- **Risks**
  - Any semihost exception in non-semihosting builds terminates via assertion.
- **Study notes**
  - Useful sentinel for configuration errors in machine/firmware expecting UHI.

---

## `sources/virtualization-containers/qemu/target/mips/tcg/system/special_helper.c`

- **Purpose**: Handles special opcode helpers outside generic ALU path: interrupt enable/disable, exception returns, cache ops, and branch replay support.
- **Important symbols/config**
  - `helper_di()` / `helper_ei()`: toggle `CP0_Status.IE`.
  - `exception_return()`, `helper_eret()`, `helper_eretnc()`, `helper_deret()`: restore PC/mode from EPC/ErrorEPC/DEPC and update hflags.
  - `mips_io_recompile_replay_branch()`: rewinds PC for branch-delay replay on IO recompile path.
  - `helper_cache()`: partial cache op emulation; ITC tag load/store via `memory_region_dispatch_*`, logs unimplemented ops.
- **Dependencies**
  - Logging (`qemu_log*`), TB flags (`CF_PCREL`), hflags/mode helpers.
  - ITC memory region via `env->itc_tag`.
- **Integration role**
  - Critical control-flow correctness during exception return and translation replay; also backs architectural `CACHE` instruction behavior.
- **Risks**
  - Cache op handling is intentionally incomplete (many no-op/unimplemented paths).
  - Branch replay logic sensitive to hflags and PC state; regressions can cause control-flow divergence.
- **Study notes**
  - Correlate with translator emission of `eret/deret/cache` helpers and with exception logic in `tlb_helper.c`.

---

## `sources/virtualization-containers/qemu/target/mips/tcg/system/tlb_helper.c`

- **Purpose**: Implements MIPS MMU/TLB core: TLB instructions (`tlbwi/wr/p/r`, invalidate variants), address translation, refill behavior, exception construction, interrupt/exception entry handling, and MMU initialization modes.
- **Important symbols/config**
  - MMU backends: `no_mmu_*`, `fixed_mmu_*`, `r4k_*`; selected by `mmu_init()` from `def->mmu_type`.
  - R4K TLB pipeline: `r4k_fill_tlb`, `r4k_invalidate_tlb`, `r4k_helper_tlb*`, shadow-entry handling via `tlb_in_use`.
  - Translation path: `mips_cpu_tlb_fill()`, `cpu_mips_translate_address()`, `r4k_map_address()`, `raise_mmu_exception()`.
  - Global invalidation: `helper_ginvt()` + `global_invalidate_tlb()` iterating `CPU_FOREACH`.
  - Exception engine: `mips_cpu_do_interrupt()` is the large dispatcher for all MIPS exceptions, including semihost and debug modes; updates EPC/Cause/Status/PC vectors.
  - 32-bit-only hardware page walker (`page_table_walk_refill`) guarded by `!TARGET_MIPS64` and `CP0_Config3.PW` / `CP0_PWCtl.PWEN`.
- **Dependencies**
  - Core execution/memory APIs: `exec/cputlb.h`, `cpu-ldst`, `tlb_set_page`, `tlb_flush(_page)`, `do_raise_exception_err`.
  - Plugin callbacks (`qemu_plugin_vcpu_*`) integrated in exception delivery path.
  - CP0 state fields and bit macros across many headers.
- **Integration role**
  - This is the runtime authority for virtual-to-physical mapping and architectural exception semantics; tightly coupled with CP0 helpers and translator-generated MMU probes.
- **Risks**
  - Very high complexity and dense conditionals (R6, MI/MMID vs ASID, EHINV/XI/RI semantics, vector spacing), making regressions easy.
  - Some architectural features are explicitly unsupported (1KB pages, certain MMU types) and trigger fallback/abort behavior.
  - Exception/interrupt path side effects (BadInstr, BD bit, handler vector selection) are subtle and security/correctness critical.
- **Study notes**
  - Study in order: `mmu_init` -> `get_physical_address` callers -> `mips_cpu_tlb_fill` -> `raise_mmu_exception` -> `mips_cpu_do_interrupt`.
  - Keep a table of CP0 fields touched per path (`EntryHi/PageMask/Context/XContext/Cause/Status/EPC`) to reason about bug reports.

