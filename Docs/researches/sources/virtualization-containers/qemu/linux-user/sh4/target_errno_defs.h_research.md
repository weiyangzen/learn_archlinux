# Research: sources/virtualization-containers/qemu/linux-user/sh4/target_errno_defs.h

Source group: `group-036510-261c3e255699`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-user/sh4/cpu_loop.c`
- **Purpose**: Main SH4 linux-user execution loop; runs translated guest code, handles traps/syscalls, and drives signal delivery.
- **Key symbols**: `cpu_loop`, `init_main_thread`; trap handling for `0x160` (syscall), `EXCP_INTERRUPT`, `EXCP_DEBUG`, `EXCP_ATOMIC`.
- **Dependencies**: QEMU CPU execution APIs (`cpu_exec_*`, `qemu_process_cpu_events`), linux-user syscall/signal helpers (`do_syscall`, `process_pending_signals`, `force_sig_fault`).
- **Integration role**: Central dispatch point between TCG execution and linux-user ABI behavior (syscall return conventions, PC adjustments, deferred signal handling).
- **Risks/edge cases**: Incorrect syscall-PC rewind (`-QEMU_ERESTARTSYS`), mishandled `-QEMU_ESETPC`/`-QEMU_ESIGRETURN`, or wrong `lock_addr` clearing semantics can break restartability/atomic emulation.
- **Study notes**: `arch_interrupt` controls post-trap `env->lock_addr=-1`; `EXCP_ATOMIC` explicitly bypasses that, preserving atomic sequence semantics.

## `sources/virtualization-containers/qemu/linux-user/sh4/elfload.c`
- **Purpose**: SH4 ELF linux-user hooks: CPU model selection, HWCAP reporting, core-dump register export.
- **Key symbols**: `get_elf_cpu_model` (returns `"sh7785"`), `get_elf_hwcap`, `elf_core_copy_regs`.
- **Dependencies**: `target_elf.h` (`target_elf_gregset_t`), CPU feature bits (`SH_FEATURE_SH4A`), endianness swap helper `tswapal`.
- **Integration role**: Feeds auxv/coredump metadata so guest userspace and tooling see SH-compatible capabilities/registers.
- **Risks**: HWCAP currently minimal (`FPU`, conditional `LLSC`); mismatch vs actual emulated CPU features can mislead guest feature detection.
- **Study notes**: Enum lists many SH feature flags, but only subset exposed; likely intentional compatibility conservatism.

## `sources/virtualization-containers/qemu/linux-user/sh4/meson.build`
- **Purpose**: Registers SH4 syscall-number header generation in build system.
- **Key symbols**: `syscall_nr_generators += { 'sh4': generator(...) }`.
- **Dependencies**: Meson `generator`, local `syscallhdr.sh`, input syscall table.
- **Integration role**: Produces generated `*_nr.h` headers used by linux-user syscall/trampoline code.
- **Risks**: Build-time script contract (`@INPUT@`, `@EXTRA_ARGS@`) must stay aligned with `syscallhdr.sh` argument parsing.

## `sources/virtualization-containers/qemu/linux-user/sh4/signal.c`
- **Purpose**: SH4 linux-user signal ABI emulation: frame setup, rt/non-rt sigreturn restore, signal trampoline construction.
- **Key symbols**: frame structs (`target_sigcontext`, `target_sigframe`, `target_rt_sigframe`), `setup_frame`, `setup_rt_frame`, `do_sigreturn`, `do_rt_sigreturn`, `setup_sigtramp`, `unwind_gusa`.
- **Dependencies**: linux-user signal/user-memory helpers (`lock_user_struct`, `__put_user`, `__get_user`, `set_sigmask`), trace hooks, architecture flags (`TB_FLAG_*`), generated syscall numbers (`TARGET_NR_sigreturn`, `TARGET_NR_rt_sigreturn`).
- **Integration role**: Bridges host-delivered signals into guest SH4 ABI state and back; critical for async correctness and unwinding/debug tools.
- **Risks**:  
  - Frame layout/offset mistakes break handlers or `sigreturn`.  
  - gUSA unwinding and delay-slot PC adjustment are architecture-sensitive.  
  - Trampoline instruction layout is tightly coupled to kernel/libunwind expectations.
- **Study notes**: Explicit 16-byte trampoline shape with `MOVW(7)`, `TRAP_NOARG`, five `NOP_OR`, syscall word; comments document compatibility rationale.

## `sources/virtualization-containers/qemu/linux-user/sh4/sockbits.h`
- **Purpose**: SH4 socket bit definitions reuse generic implementation.
- **Key symbols**: single include of `../generic/sockbits.h`.
- **Dependencies**: generic linux-user socket constants/mappings.
- **Integration role**: Declares no SH-specific socket ABI delta here.
- **Risks**: If SH kernel ABI diverges in socket flags, generic reuse could be wrong; file suggests currently aligned.

## `sources/virtualization-containers/qemu/linux-user/sh4/syscall.tbl`
- **Purpose**: Authoritative SH syscall-number map used for generated target NR constants.
- **Key symbols**: `<nr> common <name> <entry>` rows, including legacy + time32/time64 transitions.
- **Dependencies**: Consumed by generator script (`syscallhdr.sh`) and build wiring.
- **Integration role**: Defines syscall ABI surface for SH linux-user emulation and trampoline syscall IDs.
- **Risks**: Numbering drift against kernel UAPI causes wrong dispatch; mixed legacy/reserved slots require preserving exact indices.
- **Study notes**: Includes modern syscalls up to `462 (mseal)` and explicit reserved gaps (e.g., clone3 slot).

## `sources/virtualization-containers/qemu/linux-user/sh4/syscallhdr.sh`
- **Purpose**: Generates C macros (`TARGET_NR_*`) from `syscall.tbl`.
- **Key symbols**: ABI filter regex, include guard generation, optional `prefix` and `offset`.
- **Dependencies**: POSIX shell tools (`grep`, `sort`, `basename`, `sed`), Meson generator arguments.
- **Integration role**: Build-time bridge from textual syscall table to compile-time constants.
- **Risks**: Parsing assumes fixed column layout; malformed rows/whitespace anomalies could silently skew output.
- **Study notes**: `nxt` is computed but unused in output; script emphasizes deterministic sorted numeric output.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_cpu.h`
- **Purpose**: SH4 linux-user CPU ABI helpers for clone/TLS/SP access.
- **Key symbols**: `cpu_clone_regs_child`, `cpu_clone_regs_parent`, `cpu_set_tls`, `get_sp_from_cpustate`.
- **Dependencies**: `CPUSH4State` register layout (`gregs`, `gbr`).
- **Integration role**: Used by generic linux-user process/thread setup paths for arch-specific register semantics.
- **Risks**: TLS binding to `gbr` and child return register (`r0=0`) must match kernel ABI exactly.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_elf.h`
- **Purpose**: SH ELF ABI constants/types for linux-user loader and core dump.
- **Key symbols**: `ELF_CLASS ELFCLASS32`, `ELF_MACHINE EM_SH`, `HAVE_ELF_HWCAP`, `HAVE_ELF_CORE_DUMP`, `target_elf_gregset_t`.
- **Dependencies**: `target_ptrace.h` for `struct target_pt_regs`.
- **Integration role**: Shared contract for ELF loading and register-note emission.
- **Risks**: Type/size mismatch against kernel expectations would corrupt core notes.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_errno_defs.h`
- **Purpose**: errno mapping for SH target.
- **Key symbols**: includes generic target errno definitions.
- **Dependencies**: `../generic/target_errno_defs.h`.
- **Integration role**: Indicates no SH-specific errno remapping needed here.
- **Risks**: Hidden ABI differences would require local overrides; none present.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_fcntl.h`
- **Purpose**: fcntl/open flag definitions for SH target.
- **Key symbols**: includes `../generic/fcntl.h`.
- **Dependencies**: generic fcntl ABI mapping.
- **Integration role**: Reuses shared linux-user flag translation.
- **Risks**: Any SH-specific fcntl constant mismatch would need override but is not represented.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_flat.h`
- **Purpose**: FLAT binary format support shim.
- **Key symbols**: includes `../generic/target_flat.h`.
- **Dependencies**: generic flat-loader definitions.
- **Integration role**: Declares no SH-specific specialization in this layer.
- **Risks**: Minimal; behavior inherited entirely from generic logic.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_mman.h`
- **Purpose**: SH-specific memory mapping base constants plus generic mmap ABI.
- **Key symbols**: `TASK_UNMAPPED_BASE`, `ELF_ET_DYN_BASE`, include `../generic/target_mman.h`.
- **Dependencies**: `TARGET_VIRT_ADDR_SPACE_BITS`, `TARGET_PAGE_ALIGN`.
- **Integration role**: Influences guest VA layout for mmap/PIE load placement.
- **Risks**: Bad base choices can increase address collisions or alter ASLR/layout expectations.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_prctl.h`
- **Purpose**: prctl definitions for SH target via generic unaligned-control header.
- **Key symbols**: include `../generic/target_prctl_unalign.h`.
- **Dependencies**: generic prctl mapping layer.
- **Integration role**: Exposes arch behavior around unaligned access controls.
- **Risks**: If SH prctl options differ, generic reuse could be incomplete.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_proc.h`
- **Purpose**: Documents lack of SH-specific `/proc` emulation hooks.
- **Key symbols**: comment only.
- **Dependencies**: falls back to generic proc handling.
- **Integration role**: Marker file for architecture completeness.
- **Risks**: Missing SH-specific proc quirks may surface in niche tooling.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_ptrace.h`
- **Purpose**: SH ptrace register structure definition used across ptrace/core ELF paths.
- **Key symbols**: `struct target_pt_regs` (`regs[16]`, `pc/pr/sr/gbr/mach/macl/tra`).
- **Dependencies**: `abi_ulong`, `abi_long` typedefs from common target headers.
- **Integration role**: Canonical guest register layout for debugger-visible state.
- **Risks**: Field order/size must mirror kernel UAPI; drift breaks ptrace/core consumers.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_resource.h`
- **Purpose**: resource limit/prio structures/constants mapping.
- **Key symbols**: includes `../generic/target_resource.h`.
- **Dependencies**: generic linux-user resource ABI.
- **Integration role**: no SH-specific overrides here.
- **Risks**: Low unless SH resource constants diverge.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_signal.h`
- **Purpose**: SH signal ABI feature flags and constants.
- **Key symbols**: `TARGET_SA_RESTORER`, `TARGET_ARCH_HAS_SETUP_FRAME`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- **Dependencies**: generic `../generic/signal.h`.
- **Integration role**: Enables arch-specific code paths in `signal.c` (custom frame setup + dedicated sigtramp page).
- **Risks**: Incorrect flaging would route to wrong generic/arch behavior.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_structs.h`
- **Purpose**: target struct mappings reuse generic layer.
- **Key symbols**: include `../generic/target_structs.h`.
- **Dependencies**: generic ABI structure definitions.
- **Integration role**: no SH-local structure overrides here.
- **Risks**: Same pattern: generic reliance assumes ABI compatibility.

## `sources/virtualization-containers/qemu/linux-user/sh4/target_syscall.h`
- **Purpose**: SH syscall-level identity/constants and SHMLBA behavior.
- **Key symbols**: `UNAME_MACHINE "sh4"`, `UNAME_MINIMUM_RELEASE "2.6.32"`, `TARGET_MCL_*`, `TARGET_FORCE_SHMLBA`, `target_shmlba()` returns `0x4000`.
- **Dependencies**: linux-user syscall framework expects these target hooks/macros.
- **Integration role**: Shapes uname emulation and shared-memory alignment semantics.
- **Risks**: Wrong SHMLBA or uname baseline can break app compatibility checks.

## `sources/virtualization-containers/qemu/linux-user/sh4/termbits.h`
- **Purpose**: SH termios/tty ioctl constants and struct layouts for ioctl translation.
- **Key symbols**: `target_termios{,2}`, `target_ktermios`, many `TARGET_*` flag/baud/ioctl macros.
- **Dependencies**: ioctl encoding macros (`TARGET_IO*`) and external types (`loff_t`, `pid_t`, etc.) from broader linux-user headers.
- **Integration role**: Critical ABI contract for terminal ioctls between guest SH userspace and host.
- **Risks**:  
  - Large constant surface is error-prone; duplicates are present (`TIOCSWINSZ`, `TIOCGWINSZ`, etc. redefined).  
  - Some macros appear suspicious (`TARGET_EXTA B19200`/`TARGET_EXTB B38400` lacking `TARGET_` prefix; `TARGET_TARGET_TCSAFLUSH` typo-like name).  
  - Comment line break in `TIOCSERGSTRUCT` section suggests formatting debt.
- **Study notes**: This file deserves targeted validation against current `asm-sh/termbits.h`; potential latent compatibility bugs are concentrated here.

