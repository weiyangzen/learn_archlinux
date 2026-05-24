# Research: sources/virtualization-containers/qemu/linux-user/or1k/target_errno_defs.h

Source group: `group-036506-4ce701f831f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/qemu/linux-user/or1k/cpu_loop.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/cpu_loop.c)
- Purpose: OpenRISC linux-user execution loop; dispatches CPU exceptions to syscall/signal/atomic handling.
- Important symbols/config: `cpu_loop`, `init_main_thread`, `EXCP_*` switch, syscall ABI mapping (`r3`-`r8` args, return in `r11`), `env->pc +=/-= 4` restart logic.
- Dependencies: `cpu_exec*`, `do_syscall`, `force_sig_fault`, `process_pending_signals`, `cpu_set_gpr/cpu_get_gpr`.
- Integration role: Central trap bridge between translated guest execution and linux-user emulation services.
- Risks/study notes: `EXCP_RANGE`/`EXCP_FPE` are treated as impossible in linux-user and abort; confirm kernel ABI assumptions around `SR.OVE`/`FPSCR.FPEE`.

### [sources/virtualization-containers/qemu/linux-user/or1k/elfload.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/elfload.c)
- Purpose: OR1K ELF helpers for model selection and core-register export.
- Important symbols/config: `get_elf_cpu_model` returns `"any"`; `elf_core_copy_regs` copies 32 GPRs + `pc` + `sr` with `tswapal`.
- Dependencies: `target_elf_gregset_t`/`target_user_regs_struct`, CPU accessor helpers.
- Integration role: Supports ELF loading/core dump correctness for linux-user OR1K.
- Risks/study notes: Endianness conversion correctness depends on `tswapal`; no `eflags` differentiation may hide CPU-variant nuances.

### [sources/virtualization-containers/qemu/linux-user/or1k/meson.build](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/meson.build)
- Purpose: Registers OR1K syscall-number header generator in build system.
- Important symbols/config: `syscall_nr_generators += { 'or1k': generator(...) }`, output `@BASENAME@_nr.h`.
- Dependencies: shell tool `sh`, local `syscallhdr.sh`.
- Integration role: Build-time creation of `TARGET_NR_*` headers from syscall tables.
- Risks/study notes: Generator arguments must stay aligned with `syscallhdr.sh` positional parameters.

### [sources/virtualization-containers/qemu/linux-user/or1k/signal.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/signal.c)
- Purpose: OR1K realtime signal frame setup/restore and sigtrampoline installation.
- Important symbols/config: `target_sigcontext`, `target_ucontext`, `target_rt_sigframe`; `setup_rt_frame`, `do_rt_sigreturn`, `setup_sigtramp`; redzone subtract `128`; stack align to 4.
- Dependencies: user memory helpers (`lock_user_struct`, `__get_user`, `__put_user`), altstack helpers, sigset conversion, trace hooks.
- Integration role: Implements Linux userspace signal ABI so guest handlers and `rt_sigreturn` behave correctly.
- Risks/study notes: Bad/unmapped/misaligned frame forces `SIGSEGV`; SR restore explicitly clears `SR_SM` (supervisor bit), critical for privilege safety.

### [sources/virtualization-containers/qemu/linux-user/or1k/sockbits.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/sockbits.h)
- Purpose: OR1K socket bit definitions reuse generic Linux-user mapping.
- Important symbols/config: single include `../generic/sockbits.h`.
- Dependencies: generic socket ABI header.
- Integration role: Keeps OR1K aligned with shared socket constants.
- Risks/study notes: Architecture-specific divergence would require local overrides; none present.

### [sources/virtualization-containers/qemu/linux-user/or1k/syscall.tbl](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/syscall.tbl)
- Purpose: Source-of-truth syscall number table consumed for generated `TARGET_NR_*`.
- Important symbols/config: mixed ABI tags (`common`, `32`, `64`, `time32`, etc.); OR1K-specific entry `244 or1k or1k_atomic`.
- Dependencies: build generator script parses this format.
- Integration role: Defines syscall ABI surface linux-user OR1K exposes.
- Risks/study notes: Table format/order/sort assumptions are script-sensitive; ABI-tag selection errors can silently misnumber syscalls.

### [sources/virtualization-containers/qemu/linux-user/or1k/syscallhdr.sh](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/syscallhdr.sh)
- Purpose: Convert syscall table rows into C macros.
- Important symbols/config: filters by ABI regex, numeric sort, emits `#define TARGET_NR_${prefix}${name}` with optional `offset`.
- Dependencies: POSIX shell tools (`grep`, `sort`, `sed`, `tr`, `basename`).
- Integration role: Build-time bridge from `syscall.tbl` to consumable headers.
- Risks/study notes: Relies on whitespace-separated `read nr abi name entry`; unusual table formatting could break parsing.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_cpu.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_cpu.h)
- Purpose: OR1K linux-user CPU ABI helpers for clone/TLS/SP handling.
- Important symbols/config: child clone sets `r1` (stack) and `r11=0`; TLS in `r10`; SP getter reads `r1`; parent hook is empty.
- Dependencies: register accessor helpers and `CPUOpenRISCState`.
- Integration role: Used by generic linux-user process/thread setup paths.
- Risks/study notes: Empty `cpu_clone_regs_parent` implies no parent register fixups needed; verify against kernel ABI expectations.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_elf.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_elf.h)
- Purpose: OR1K ELF target constants and core-dump register set type.
- Important symbols/config: `ELF_MACHINE=EM_OPENRISC`, `ELF_CLASS=ELFCLASS32`, `HAVE_ELF_CORE_DUMP=1`, `target_elf_gregset_t`.
- Dependencies: `target_ptrace.h` for `target_user_regs_struct`.
- Integration role: Enables ELF loader/core dump code to treat OR1K correctly.
- Risks/study notes: gregset layout must stay in lockstep with kernel `ptrace` ABI.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_errno_defs.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_errno_defs.h)
- Purpose: errno mapping header for OR1K.
- Important symbols/config: delegates entirely to `../generic/target_errno_defs.h`.
- Dependencies: generic errno definitions.
- Integration role: Shares common Linux errno ABI.
- Risks/study notes: Any OR1K-specific errno differences are intentionally not modeled here.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_fcntl.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_fcntl.h)
- Purpose: OR1K `fcntl` constants mapping.
- Important symbols/config: includes `../generic/fcntl.h`.
- Dependencies: generic fcntl ABI header.
- Integration role: Reuses shared descriptor/flag constants.
- Risks/study notes: No local overrides; assumes generic values match OR1K Linux UAPI.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_mman.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_mman.h)
- Purpose: OR1K memory-layout constants plus generic mmap definitions.
- Important symbols/config: `TASK_UNMAPPED_BASE=0x30000000`, `ELF_ET_DYN_BASE=0x08000000`, then includes generic `target_mman.h`.
- Dependencies: generic mman definitions and target page setup.
- Integration role: Shapes guest VA placement decisions in linux-user mappings/loader.
- Risks/study notes: Wrong base addresses can cause loader/collision issues with guest expectations.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_prctl.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_prctl.h)
- Purpose: Declares no OR1K-specific `prctl` additions.
- Important symbols/config: comment-only file.
- Dependencies: falls back to generic behavior.
- Integration role: Explicitly documents absence of target overrides.
- Risks/study notes: If OR1K later gains special `prctl` handling, this is the insertion point.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_proc.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_proc.h)
- Purpose: Declares no OR1K-specific `/proc` emulation pieces.
- Important symbols/config: comment-only file.
- Dependencies: generic `/proc` support path.
- Integration role: Placeholder for target-specific procfs differences.
- Risks/study notes: Missing overrides could matter if OR1K proc ABI diverges.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_ptrace.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_ptrace.h)
- Purpose: OR1K user register struct definition for ptrace/core/signal contexts.
- Important symbols/config: `struct target_user_regs_struct { gpr[32], pc, sr }`.
- Dependencies: `abi_ulong` type from broader linux-user headers.
- Integration role: Shared ABI struct used by `signal.c` and `target_elf.h`.
- Risks/study notes: Field order/size must match kernel uapi exactly.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_resource.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_resource.h)
- Purpose: resource-limit constants/types for OR1K.
- Important symbols/config: includes `../generic/target_resource.h`.
- Dependencies: generic resource header.
- Integration role: Reuses shared `getrlimit`/resource ABI definitions.
- Risks/study notes: No OR1K-specific tuning here.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_signal.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_signal.h)
- Purpose: signal ABI header selection + OR1K capability flag.
- Important symbols/config: includes generic `signal.h`; defines `TARGET_ARCH_HAS_SIGTRAMP_PAGE 1`.
- Dependencies: generic target signal definitions.
- Integration role: Enables trampoline-page path used by `setup_sigtramp`.
- Risks/study notes: Trampoline flag must stay consistent with `signal.c` implementation.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_structs.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_structs.h)
- Purpose: target struct ABI mappings.
- Important symbols/config: includes `../generic/target_structs.h`.
- Dependencies: generic struct definitions.
- Integration role: Shared ABI struct baseline for syscalls/ioctls.
- Risks/study notes: Any OR1K-specific packing differences are not represented locally.

### [sources/virtualization-containers/qemu/linux-user/or1k/target_syscall.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/target_syscall.h)
- Purpose: OR1K syscall-facing constants and uname identity.
- Important symbols/config: `UNAME_MACHINE="openrisc"`, `UNAME_MINIMUM_RELEASE="2.6.32"`, `TARGET_MCL_*`, `MMAP_SHIFT TARGET_PAGE_BITS`.
- Dependencies: generic syscall handling expects these macros.
- Integration role: Influences guest-visible uname and mmap/mlock semantics.
- Risks/study notes: `UNAME_MINIMUM_RELEASE` can affect feature checks in guest software.

### [sources/virtualization-containers/qemu/linux-user/or1k/termbits.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-user/or1k/termbits.h)
- Purpose: terminal ioctl/termios bit definitions for OR1K.
- Important symbols/config: includes `../generic/termbits.h`.
- Dependencies: generic termbits mapping.
- Integration role: Ensures tty-related syscalls use shared Linux-user constants.
- Risks/study notes: No OR1K-specific termios deltas modeled here.

