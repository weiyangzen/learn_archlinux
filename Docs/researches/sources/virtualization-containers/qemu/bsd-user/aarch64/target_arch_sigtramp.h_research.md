# Research: sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_sigtramp.h

Source group: `group-036089-8ab90a284ad9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/signal.c`
- **Purpose:** Implements AArch64 FreeBSD signal frame setup/restore and `ucontext` validation for QEMU `bsd-user`.
- **Important symbols/config:** `set_sigtramp_args`, `get_mcontext`, `setup_sigframe_arch`, `set_mcontext`, `get_ucontext_sigreturn`; uses `TARGET_REG_SP/LR`, `TARGET_PS_STRINGS`, `TARGET_SZSIGCODE`, `TARGET_MC_GET_CLEAR_RET`, `PSTATE_*`.
- **Dependencies:** `CPUARMState`, `target_sigframe`, `target_mcontext_t`, `pstate_read/pstate_write`, `tswap64`, target errno/constants from `qemu.h` + arch signal headers.
- **Integration role:** Bridge between emulated CPU state and FreeBSD signal ABI: populates handler args/registers on delivery, reconstructs CPU state on `sigreturn`.
- **Risks:** FP/SIMD context is explicitly unimplemented (`/* XXX FP? */`); mixed endian handling subtlety (`gp_elr` restore path lacks explicit `tswap64` unlike most fields); strict `PSTATE` checks may reject malformed but otherwise recoverable contexts.
- **Study notes:** Compare against referenced FreeBSD kernel files (`exec_machdep.c`, `machdep.c`) to confirm field ordering/flag semantics.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target.h`
- **Purpose:** Minimal AArch64 target-wide ABI helper.
- **Important symbols/config:** `regpairs_aligned()` returns `false` (no 64-bit arg register-pair alignment quirk).
- **Dependencies:** None beyond basic types.
- **Integration role:** Used by generic syscall argument extraction logic to choose ABI register packing behavior.
- **Risks:** Low; tiny but ABI-critical if wrong for this target.
- **Study notes:** Check callers in common BSD-user syscall marshaling for effect.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch.h`
- **Purpose:** Declares AArch64 arch hooks for TLS access.
- **Important symbols/config:** `target_cpu_set_tls`, `target_cpu_get_tls`.
- **Dependencies:** `qemu.h`, `target/arm/cpu-features.h`, `CPUARMState`.
- **Integration role:** Interface layer consumed by BSD-user thread/syscall code needing TLS register access.
- **Risks:** None in header itself; correctness depends on implementation mapping to proper TP register.
- **Study notes:** Pair with `target_arch_cpu.c`.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_cpu.c`
- **Purpose:** Implements AArch64 TLS register read/write helpers.
- **Important symbols/config:** Writes/reads `env->cp15.tpidr_el[0]`.
- **Dependencies:** `CPUARMState` layout from ARM target code.
- **Integration role:** Back-end for thread-local storage setup in emulated FreeBSD processes/threads.
- **Risks:** Assumes `tpidr_el[0]` is the correct user TLS slot for this emulation mode.
- **Study notes:** Validate against FreeBSD `cpu_set_user_tls()` behavior (already referenced in comment).

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_cpu.h`
- **Purpose:** Core AArch64 BSD-user CPU init/execute loop/clone helpers.
- **Important symbols/config:** `TARGET_DEFAULT_CPU_MODEL`, `target_cpu_init`, `target_cpu_loop`, `target_cpu_clone_regs`, `target_cpu_reset`; exception handling for `EXCP_*`; syscall decode via `x8` and `TARGET_FREEBSD_NR_{syscall,__syscall}`.
- **Dependencies:** ARM feature checks, syscall dispatcher `do_freebsd_syscall`, signal injection helpers, syndrome decode (`syn_get_ec`, `extract32`), pending-signal processing.
- **Integration role:** Main trap-to-host mediation loop for user-mode emulation: syscalls, faults-to-signals, restart semantics, atomic stepping.
- **Risks:** Fault-to-signal mapping relies on FSC tables; missing/changed FSC codes could abort via `g_assert_not_reached()`. `target_cpu_clone_regs` writes `env->regs[]` while most code uses `xregs[]`, worth verifying structure aliasing for AArch64 path.
- **Study notes:** This file is the highest-value control-flow point for behavior debugging in BSD-user AArch64.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_elf.h`
- **Purpose:** Defines AArch64 ELF constants and auxv HWCAP/HWCAP2 generation.
- **Important symbols/config:** `ELF_*` arch constants, `ELF_START_MMAP`, `ELF_ET_DYN_LOAD_ADDR`, large `ARM_HWCAP_*`/`ARM_HWCAP2_*` bit enums, `get_elf_hwcap()`, `get_elf_hwcap2()`.
- **Dependencies:** `ARMCPU`, `thread_cpu`, `cpu_isar_feature(...)` feature probes.
- **Integration role:** Controls what CPU capabilities guest userland sees via ELF auxiliary vectors.
- **Risks:** Feature-bit drift vs kernel/userspace expectations can cause wrong runtime dispatch in guest libs; header static functions depend on global `thread_cpu` context.
- **Study notes:** Compare advertised bits with FreeBSD arm64 auxv conventions and QEMU ARM feature model coverage.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_reg.h`
- **Purpose:** Defines FreeBSD arm64 register dump structs and copy-out helper.
- **Important symbols/config:** `target_reg_t`, `target_fpreg_t`, `target_copy_regs`.
- **Dependencies:** `Int128`, `CPUARMState`, `pstate_read`, `tswapal`.
- **Integration role:** Used for ptrace/core-dump/signal or other register-export paths requiring target layout.
- **Risks:** FP register struct exists but no helper populates it here; potential partial-state exports depending on callsites.
- **Study notes:** Confirm where `target_fpreg_t` is filled and consumed.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_signal.h`
- **Purpose:** Declares AArch64 signal ABI constants and `mcontext`/`sigframe` layouts.
- **Important symbols/config:** register index macros, `TARGET_INSN_SIZE`, `TARGET_SZSIGCODE`, `TARGET_{MIN}SIGSTKSZ`, `target_gpregs`, `target_fpregs`, `target__mcontext`, `target_sigframe`, `TARGET_MCONTEXT_SIZE`, `TARGET_UCONTEXT_SIZE`, `TARGET_SIGSTACK_ALIGN`.
- **Dependencies:** `cpu.h`, `target_os_ucontext.h`, `Int128`, `target_siginfo_t`.
- **Integration role:** Structural contract used by signal setup/trampoline/sigreturn code.
- **Risks:** Hardcoded structure sizes are ABI-sensitive and can desync from upstream OS headers.
- **Study notes:** Keep this in sync with FreeBSD `ucontext.h` and consumers in `signal.c`.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_sigtramp.h`
- **Purpose:** Generates in-memory AArch64 signal trampoline code for user stack.
- **Important symbols/config:** `setup_sigtramp(offset, sigf_uc, sys_sigreturn)`, 9-word `sigtramp_code[]`, `TARGET_SZSIGCODE`.
- **Dependencies:** syscall numbers (`TARGET_FREEBSD_NR_exit`), `tswap32s`, `memcpy_to_target`.
- **Integration role:** Provides guest-return path from signal handler into `sigreturn`, with fallback `exit`.
- **Risks:** Instruction immediate encoding assumes syscall numbers fit encoding scheme; trampoline bytes are ABI/ISA fragile.
- **Study notes:** Verify literal instruction encoding against AArch64 `movz/svc/b` semantics.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_sysarch.h`
- **Purpose:** AArch64 `sysarch()` emulation hook (currently stubbed).
- **Important symbols/config:** `do_freebsd_arch_sysarch` always returns `-TARGET_EOPNOTSUPP`; `do_freebsd_arch_print_sysarch` empty.
- **Dependencies:** `target_syscall.h`, `target_arch.h`.
- **Integration role:** Placeholder for machine-dependent syscall handling.
- **Risks:** Any guest relying on `sysarch()` features will fail; unconditional `fprintf(stderr, "sysarch")` can generate noisy logs.
- **Study notes:** Implement op decoding per FreeBSD `sys_machdep.c` if compatibility issues appear.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_thread.h`
- **Purpose:** Thread/process startup register setup helpers.
- **Important symbols/config:** `target_thread_set_upcall`, `target_thread_init`, stack alignment via `ROUND_DOWN(..., 16)`.
- **Dependencies:** `CPUARMState`, `target_pt_regs`, `image_info`.
- **Integration role:** Initializes entry `pc`, `sp`, and initial argument registers for new threads/process images.
- **Risks:** Minimal register initialization may miss less-common ABI state requirements; correctness depends on surrounding generic startup code.
- **Study notes:** Cross-check with FreeBSD `cpu_set_upcall_kse()` and process ABI expectations for initial `x0`.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_arch_vmparam.h`
- **Purpose:** FreeBSD/arm64 virtual memory parameter constants and small ABI helpers.
- **Important symbols/config:** `TARGET_MAXTSIZ/DFLDSIZ/MAXDSIZ/DFLSSIZ/MAXSSIZ/SGROWSIZ`, `TARGET_VM_MAXUSER_ADDRESS`, `TARGET_USRSTACK`, `get_sp_from_cpustate`, `set_second_rval`, `get_second_rval`.
- **Dependencies:** `cpu.h`, size macros (`GiB`, `MiB`, `KiB`).
- **Integration role:** Feeds generic BSD-user memory layout/resource-limit logic and syscall return-value helpers.
- **Risks:** Address-limit constants are policy-sensitive; mismatch with kernel conventions can affect mmap/stack placement.
- **Study notes:** Validate limits against current FreeBSD arm64 VM map assumptions.

### `sources/virtualization-containers/qemu/bsd-user/aarch64/target_syscall.h`
- **Purpose:** AArch64 syscall ABI register documentation and `pt_regs` layout.
- **Important symbols/config:** `struct target_pt_regs { regs[31], sp, pc, pstate }`, `TARGET_HW_MACHINE`, `TARGET_HW_MACHINE_ARCH`.
- **Dependencies:** standard integer types.
- **Integration role:** Shared register container for init/clone/syscall entry paths in BSD-user.
- **Risks:** Comment clarity issue (`rsp` naming in comment is x86-like), but structure itself is straightforward.
- **Study notes:** Keep aligned with other arch-specific register users (`target_arch_cpu.h`, `target_arch_thread.h`).

