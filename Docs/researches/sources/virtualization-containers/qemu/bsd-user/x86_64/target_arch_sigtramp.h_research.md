# Research: sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_sigtramp.h

Source group: `group-036099-087ecae21d78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/signal.c`
- **Purpose:** Architecture-specific signal frame/mcontext glue for BSD-user x86_64; intended to map `CPUX86State` to FreeBSD-style `ucontext/mcontext` during signal delivery and `sigreturn`.
- **Important symbols/config:**
  - `set_sigtramp_args(...)`, `setup_sigframe_arch(...)`
  - `get_mcontext(...)`, `set_mcontext(...)`, `get_ucontext_sigreturn(...)`
  - Current behavior is mostly stubbed (`-TARGET_EOPNOTSUPP`), except `setup_sigframe_arch` calls `get_mcontext`.
- **Dependencies:** `qemu.h` signal machinery types (`target_sigframe`, `target_sigaction`), `CPUX86State`, errno constants, and expected ABI structs from `target_arch_signal.h`.
- **Integration role:** Critical path for correct signal delivery/return; currently incomplete, likely limiting compatibility for apps relying on full signal context restoration.
- **Risks:** Incomplete implementation means broken `sigreturn` semantics, possible inability to unwind/restore FP/segment/base registers, and subtle runtime failures under signal-heavy workloads.
- **Study notes:** Compare with referenced FreeBSD kernel sources in comments (`machdep.c`, `exec_machdep.c`) and other QEMU target implementations to reconstruct required register/FP/base handling.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target.h`
- **Purpose:** Tiny x86_64 target-common policy hook.
- **Important symbols/config:** `regpairs_aligned(void *cpu_env)` returns `false`, documenting that x86_64 syscall args are naturally 64-bit, no register-pair packing.
- **Dependencies:** Consumed by generic syscall argument extraction paths.
- **Integration role:** Affects ABI argument decoding logic shared by BSD-user core.
- **Risks:** Low; wrong value would corrupt argument parsing on some architectures, but here it is straightforward.
- **Study notes:** Cross-check where `regpairs_aligned` is used to confirm no special casing needed for this target.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch.h`
- **Purpose:** Declares x86_64 BSD-user arch helper APIs.
- **Important symbols/config:** `bsd_x86_64_write_dt`, `bsd_x86_64_set_idt`, `bsd_x86_64_set_idt_base`; `target_cpu_set_tls(env, newtls)` defined empty.
- **Dependencies:** Implementations in `target_arch_cpu.c`; included by CPU init/loop code.
- **Integration role:** Interface boundary between generic arch init code and descriptor-table helpers.
- **Risks:** Empty TLS macro suggests missing/alternate TLS setup path; potential thread-local behavior gaps if not handled elsewhere.
- **Study notes:** Track all TLS setup call sites to verify whether this macro is intentionally no-op for BSD-user x86_64.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_cpu.c`
- **Purpose:** Runtime CPU helper implementations: TSC source, descriptor-table entry writers, IDT pointer management.
- **Important symbols/config:**
  - `cpu_get_tsc` uses `cpu_get_host_ticks()`.
  - `bsd_x86_64_write_dt` builds 8-byte descriptor entries.
  - `set_gate64` builds 16-byte IDT gate entries.
  - `bsd_x86_64_set_idt_base` stores host pointer via `g2h_untagged`.
- **Dependencies:** `cpu.h`, `qemu/timer.h`, endianness helper `tswap32`, guest-to-host pointer conversion.
- **Integration role:** Supports `target_cpu_init` (in header) by materializing GDT/IDT entries used by emulated userspace execution.
- **Risks:** Descriptor bit packing errors would be catastrophic but logic matches standard x86 layout style; `idt_table` global/static implies single active table pointer at a time.
- **Study notes:** Validate whether multi-CPU/threaded BSD-user scenarios can safely rely on global `idt_table`, or if per-CPU storage is expected by design.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_cpu.h`
- **Purpose:** Inline arch-specific CPU lifecycle: init, execution loop, clone register setup, reset.
- **Important symbols/config:**
  - `TARGET_DEFAULT_CPU_MODEL "qemu64"`.
  - `target_cpu_init`: enables protected mode + long mode, sets control regs, loads initial GP regs, allocates/configures IDT/GDT, segment loads.
  - `target_cpu_loop`: handles traps (`EXCP_SYSCALL`, `EXCP_INTERRUPT`, `EXCP_ATOMIC`, default abort), dispatches `do_freebsd_syscall`, then `process_pending_signals`.
  - Syscall error mapping: negative errno range toggles carry flag.
- **Dependencies:** many core helpers (`cpu_exec*`, `qemu_process_cpu_events`, `target_mmap`, descriptor helpers, syscall dispatcher, signal processing).
- **Integration role:** Central execution engine for BSD-user x86_64 target; bridges translated CPU exceptions to syscall/signal semantics.
- **Risks:** Hard-abort on unknown exceptions reduces resilience; manual IDT setup is minimal; correctness depends on precise register/flag conventions.
- **Study notes:** Good anchor file for understanding end-to-end control flow (load image -> init CPU -> run loop -> syscall/signal interop).

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_elf.h`
- **Purpose:** ELF ABI constants for x86_64 BSD-user.
- **Important symbols/config:** `ELF_ET_DYN_LOAD_ADDR`, `ELF_CLASS=ELFCLASS64`, `ELF_DATA=ELFDATA2LSB`, `ELF_ARCH=EM_X86_64`, `ELF_HWCAP=0`, `USE_ELF_CORE_DUMP`, `ELF_EXEC_PAGESIZE=4096`.
- **Dependencies:** Generic ELF loader/core-dump code consumes these macros.
- **Integration role:** Defines loader behavior and architecture checks for target binaries.
- **Risks:** Fixed ET_DYN load addr must stay consistent with VM layout assumptions to avoid mapping conflicts.
- **Study notes:** Compare with other BSD-user arches to understand why HWCAP auxv entries are intentionally disabled.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_reg.h`
- **Purpose:** FreeBSD amd64 register/FPU structure definitions and CPU-state-to-regset copy helper.
- **Important symbols/config:**
  - `target_reg_t`, `target_fpreg_t` layout mirrors FreeBSD headers.
  - `target_copy_regs(...)` maps `env->regs`, segment selectors, flags, RIP/RSP into `target_reg_t`.
- **Dependencies:** `CPUX86State` layout and register indices (`R_EAX`, etc.).
- **Integration role:** Used for ptrace/signal/core-dump style register exposure.
- **Risks:** Commented `r_trapno` (`XXX`) indicates incomplete trap metadata mapping; `r_err` source ambiguity noted by comment.
- **Study notes:** Verify struct packing/field widths against target OS ABI to prevent silent debug/syscall ABI mismatches.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_signal.h`
- **Purpose:** Signal ABI data structures/constants for x86_64 FreeBSD compatibility.
- **Important symbols/config:**
  - `TARGET_MINSIGSTKSZ`, `TARGET_SIGSTKSZ`, `TARGET_SIGSTACK_ALIGN`.
  - `target_mcontext_t` extensive register/FP/base state fields, fixed size macros `TARGET_MCONTEXT_SIZE`/`TARGET_UCONTEXT_SIZE`.
  - `struct target_sigframe` layout including `sf_uc` and `sf_si`.
- **Dependencies:** `cpu.h`, `target_os_ucontext.h`, generic signal delivery code.
- **Integration role:** Defines memory layout written/read by signal setup and sigreturn paths.
- **Risks:** Any mismatch with real FreeBSD ABI breaks handlers/sigreturn; especially sensitive around FP/XSTATE pointers and alignment.
- **Study notes:** Since `signal.c` is mostly stubbed, this header appears ahead of implementation maturity.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_sigtramp.h`
- **Purpose:** Stub for signal trampoline setup.
- **Important symbols/config:** `setup_sigtramp(...)` currently returns `0` and emits no code (`TARGET_SZSIGCODE` is also `0` in signal header).
- **Dependencies:** Signal setup framework that may call this hook.
- **Integration role:** Placeholder for arch-specific sigtramp injection; effectively disabled.
- **Risks:** If runtime expects real trampoline bytes, signal return path may rely solely on alternate mechanisms; portability/compat risk.
- **Study notes:** Confirm whether BSD-user x86_64 uses VDSO/kernel-provided return conventions instead of injected trampoline.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_sysarch.h`
- **Purpose:** Emulates FreeBSD `sysarch(2)` arch operations for x86_64.
- **Important symbols/config:**
  - Implements `SET_FSBASE/SET_GSBASE` and `GET_FSBASE/GET_GSBASE`.
  - Uses `get_user`/`put_user` and returns `-TARGET_EFAULT`/`-TARGET_EINVAL`.
  - Logging helper `do_freebsd_arch_print_sysarch`.
- **Dependencies:** `target_syscall.h` op constants, x86 segment loader (`cpu_x86_load_seg`), guest memory access helpers.
- **Integration role:** Required for thread-local storage setup and runtime libraries that manipulate FS/GS base.
- **Risks:** Other `sysarch` ops are unimplemented (`XXX handle the others`), which can break software expecting broader FreeBSD arch controls.
- **Study notes:** This file is one of the few non-stubbed arch syscalls; verify coverage against real-world FreeBSD userland needs.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_thread.h`
- **Purpose:** Thread bootstrap/upcall helpers.
- **Important symbols/config:**
  - `target_thread_init` initializes initial ABI registers/stack alignment for program start (`rsp` 16-byte aligned ABI style, `rip=entry`, `rdi=start_stack`).
  - `target_thread_set_upcall` is stubbed (`XXX`).
- **Dependencies:** `target_pt_regs`, `image_info`.
- **Integration role:** Startup path is implemented; advanced thread upcall path appears incomplete.
- **Risks:** Missing upcall setup may affect FreeBSD threading/runtime mechanisms relying on kernel-style upcall semantics.
- **Study notes:** Compare with other BSD-user architectures to determine expected upcall register contract.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_arch_vmparam.h`
- **Purpose:** VM/resource-limit constants and small CPU-state helpers for x86_64 target.
- **Important symbols/config:**
  - Defines text/data/stack limits (`TARGET_MAXTSIZ`, `TARGET_DFLDSIZ`, etc.).
  - User address space top: `TARGET_VM_MAXUSER_ADDRESS`; stack top `TARGET_USRSTACK`.
  - Helpers: `get_sp_from_cpustate`, `set_second_rval`.
- **Dependencies:** `cpu.h` for `MiB/GiB/KiB`, `CPUX86State`, register indices.
- **Integration role:** Guides memory layout and syscall return conventions (secondary retval in `R_EDX`).
- **Risks:** Hardcoded limits must match FreeBSD ABI expectations; mismatch could affect loader/mmap/brk behavior.
- **Study notes:** Useful for diagnosing address-space collisions and stack growth behavior in emulated processes.

## FILE: `sources/virtualization-containers/qemu/bsd-user/x86_64/target_syscall.h`
- **Purpose:** x86_64 target syscall/ABI type and constant definitions.
- **Important symbols/config:**
  - `struct target_pt_regs` register frame layout.
  - Segment selectors `__USER_CS`/`__USER_DS`.
  - LDT/GDT constants, `target_modify_ldt_ldt_s`.
  - SysV IPC structs (`target_ipc64_perm`, `target_msqid64_ds`).
  - FreeBSD `sysarch` op constants (i386 + amd64 variants).
  - Uname/machine identifiers.
- **Dependencies:** Consumed across syscall emulation, CPU init, arch sysarch handling.
- **Integration role:** Foundational ABI contract header for register passing and syscall-adjacent data structures.
- **Risks:** Layout drift vs FreeBSD kernel headers would cause ABI breakage; presence of i386 constants in amd64 header needs careful call-site filtering.
- **Study notes:** Treat as canonical target ABI map; cross-verify every struct against the exact FreeBSD version QEMU intends to emulate.

