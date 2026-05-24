# Research: sources/virtualization-containers/qemu/bsd-user/i386/target_arch_sigtramp.h

Source group: `group-036096-8020e31389c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/signal.c`
- **Purpose:** i386/FreeBSD user-mode signal frame and context glue (`set_sigtramp_args`, `setup_sigframe_arch`, `get_mcontext`, `set_mcontext`, sigreturn ucontext extraction).
- **Important symbols/config:** `target_sigframe`, `target_mcontext_t`, `TARGET_EOPNOTSUPP`; only `setup_sigframe_arch()` does real work via `get_mcontext()`.
- **Dependencies:** `qemu/osdep.h`, local `qemu.h`, `CPUX86State`, target signal/ucontext structs.
- **Integration role:** called by BSD-user signal delivery/return path; architecture-specific part of generic signal pipeline.
- **Risks:** major functionality is stubbed (`XXX`, returns `-TARGET_EOPNOTSUPP`), so full mcontext save/restore and sigreturn compatibility are incomplete.
- **Study notes:** compare with referenced FreeBSD kernel paths in comments (`machdep.c`, `exec_machdep.c`) to implement correct trapframe/mcontext mapping.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target.h`
- **Purpose:** tiny i386 target-common behavior.
- **Important symbols/config:** `regpairs_aligned()` returns `false` (i386 does not pair registers for 64-bit args).
- **Dependencies:** none beyond base types (`bool`).
- **Integration role:** informs syscall argument marshaling ABI behavior in shared BSD-user code.
- **Risks:** low; single ABI policy point.
- **Study notes:** verify all syscall decoding paths consistently honor this policy.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch.h`
- **Purpose:** architecture interface declarations for i386 BSD-user CPU descriptor-table/IDT helpers.
- **Important symbols/config:** `bsd_i386_write_dt`, `bsd_i386_set_idt`, `bsd_i386_set_idt_base`; `target_cpu_set_tls(env, newtls)` is an empty macro.
- **Dependencies:** implemented in `target_arch_cpu.c`.
- **Integration role:** shared contract used by CPU init path.
- **Risks:** empty TLS macro suggests missing/disabled TLS setter hook at this layer.
- **Study notes:** trace if TLS is handled via `sysarch` FS/GS base instead.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch_cpu.c`
- **Purpose:** i386 CPU-side helpers for TSC access and descriptor/interrupt table entry construction.
- **Important symbols/config:** static `idt_table`; `cpu_get_tsc()` uses host ticks; `bsd_i386_write_dt()` builds GDT descriptors; `set_gate()` + `bsd_i386_set_idt()` build IDT gates; `bsd_i386_set_idt_base()` maps target base with `g2h_untagged`.
- **Dependencies:** `cpu.h`, `qemu/timer.h`, `tswap32`, `g2h_untagged`.
- **Integration role:** backing implementation used by `target_cpu_init()` to construct x86 segmentation and interrupt metadata.
- **Risks:** assumes valid mapped memory and correct endianness swapping; minimal gate fields set because user-mode emulation only.
- **Study notes:** verify descriptor bit packing against Intel format if extending beyond current limited usage.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch_cpu.h`
- **Purpose:** core i386 BSD-user runtime: CPU init, main exec loop, clone/reset helpers.
- **Important symbols/config:**
  - `TARGET_DEFAULT_CPU_MODEL "qemu32"`.
  - `target_cpu_init()`: sets CR0/CR4/hflags, register state from `target_pt_regs`, allocates/maps IDT+GDT, installs user segments, sets syscall gates (notably vector `0x80` DPL3).
  - `target_cpu_loop()`: handles traps (`0x80`, `EXCP_*`), decodes FreeBSD syscall args from user stack, calls `do_freebsd_syscall`, maps negative errno to carry flag semantics, processes pending signals.
  - `target_cpu_clone_regs()`, `target_cpu_reset()`.
- **Dependencies:** `signal-common.h`, `target_arch.h`, memory helpers (`target_mmap`, `get_user_s32`), exec engine (`cpu_exec*`), syscall/signal hooks.
- **Integration role:** central architecture loop connecting translated execution, syscall ABI emulation, and signal delivery.
- **Risks:** manual arg decoding is fragile; default exception path aborts process; Wine-specific FS selector hack indicates compatibility tradeoff.
- **Study notes:** high-value file for behavior debugging (syscall ABI, exception handling, segment setup).

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch_elf.h`
- **Purpose:** i386 ELF ABI constants for loader/core-dump behavior.
- **Important symbols/config:** `ELF_ET_DYN_LOAD_ADDR 0x01001000`, `elf_check_arch` accepts `EM_386|EM_486`, `ELF_CLASS32`, `ELFDATA2LSB`, `USE_ELF_CORE_DUMP`, page size `4096`, `ELF_HWCAP 0`.
- **Dependencies:** generic ELF loader macros/types.
- **Integration role:** drives executable validation and aux/loader policy for target binaries.
- **Risks:** fixed load address and no HWCAP publication may affect edge compatibility expectations.
- **Study notes:** compare with other target arches for PIE/base-address policy differences.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch_reg.h`
- **Purpose:** FreeBSD i386 register structure definitions and CPU-state-to-regset copier.
- **Important symbols/config:** `target_reg_t`, `target_fpreg_t`, `target_copy_regs()`.
- **Dependencies:** `CPUX86State` layout (`regs[]`, `segs[]`, `error_code`, `eip`, `eflags`).
- **Integration role:** used for ptrace/core/signal/ucontext style register materialization.
- **Risks:** several fields marked `XXX` (e.g., `r_isp`, `r_trapno`) are not populated; may reduce fidelity.
- **Study notes:** check consumers that rely on omitted fields before adding completeness.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch_signal.h`
- **Purpose:** i386 FreeBSD signal ABI data structures/constants.
- **Important symbols/config:** `TARGET_SZSIGCODE 0`, stack sizes (`TARGET_MINSIGSTKSZ`, `TARGET_SIGSTKSZ`), large `target_mcontext_t`, `TARGET_MCONTEXT_SIZE 640`, `TARGET_UCONTEXT_SIZE 704`, `target_sigframe`, `TARGET_SIGSTACK_ALIGN 8`.
- **Dependencies:** `cpu.h`, `target_os_ucontext.h`, `target_siginfo_t`.
- **Integration role:** defines on-stack frame/ucontext binary layout used by signal delivery and sigreturn.
- **Risks:** strict binary layout sensitivity; any mismatch breaks guest signal handlers.
- **Study notes:** pair with `signal.c` stubs; structure appears mostly modeled from FreeBSD kernel ABI.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch_sigtramp.h`
- **Purpose:** placeholder for i386 signal trampoline setup.
- **Important symbols/config:** `setup_sigtramp()` currently returns `0` and emits no code.
- **Dependencies:** called by higher-level signal setup logic.
- **Integration role:** would normally place/prepare sigtramp code or metadata on target stack.
- **Risks:** trampoline behavior is effectively unimplemented here.
- **Study notes:** confirm whether FreeBSD path relies on kernel-provided/userland trampoline instead of inline generation.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch_sysarch.h`
- **Purpose:** emulates FreeBSD `sysarch(2)` operations for i386.
- **Important symbols/config:** `do_freebsd_arch_sysarch()` supports `GET/SET_{FSBASE,GSBASE}`; uses `cpu_x86_load_seg`, directly sets/reads `env->segs[idx].base`; unsupported ops return `-TARGET_EINVAL`; EFAULT on bad user pointers.
- **Dependencies:** `target_syscall.h`, user memory access helpers (`get_user`, `put_user`), CPU segment helpers.
- **Integration role:** key thread-local storage base management path for i386 binaries.
- **Risks:** most `sysarch` ops are unimplemented (`GET/SET_LDT`, I/O perms, vm86), limiting compatibility.
- **Study notes:** this is the practical TLS hook given empty `target_cpu_set_tls` macro.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch_thread.h`
- **Purpose:** thread start/upcall architecture glue.
- **Important symbols/config:** `target_thread_set_upcall()` stubbed (`XXX`); `target_thread_init()` sets initial `esp/eip`, forces `edx=0` per SVR4 i386 ABI note.
- **Dependencies:** `target_pt_regs`, `image_info`.
- **Integration role:** initializes new thread/process entry register state.
- **Risks:** missing upcall setup may affect threading models needing FreeBSD-specific upcall semantics.
- **Study notes:** `edx` ABI note is important for dynamic linker/fini handling compatibility.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_arch_vmparam.h`
- **Purpose:** i386 virtual-memory policy constants and small register helpers.
- **Important symbols/config:** text/data/stack limits, `TARGET_RESERVED_VA 0xf7000000`, `TARGET_USRSTACK 0xbfc00000`; `get_sp_from_cpustate()` reads `R_ESP`; `set_second_rval()` writes `R_EDX`.
- **Dependencies:** `cpu.h`, `CPUX86State`.
- **Integration role:** informs mmap/layout/resource defaults and syscall return conventions.
- **Risks:** hard-coded VA/layout constants must match FreeBSD i386 user ABI expectations.
- **Study notes:** useful when debugging address-space collisions or stack placement issues.

## FILE: `sources/virtualization-containers/qemu/bsd-user/i386/target_syscall.h`
- **Purpose:** i386 syscall/ABI definitions shared across BSD-user emulation.
- **Important symbols/config:**
  - Segment selectors: `__USER_CS 0x23`, `__USER_DS 0x2B`.
  - `target_pt_regs` initial register frame.
  - LDT/GDT constants and `target_modify_ldt_ldt_s`.
  - vm86 structs/constants (`target_vm86_regs`, `target_vm86_struct`, plus variants).
  - FreeBSD `sysarch` op numbers (`GET/SET_{FSBASE,GSBASE}` etc.).
  - machine identity macros (`UNAME_MACHINE "i386"`).
- **Dependencies:** base ABI types (`abi_long`, `abi_ulong`).
- **Integration role:** foundational constants/struct layouts used by syscall dispatch, thread init, sysarch emulation, and compatibility reporting.
- **Risks:** many legacy vm86/LDT definitions may be partially unused; wrong constants would cause ABI breakage.
- **Study notes:** treat as ABI contract header; verify any edits against FreeBSD i386 headers before changing.

