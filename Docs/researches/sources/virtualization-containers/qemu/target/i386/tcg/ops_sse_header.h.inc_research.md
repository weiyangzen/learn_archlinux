# Research: sources/virtualization-containers/qemu/target/i386/tcg/ops_sse_header.h.inc

Source group: `group-036719-509378b9f397`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/i386/tcg/fpu_helper.c`
- **Purpose**: Core TCG helper implementation for x87 FPU stack ops, transcendental/math instructions, MMX/SSE state coupling, and FXSAVE/XSAVE/XRSTOR state serialization.
- **Important symbols/configuration**:
  - Stack macros: `ST0`, `ST(n)`, `FT0`; stack control via `fpush`/`fpop`.
  - Control/status bits: `FPUS_*`, `FPU_RC_*`, `SSE_DAZ`, `SSE_FZ`, rounding masks.
  - Initialization and mode plumbing: `cpu_init_fp_statuses`, `update_fp_status`, `update_mxcsr_status`, `update_mxcsr_from_sse_status`.
  - Exception bridge: `save_exception_flags`, `merge_exception_flags`, `fpu_set_exception`, `fpu_raise_exception`.
  - Complex math helpers: `helper_f2xm1`, `helper_fpatan`, `helper_fyl2x`, `helper_fyl2xp1` (large polynomial/table-based approximations).
  - State save/restore: `helper_fsave/frstor`, `helper_fxsave/fxrstor`, `helper_xsave/xsaveopt/xrstor`, `helper_xgetbv/xsetbv`.
- **Dependencies**:
  - Softfloat (`fpu/softfloat.h`, `softfloat-macros.h`) for numerics/flags/rounding.
  - x86 CPU state and exception paths (`cpu.h`, `helper-tcg.h`).
  - Memory access abstraction (`access.h`, `cpu-ldst.h`, MMU-aware probes).
- **Integration role**:
  - Translator emits calls here for x87/SSE instructions not directly lowered.
  - Synchronizes architectural state (`fpuc/fpus/mxcsr/xcr0`) with internal `float_status`.
  - Provides architectural save-image compatibility expected by OS ABI/signal paths.
- **Risks / correctness hotspots**:
  - Explicit TODO: SSE NaN propagation rule currently reused from x87 and noted as architecturally wrong for some SSE cases.
  - Transcendental ops (`fsin/fcos/fptan/fsincos`) use host `double` math with explicit range caveats and reduced-accuracy comments.
  - XSAVE/XRSTOR header validation/feature masks are security-critical; bugs can corrupt guest state or violate #GP behavior.
  - Mixed precision/rounding-mode save-restore blocks are fragile; missed restore can leak state across instructions.
- **Study notes**:
  - Read in layers: (1) exception plumbing, (2) simple load/store/convert, (3) transcendental approximations, (4) xsave/xrstor paths.
  - Cross-check with Intel/AMD manuals for NaN propagation, `F2XM1` range, and XSAVE standard-form constraints.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/helper-tcg.h`
- **Purpose**: TCG-side shared declarations and small inline utilities for i386 target helpers.
- **Important symbols/configuration**:
  - `TARGET_MAX_INSN_SIZE`, `TCG_PHYS_ADDR_BITS`.
  - Exception/interrupt entry points (`raise_exception_*`, `raise_interrupt`, `x86_cpu_do_interrupt`).
  - MMU/TLB hooks (`x86_cpu_tlb_fill`, unaligned handlers).
  - Tiny inlines: `lshift`, `compute_pf`, `do_end_instruction`.
- **Dependencies**:
  - CPU core types (`CPUState`, `CPUX86State`), helper interfaces, host-utils parity helpers.
- **Integration role**:
  - Contract between translator/helper C files and exception/interrupt/memory subsystems.
- **Risks**:
  - `do_end_instruction` semantics are subtle; misuse can break TF/RF/IRQ inhibit behavior.
- **Study notes**:
  - Treat as API surface map for all `tcg/` helper files.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/int_helper.c`
- **Purpose**: Integer arithmetic/legacy decimal helper ops not emitted as pure TCG primitives.
- **Important symbols/configuration**:
  - Division helpers (`helper_div*`, `helper_idiv*`) for 8/16/32/64-bit variants with #DE overflow/zero checks.
  - BCD/ASCII adjust ops: `aam/aad/aaa/aas/daa/das`.
  - Bit-manip ext ops: `helper_pdep`, `helper_pext`.
  - Feature gate helper: `helper_cr4_testbit`.
  - RNG instruction: `HELPER(rdrand)` using guest-random backend and flag semantics.
- **Dependencies**:
  - `cpu_cc_compute_all` and `CC_*` lazy flags machinery.
  - Exception helpers from `helper-tcg.h`.
  - Guest RNG and QAPI error logging.
- **Integration role**:
  - Ensures architecturally precise traps and flag behavior for instructions with corner-case-heavy semantics.
- **Risks**:
  - Signed division edge cases are historically bug-prone.
  - `rdrand` failure behavior must exactly clear/set flags as spec’d.
- **Study notes**:
  - Good target for differential testing against hardware for DIV/IDIV/BCD instructions.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/mem_helper.c`
- **Purpose**: Memory-related helpers here are minimal; currently implements `BOUND` checks.
- **Important symbols/configuration**:
  - `helper_boundw`, `helper_boundl` load low/high bounds from memory and raise `EXCP05_BOUND` on violation.
  - MPX interaction: clears `bndcs_regs.sts` when MPX enabled.
- **Dependencies**:
  - MMU-aware data loads (`cpu_ld*_*_ra`), exception helper path.
- **Integration role**:
  - Translator routes `BOUND` instruction here to preserve exact exception behavior.
- **Risks**:
  - Must preserve legacy exception semantics despite rare usage.
- **Study notes**:
  - Small file; mostly relevant when auditing MPX + legacy compatibility paths.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/meson.build`
- **Purpose**: Build wiring for i386 TCG helper sources.
- **Important symbols/configuration**:
  - `i386_ss.add(when: 'CONFIG_TCG', if_true: files(...), if_false: files('tcg-stub.c'))`.
  - Includes core helpers (`fpu_helper.c`, `seg_helper.c`, etc.) and subdirs `system`, `user`.
- **Dependencies**:
  - Meson feature option `CONFIG_TCG`.
- **Integration role**:
  - Switches full helper implementation vs stub path when TCG disabled.
- **Risks**:
  - Build-list drift can silently omit required helper sources.
- **Study notes**:
  - Use as authoritative list of TCG-side i386 helper compilation units.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/misc_helper.c`
- **Purpose**: Misc architectural helpers for flags, CPUID, timing/perf instructions, pause/yield, and PKRU access.
- **Important symbols/configuration**:
  - `cpu_load_eflags` updates lazy flag state + `df`.
  - `helper_cpuid`, `helper_rdtsc`, `helper_rdpmc`, `helper_pause`.
  - `helper_rdpkru`/`helper_wrpkru` enforce CR4.PKE + operand constraints; `wrpkru` flushes TLB.
  - `HELPER(rdpid)` host-dependent fallback behavior in user mode.
- **Dependencies**:
  - SVM intercept checks, exception helpers, CPU loop exit path, TLB management.
- **Integration role**:
  - Centralizes privileged-instruction checks and emulator side effects for non-ALU instructions.
- **Risks**:
  - Privilege/intercept logic errors can create guest-visible security/compatibility bugs.
  - `rdpmc` currently unimplemented by design (raises #UD after log); impacts guest expectations.
- **Study notes**:
  - Cross-reference with `seg_helper.c` for privilege-level transitions that affect these checks.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/mpx_helper.c`
- **Purpose**: Intel MPX bounds-check and bounds-table load/store helpers.
- **Important symbols/configuration**:
  - `helper_bndck` raises `#BR` on fail.
  - Bounds table walkers: `lookup_bte64/32`, `helper_bndldx*`, `helper_bndstx*`.
  - `helper_bnd_jmp` clears bounds regs unless preserve flag (`HF2_MPX_PR_MASK`) set.
- **Dependencies**:
  - MPX state in `CPUX86State` (`bnd_regs`, `bndcs_regs`, `msr_bndcfgs`, hflags).
  - MMU-aware loads/stores with return address for precise faults.
- **Integration role**:
  - Implements architectural MPX memory format and exception semantics.
- **Risks**:
  - Address derivation math and CPL-based config source selection are correctness-critical.
  - `#BR` status field (`bndcs_regs.sts`) must match hardware-visible format.
- **Study notes**:
  - Pair with XSAVE paths in `fpu_helper.c` and `cpu_sync_bndcs_hflags` usage.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/ops_sse_header.h.inc`
- **Purpose**: Macro-generated helper prototype declarations for MMX/XMM/YMM ops across instruction families.
- **Important symbols/configuration**:
  - `SHIFT`-parametrized generation:
    - `SHIFT==0`: MMX (`MMXReg`, suffix `_mmx`)
    - `SHIFT==1`: XMM (`ZMMReg`, suffix `_xmm`)
    - `SHIFT==2`: YMM (`ZMMReg`, suffix `_ymm`)
  - Massive `DEF_HELPER_*` matrix for integer SIMD, FP SIMD, AES, SHA, FMA, AVX gathers, conversions, comparisons.
- **Dependencies**:
  - Included multiple times with different `SHIFT` from `fpu_helper.c`.
  - Relies on helper-gen macros (`DEF_HELPER_*`, `glue`, type aliases).
- **Integration role**:
  - Declarative front for translator/helper linkage; avoids hand-maintaining thousands of prototypes.
- **Risks**:
  - Macro complexity can hide missing/duplicate prototype issues.
  - Comments note some FP helper accuracy caveats (`/* XXX: not accurate */`).
- **Study notes**:
  - Start with `SHIFT` dispatch logic, then inspect one family end-to-end (e.g., `addps/addpd/addss/addsd`) to understand pattern.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/seg_helper.c`
- **Purpose**: High-complexity implementation of x86 segmentation, privilege transitions, gates, task switching, interrupts, far control transfers, SYSENTER/SYSEXIT/SYSRET, descriptor validation helpers.
- **Important symbols/configuration**:
  - Stack abstraction: `StackAccess`, `push*/pop*` with MMU index + return address.
  - Mode/MMU selection: `get_pg_mode`, `x86_mmu_index_kernel_pl`, `cpu_mmu_index_kernel`.
  - Descriptor decode helpers: `load_segment*`, `get_seg_limit/base`.
  - Task/state machinery: `switch_tss_ra`, `tss_load_seg`, `tss_set_busy`.
  - Interrupt paths: `do_interrupt_real`, `do_interrupt_protected`, `do_interrupt64`, `do_interrupt_all`.
  - Far control flow + returns: `helper_ljmp_protected`, `helper_lcall_*`, `helper_iret_*`, `helper_lret_protected`.
  - Privileged segment ops: `helper_lldt`, `helper_ltr`, `helper_load_seg`, `lsl/lar/verr/verw`.
- **Dependencies**:
  - CPU core state, MMU/TLB load/store helpers, probe API, plugin callback hooks, SVM guest-event injection paths.
- **Integration role**:
  - Defines architectural control-flow/privilege semantics for many instructions and exception entries; central to correctness of OS boot/runtime.
- **Risks**:
  - Extremely sensitive to descriptor privilege checks and exact exception code selection.
  - Restartability concerns around partial state updates are explicitly managed; regressions can create non-deterministic faults.
  - Long-mode vs legacy mode divergence is broad and easy to break.
- **Study notes**:
  - Read by operation class: interrupts, far call/jump/ret, task switch, segment loads.
  - Verify invariants: selector nullability rules, DPL/RPL/CPL checks, busy-bit transitions, error-code provenance.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/seg_helper.h`
- **Purpose**: Shared segmentation-helper declarations/macros, especially kernel MMU-indexed memory access wrappers.
- **Important symbols/configuration**:
  - Debug logging toggles (`DEBUG_PCALL`, `LOG_PCALL*`).
  - `cpu_mmu_index_kernel` declaration.
  - Convenience macros `cpu_ld*/cpu_st*_kernel(_ra)` wrapping `*_mmuidx_ra`.
- **Dependencies**:
  - `cpu.h` and MMU-aware load/store helpers.
- **Integration role**:
  - Keeps `seg_helper.c` code readable and enforces consistent kernel-access pattern.
- **Risks**:
  - TODO notes repeated index recomputation; performance/consistency concern for future cleanup.
- **Study notes**:
  - Useful glossary for macros seen throughout `seg_helper.c`.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/tcg-cpu.c`
- **Purpose**: i386 TCG CPU ops registration and execution glue between translated TBs and architectural CPU state.
- **Important symbols/configuration**:
  - Entry/exit eflags folding: `x86_cpu_exec_enter/exit`.
  - TB identity/sync: `x86_get_tb_cpu_state`, `x86_cpu_synchronize_from_tb`, `x86_restore_state_to_opc`.
  - MMU index logic: `x86_mmu_index_pl`, `x86_cpu_mmu_index`.
  - `x86_tcg_ops` table with user/system-specific callbacks.
  - XSAVE area offset init: `x86_tcg_cpu_xsave_init`.
  - TCG-specific CPU default props (`vme=off`) and accel class registration.
- **Dependencies**:
  - TCG core (`cpu-ops.h`, TB APIs), x86 CPU model/framework, accel class infrastructure.
- **Integration role**:
  - Primary binding point that makes x86 CPU executable under TCG backend.
- **Risks**:
  - Incorrect TB state keys (`pc/flags/cs_base`) can cause wrong code reuse.
  - EFLAGS/lazy-CC transitions are subtle and globally impactful.
- **Study notes**:
  - Read alongside translator (`translate.c`) to understand what state invalidates TBs.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/tcg-cpu.h`
- **Purpose**: TCG x86 CPU declarations and XSAVE layout contract.
- **Important symbols/configuration**:
  - Fixed offset constants (`XSAVE_*_OFFSET`).
  - `X86XSaveArea` struct composing legacy + extended states (AVX, MPX, AVX-512, PKRU).
  - `QEMU_BUILD_BUG_ON` offset checks enforce ABI/layout correctness at compile time.
  - Exports `x86_tcg_ops`, `tcg_cpu_realizefn`, `x86_mmu_index_pl`.
- **Dependencies**:
  - CPU type/layout definitions from `cpu.h`.
- **Integration role**:
  - Hard ABI boundary for XSAVE image consistency used by save/restore helpers.
- **Risks**:
  - Any struct/layout drift breaks guest ABI; compile-time checks are critical guardrails.
- **Study notes**:
  - Use as canonical map when auditing XSAVE read/write code in `fpu_helper.c`.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/tcg-stub.c`
- **Purpose**: Non-TCG stub fallback for a symbol expected elsewhere.
- **Important symbols/configuration**:
  - Empty `update_mxcsr_from_sse_status`.
- **Dependencies**:
  - Built when `CONFIG_TCG` is false (per meson).
- **Integration role**:
  - Link-time placeholder preventing unresolved symbols in non-TCG builds.
- **Risks**:
  - If called unexpectedly outside TCG assumptions, silently does nothing.
- **Study notes**:
  - Confirms separation between full TCG helper behavior and non-TCG code paths.

