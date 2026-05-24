# Research: sources/virtualization-containers/qemu/linux-user/m68k/target_errno_defs.h

Source group: `group-036502-651817846bd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/cpu_loop.c`
- Purpose: Main linux-user execution loop for M68K target; runs translated CPU, handles traps/exceptions, and drives signal/syscall behavior.
- Important symbols/configuration: `cpu_loop`, `init_main_thread`; exception dispatch on `EXCP_*`; syscall trap path is `EXCP_TRAP0` with syscall nr in `d0` and args in `d1..d5,a0`.
- Dependencies: `cpu_exec*`, `qemu_process_cpu_events`, `do_syscall`, `force_sig_fault`, `process_pending_signals`, target errno control codes (`-QEMU_ERESTARTSYS`, etc.).
- Integration role: Bridge between translated guest execution and Linux-user emulation semantics (signals, syscall restart, sigreturn/setpc conventions).
- Risks: Any unmapped exception hits `abort()`; correctness depends on exact trap-to-signal mapping and PC rewind (`env->pc -= 2`) for restartable syscalls.
- Study notes: Verify M68K trap instruction size assumptions and syscall register ABI against kernel/uapi docs.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/elfload.c`
- Purpose: M68K ELF personality hooks for linux-user loader and core dump register export.
- Important symbols/configuration: `get_elf_cpu_model(eflags)` selects `"m68040"` vs `"any"` (Coldfire path); `elf_core_copy_regs` serializes CPU regs into `target_elf_gregset_t`.
- Dependencies: `target_elf.h` struct layout, `tswapal` endian/word conversion, `CPUM68KState`.
- Integration role: Ensures loaded CPU model defaults align with ELF flags and core dumps expose expected register block.
- Risks: `orig_d0` marked `FIXME`; `format/vector` (`fmtvec`) not filled, so core dump fidelity is incomplete for some debugging tools.
- Study notes: Compare with Linux `user_regs_struct`/gdb expectations for full m68k core compatibility.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/meson.build`
- Purpose: Registers M68K syscall-number header generator in build system.
- Important symbols/configuration: Adds `syscall_nr_generators['m68k']` using `generator(sh, ...)`; output pattern `@BASENAME@_nr.h`.
- Dependencies: Meson, shell interpreter `sh`, local script `syscallhdr.sh`, input syscall table(s).
- Integration role: Automates generated `TARGET_NR_*` headers used by linux-user syscall handling.
- Risks: Generation correctness depends on script parsing/sorting behavior and passed extra args.
- Study notes: Trace where generated header is consumed to confirm ABI filters/prefix/offset options.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/signal.c`
- Purpose: Implements M68K Linux signal delivery/return, including legacy and realtime frames, ucontext/mcontext, and signal trampoline setup.
- Important symbols/configuration: Frame structs (`target_sigframe`, `target_rt_sigframe`, `target_ucontext`), `TARGET_MCONTEXT_VERSION=2`, `setup_frame`, `setup_rt_frame`, `do_sigreturn`, `do_rt_sigreturn`, `setup_sigtramp`.
- Dependencies: User-memory helpers (`lock_user_struct`, `__put_user`, `__get_user`), altstack helpers, sigset conversion, M68K CCR/FPU helpers, trace hooks.
- Integration role: Core ABI boundary for guest signal semantics; saves/restores GPR/FPU/PC/CCR and installs restorer trampolines invoked via `trap #0`.
- Risks: Error paths are delicate; `setup_rt_frame` unconditionally calls `unlock_user_struct` in `give_sigsegv` path, including lock-failure branch (worth auditing). FPU format packing is architecture-specific and easy to regress.
- Study notes: Validate stack layout/alignment and trampoline opcodes against Linux M68K kernel signal ABI docs.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/sockbits.h`
- Purpose: M68K socket bit definitions indirection.
- Important symbols/configuration: Single include of `../generic/sockbits.h`.
- Dependencies: Generic linux-user socket flag definitions.
- Integration role: Declares no M68K override; uses shared socket constants.
- Risks: If M68K-specific socket flag differences emerge, this passthrough may hide ABI mismatch.
- Study notes: Cross-check against arch/m68k uapi socket constants if debugging socket-flag issues.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/syscall.tbl`
- Purpose: Canonical M68K syscall-number table (number, ABI, name, kernel entry symbol).
- Important symbols/configuration: Mostly `common` ABI rows; includes legacy/sys32/time32 and modern time64 syscalls; reserved holes and arch-specific ranges are explicit.
- Dependencies: Consumed by header-generation tooling (`syscallhdr.sh` via Meson generator).
- Integration role: Source of truth for generated `TARGET_NR_*` macros and syscall dispatch numbering.
- Risks: Table drift vs upstream kernel leads to wrong numbering; mixed time32/time64 entries are easy to mishandle.
- Study notes: Pay attention to compatibility syscalls (`old*`, `*_time32`, `*_time64`) when auditing behavior.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/syscallhdr.sh`
- Purpose: Generates C header of syscall number macros from `syscall.tbl`.
- Important symbols/configuration: Inputs `(in,out,abis,prefix,offset)`; filters lines by ABI regex; emits include guard and `#define TARGET_NR_<prefix><name>`.
- Dependencies: POSIX shell tools (`grep`, `sort`, `sed`, `tr`, `basename`).
- Integration role: Build-time conversion from declarative syscall table to compiler-consumable constants.
- Risks: Regex/filter assumptions and whitespace parsing can mis-handle malformed table rows; script computes `nxt` but doesn’t use it (minor maintenance smell).
- Study notes: Confirm ABI filter arg passed from Meson matches expected value (`common`) for M68K.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_cpu.h`
- Purpose: M68K target-specific CPU ABI helpers for clone/TLS/SP access in linux-user.
- Important symbols/configuration: `cpu_clone_regs_child` sets child `SP` (`a7`) and return `d0=0`; parent hook is no-op; `cpu_set_tls` stores TLS in `TaskState.tp_value`; `get_sp_from_cpustate`.
- Dependencies: `CPUM68KState`, `CPUState`, `TaskState`, `env_cpu`, `get_task_state`.
- Integration role: Implements architecture glue for process/thread creation semantics and thread-pointer state.
- Risks: Parent clone hook intentionally empty; any future arch requirement here could be missed.
- Study notes: Verify `tp_value` usage downstream in thread-pointer reads for M68K user emulation.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_elf.h`
- Purpose: Defines M68K ELF target constants and core-register-set layout for linux-user.
- Important symbols/configuration: `ELF_CLASS=ELFCLASS32`, `ELF_MACHINE=EM_68K`, `HAVE_ELF_CORE_DUMP`; `target_elf_gregset_t` field order/layout.
- Dependencies: ELF loader/core dump framework; consumed by `elf_core_copy_regs`.
- Integration role: ABI contract between QEMU core-dump writer and toolchain/debuggers expecting m68k register image.
- Risks: Comments note kernel struct size/type quirks (short vs ulong); wrong packing/order breaks debugger interpretation.
- Study notes: Reconcile `sr/fmtvec` handling with kernel `asm/elf.h` and validate on real core consumers.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_errno_defs.h`
- Purpose: Errno mapping header for M68K target.
- Important symbols/configuration: Uses generic errno definitions only.
- Dependencies: `../generic/target_errno_defs.h`.
- Integration role: Declares no arch-specific errno remapping.
- Risks: Minimal; any m68k-specific errno divergence would require override here.
- Study notes: Usually stable; low-priority audit target.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_fcntl.h`
- Purpose: M68K-specific open/fcntl flag constants before including generic definitions.
- Important symbols/configuration: Defines `TARGET_O_DIRECTORY`, `TARGET_O_NOFOLLOW`, `TARGET_O_DIRECT`, `TARGET_O_LARGEFILE`.
- Dependencies: `../generic/fcntl.h`.
- Integration role: Ensures guest flag numeric values match M68K ABI while reusing generic remainder.
- Risks: Flag-value mismatch causes subtle file-open behavior bugs.
- Study notes: Compare constants against Linux M68K UAPI when debugging open/fcntl incompatibilities.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_flat.h`
- Purpose: Flat-binary target definitions passthrough.
- Important symbols/configuration: Includes generic `target_flat.h` only.
- Dependencies: Generic flat loader support.
- Integration role: No M68K override currently.
- Risks: None immediate; relies on generic behavior being suitable.
- Study notes: Relevant only if debugging flat-format binaries.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_mman.h`
- Purpose: M68K memory-layout tunables for linux-user.
- Important symbols/configuration: `TASK_UNMAPPED_BASE=0xC0000000`, `ELF_ET_DYN_BASE=0xD0000000`, then generic mman include.
- Dependencies: Generic target mman handling.
- Integration role: Influences mmap base and PIE load base, affecting address-space layout compatibility.
- Risks: Bad base values can cause mapping collisions or ASLR/layout deviations from guest expectations.
- Study notes: Validate with real M68K binaries using PIE/shared libs and large mmap workloads.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_prctl.h`
- Purpose: Placeholder declaring no M68K-specific `prctl` additions.
- Important symbols/configuration: Comment-only file.
- Dependencies: Generic prctl handling elsewhere.
- Integration role: Explicitly signals default behavior.
- Risks: Future arch-specific prctl features could be overlooked.
- Study notes: Keep in sync with upstream arch feature growth.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_proc.h`
- Purpose: M68K `/proc` hardware-report hook.
- Important symbols/configuration: `open_hardware` writes `Model:\t\tqemu-m68k`; `HAVE_ARCH_PROC_HARDWARE` enables hook.
- Dependencies: `dprintf`, proc-emulation framework.
- Integration role: Provides architecture-specific `/proc` hardware text in linux-user mode.
- Risks: Cosmetic/compatibility risk if userland tools parse exact model strings.
- Study notes: Confirm output format matches expectations of proc-parsing utilities.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_resource.h`
- Purpose: Resource-limit/usage definitions passthrough.
- Important symbols/configuration: Includes generic `target_resource.h`.
- Dependencies: Generic target resource constants.
- Integration role: No M68K-specific override.
- Risks: Low unless kernel ABI diverges.
- Study notes: Mostly stable boilerplate.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_signal.h`
- Purpose: Declares M68K signal-ABI capabilities for linux-user core signal layer.
- Important symbols/configuration: `TARGET_ARCH_HAS_SA_RESTORER`, `TARGET_ARCH_HAS_SETUP_FRAME`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- Dependencies: Generic signal definitions (`../generic/signal.h`) plus arch signal.c implementations.
- Integration role: Feature flags that select arch-specific frame/trampoline paths.
- Risks: Mis-set flags can route runtime into missing/incorrect signal paths.
- Study notes: Keep synchronized with actual functions in `signal.c`.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_structs.h`
- Purpose: Struct ABI passthrough for linux-user target types.
- Important symbols/configuration: Includes generic `target_structs.h`.
- Dependencies: Generic target struct definitions.
- Integration role: Indicates generic structs are sufficient for M68K here.
- Risks: Hidden ABI drift if M68K-specific struct packing differs for some syscalls.
- Study notes: Revisit when syscall struct-translation bugs appear.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/target_syscall.h`
- Purpose: M68K syscall-layer target constants and feature toggles.
- Important symbols/configuration: `UNAME_MACHINE="m68k"`, `UNAME_MINIMUM_RELEASE="2.6.32"`, `TARGET_MCL_*`, `TARGET_WANT_OLD_SYS_SELECT`.
- Dependencies: Consumed by generic syscall emulation paths and uname handling.
- Integration role: Shapes reported uname identity and enables old `select` ABI behavior.
- Risks: Wrong uname/min-release can alter guest feature probing; old-select toggle affects compatibility edge cases.
- Study notes: Audit alongside syscall table/versioned syscalls to ensure coherent guest ABI story.

### FILE: `sources/virtualization-containers/qemu/linux-user/m68k/termbits.h`
- Purpose: Terminal ioctl/termios bits passthrough.
- Important symbols/configuration: Includes generic `termbits.h`.
- Dependencies: Generic termios constant mappings.
- Integration role: No M68K-specific terminal bit overrides.
- Risks: If M68K termios constants differ, tty ioctl behavior can break subtly.
- Study notes: Check only when tty/serial ioctl mismatches are observed.

