# Research: sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_sigtramp.h

Source group: `group-036098-3eb3f7c2d6d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/bsd-user/riscv/signal.c`

- **Purpose**: Implements RISC-V BSD-user signal frame setup/restore paths and mcontext marshaling between QEMU CPU state and target user ABI structs.
- **Important symbols/config**:
  - `set_sigtramp_args(...)`: loads handler call ABI (`a0/a1/a2`, `pc`, `sp`, `ra`).
  - `setup_sigframe_arch(...)`: fills `sf_uc.uc_mcontext` via `get_mcontext`.
  - `get_mcontext(...)` / `set_mcontext(...)`: full GPR<->`target_mcontext_t` mapping with `tswap64`.
  - `TARGET_MC_GET_CLEAR_RET` handling clears return/error registers in saved context.
  - `get_ucontext_sigreturn(...)`: identifies ucontext pointer for sigreturn flow.
- **Dependencies**: `qemu.h`, `CPURISCVState`, `target_sigframe`, `target_sigaction`, endian helpers (`tswap64`), signal layout macros/constants.
- **Integration role**: Core bridge between exception/signal delivery engine and FreeBSD-compatible userland signal ABI for RISC-V in BSD-user mode.
- **Risks**:
  - Register index mismatch would corrupt handler state or sigreturn restore.
  - Hardcoded `ra = TARGET_PS_STRINGS - TARGET_SZSIGCODE` assumes sigtramp placement contract holds.
  - No explicit FP register save/restore here; depends on broader signal/mcontext policy.
- **Study notes**: Compare comments point to FreeBSD kernel `sendsig/get_mcontext/set_mcontext/sys_sigreturn`; this file mirrors that ABI contract closely.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target.h`

- **Purpose**: Tiny arch policy hook for syscall argument pairing behavior.
- **Important symbols/config**: `regpairs_aligned(...)` always `false` for riscv64 ABI.
- **Dependencies**: Used by generic BSD-user syscall argument decoding helpers.
- **Integration role**: Ensures 64-bit args are not treated with pair-alignment rules used on some 32-bit ABIs.
- **Risks**: Low; wrong value would shift syscall argument interpretation.
- **Study notes**: Comment typo (“aarch”) suggests copied template, but behavior itself is clear.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch.h`

- **Purpose**: Declares RISC-V arch-specific CPU TLS setter.
- **Important symbols/config**: `target_cpu_set_tls(CPURISCVState*, target_ulong)`.
- **Dependencies**: `qemu.h`, implemented in `target_arch_cpu.c`.
- **Integration role**: Public arch hook used by thread/TLS setup code.
- **Risks**: Signature drift between declaration/definition would break build.
- **Study notes**: Minimal arch interface surface by design.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_cpu.c`

- **Purpose**: Implements TLS register setup semantics for RISC-V FreeBSD user emulation.
- **Important symbols/config**:
  - `TP_OFFSET 16`
  - `target_cpu_set_tls(...)` sets `env->gpr[xTP] = newtls + TP_OFFSET`.
- **Dependencies**: `target_arch.h`, `CPURISCVState` register enum (`xTP`).
- **Integration role**: Applies FreeBSD/RISC-V thread-pointer convention during thread init/clone/settls paths.
- **Risks**: Hardcoded offset is ABI-sensitive; wrong value breaks TLS access in guest binaries.
- **Study notes**: Explicitly mapped to kernel `cpu_set_user_tls()` behavior.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_cpu.h`

- **Purpose**: Inline arch CPU lifecycle/runtime helpers: init, exec loop, clone-reg handling, reset stub.
- **Important symbols/config**:
  - `TARGET_DEFAULT_CPU_MODEL "max"`.
  - `target_cpu_init(...)`: copies trapframe regs into `env`.
  - `target_cpu_loop(...)`: exception dispatch, syscall handling, signal injection.
  - Syscall number from `xT0`; args from `xA0..xA7`; return/error via `xA0` and `xT0`.
  - Handles `TARGET_ERESTART` and `TARGET_EJUSTRETURN`.
- **Dependencies**: `target_arch.h`, `signal-common.h`, QEMU exec APIs (`cpu_exec*`, `qemu_process_cpu_events`), BSD syscall dispatcher (`do_freebsd_syscall`), signal helpers.
- **Integration role**: Main run loop for BSD-user RISC-V; connects translated CPU exceptions to syscall and signal subsystems.
- **Risks**:
  - Trap switch default aborts process for unhandled exceptions.
  - Syscall ABI assumptions (syscall no in `t0`) must match guest/kernel ABI shim.
  - Return-path flag semantics in `xT0` are critical and easy to regress.
- **Study notes**: This is the highest-impact file for runtime correctness and syscall/signal behavior.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_elf.h`

- **Purpose**: Defines ELF loader/core-dump arch constants and hwcap reporting for RISC-V.
- **Important symbols/config**:
  - `elf_check_arch(x) == EM_RISCV`, `ELFCLASS64`, `ELFDATA2LSB`.
  - `ELF_START_MMAP 0x80000000`, `ELF_ET_DYN_LOAD_ADDR 0x100000`.
  - `ELF_HWCAP` from `cpu->env.misa_ext_mask`.
  - `USE_ELF_CORE_DUMP`, `ELF_EXEC_PAGESIZE 4096`.
- **Dependencies**: `RISCVCPU`, `thread_cpu`, ELF constants/macros.
- **Integration role**: Governs loader acceptance, mmap base defaults, auxv hwcap exposure, core dump settings.
- **Risks**:
  - HWCAP derived directly from emulated ISA mask; mismatches affect guest feature probing.
  - Address constants influence ASLR/layout compatibility.
- **Study notes**: Good checkpoint when debugging loader failures or guest “unsupported ISA extension” detection issues.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_reg.h`

- **Purpose**: Defines target register snapshot structs and helper to export CPU regs to target layout.
- **Important symbols/config**:
  - `target_reg_t`, `target_fpreg_t`.
  - `target_copy_regs(...)` maps `env->gpr[]`/`pc` into ABI-ordered fields with `tswapal`.
- **Dependencies**: `CPURISCVState`, byte-swap helpers/macros.
- **Integration role**: Used for ptrace/core/signal/trapframe-compatible register reporting.
- **Risks**:
  - Missing/incorrect fields (e.g., `sstatus` present in struct but not assigned here) may leave partial state depending on caller expectations.
  - Mapping errors are subtle and architecture-specific.
- **Study notes**: Compare with `signal.c` mappings to ensure consistency between exported trapframe and mcontext paths.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_signal.h`

- **Purpose**: Declares RISC-V signal ABI data structures/sizes and stack/trampoline constants.
- **Important symbols/config**:
  - `TARGET_INSN_SIZE 4`, `TARGET_SZSIGCODE = 7 * insn`.
  - `TARGET_MINSIGSTKSZ`, `TARGET_SIGSTKSZ`.
  - `target_gpregs`, `target_fpregs`, `target_mcontext_t`, `target_sigframe`.
  - `TARGET_MCONTEXT_SIZE 864`, `TARGET_UCONTEXT_SIZE 936`.
  - `TARGET_SIGSTACK_ALIGN 16`.
- **Dependencies**: `cpu.h`, `target_os_ucontext.h`, `target_siginfo_t`.
- **Integration role**: Single source of truth for signal frame layout consumed by signal setup/restore and sigtramp generation.
- **Risks**:
  - Size/layout drift from OS ABI will break signal handlers/sigreturn.
  - FP validity indicated by `mc_flags`; incorrect use can lose FP context.
- **Study notes**: ABI layout file; any edits require strict binary-compat verification.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_sigtramp.h`

- **Purpose**: Emits RISC-V signal trampoline machine code into guest memory.
- **Important symbols/config**:
  - `setup_sigtramp(offset, sigf_uc, sys_sigreturn)`.
  - 7 instructions: compute `a0 = sp + sigf_uc`, `li t0, sys_sigreturn`, `ecall`, fallback `exit`, then loop.
  - Uses `TARGET_FREEBSD_NR_exit`, `TARGET_SZSIGCODE`, `memcpy_to_target`.
- **Dependencies**: syscall number macros, endian constant encoding helper `const_le32`, target memory copy helper.
- **Integration role**: Provides user-space return stub invoked via `ra` from signal handler path.
- **Risks**:
  - Immediate-field encoding assumes values fit instruction encoding pattern used.
  - Any mismatch with `TARGET_SZSIGCODE` or `set_sigtramp_args` return address placement breaks returns from signals.
- **Study notes**: Tight coupling with `signal.c` (`ra` target) and `target_arch_signal.h` size constant.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_sysarch.h`

- **Purpose**: Stub arch-specific `sysarch()` emulation for RISC-V.
- **Important symbols/config**:
  - `do_freebsd_arch_sysarch(...)` returns `-TARGET_EOPNOTSUPP`.
  - `do_freebsd_arch_print_sysarch(...)` logs unknown op.
- **Dependencies**: `target_syscall.h`, `target_arch.h`, logging macro `gemu_log`.
- **Integration role**: Placeholder hook satisfying generic syscall framework.
- **Risks**: Guest software relying on RISC-V `sysarch` ops will fail with `EOPNOTSUPP`.
- **Study notes**: Useful extension point if future FreeBSD/RISC-V arch ops need emulation.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_thread.h`

- **Purpose**: Thread entry and initial register setup helpers.
- **Important symbols/config**:
  - `target_thread_set_upcall(...)`: sets aligned stack, `pc=entry`, `a0=arg`.
  - `target_thread_init(...)`: seeds initial `sepc`, `ra`, `a0=start_stack`, aligned `sp`.
- **Dependencies**: `CPURISCVState`, `target_pt_regs`, `image_info`, `ROUND_DOWN`.
- **Integration role**: Used by clone/thread creation and exec startup path to establish ABI-compliant entry state.
- **Risks**: Stack alignment and initial register conventions are strict; errors cause early crashes.
- **Study notes**: Mirrors kernel `cpu_set_upcall` and `exec_setregs` behavior per comments.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_arch_vmparam.h`

- **Purpose**: RISC-V user VM limits/address-space constants plus small ABI register helpers.
- **Important symbols/config**:
  - Text/data/stack defaults and maxima (`TARGET_MAXTSIZ`, `TARGET_DFLDSIZ`, etc.).
  - User VA range: `0x0` to `0x0000004000000000`.
  - `TARGET_USRSTACK = MAXUSER - PAGE_SIZE`.
  - Helpers: `get_sp_from_cpustate`, `set_second_rval`, `get_second_rval` (`a1` as second retval).
- **Dependencies**: `cpu.h`, register index macros.
- **Integration role**: Feeds generic BSD-user mmap/stack/resource-limit and syscall return plumbing.
- **Risks**:
  - VA bounds/stack top mismatches can impact loader mappings and guard behavior.
  - Second return register convention must stay consistent with syscall layer.
- **Study notes**: Key constants for debugging address-space layout and stack placement issues.

---

## `sources/virtualization-containers/qemu/bsd-user/riscv/target_syscall.h`

- **Purpose**: Defines syscall trapframe register container and machine identity strings.
- **Important symbols/config**:
  - `struct target_pt_regs { abi_ulong regs[32]; abi_ulong sepc; }`
  - `UNAME_MACHINE "riscv64"`
  - `TARGET_HW_MACHINE "riscv"`, `TARGET_HW_MACHINE_ARCH "riscv64"`.
- **Dependencies**: `abi_ulong` types and consumers in init/syscall code.
- **Integration role**: Shared ABI struct for syscall/exec/thread register transfer and uname/sysctl identity reporting.
- **Risks**: Identity strings influence guest platform detection; wrong values may trigger wrong codepaths in guest userland.
- **Study notes**: Small but foundational header referenced by multiple arch hooks.

