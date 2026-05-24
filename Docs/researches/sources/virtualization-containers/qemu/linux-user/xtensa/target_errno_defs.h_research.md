# Research: sources/virtualization-containers/qemu/linux-user/xtensa/target_errno_defs.h

Source group: `group-036513-47cf8346b422`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-user/xtensa/cpu_loop.c`
- **Purpose:** Main linux-user execution loop for Xtensa; dispatches traps/exceptions, syscalls, window over/underflow handling, and signal delivery points.
- **Important symbols/config:** `cpu_loop`, `xtensa_overflow{4,8,12}`, `xtensa_underflow{4,8,12}`, `EXC_*`/`EXCP_*`, `PS_EXCM`, syscall return sentinels (`-QEMU_ERESTARTSYS`, `-QEMU_ESIGRETURN`, `-QEMU_ESETPC`), FDPIC init in `init_main_thread`.
- **Dependencies:** Core CPU execution (`cpu_exec*`, `qemu_process_cpu_events`), Xtensa helpers (`xtensa_rotate_window`, `xtensa_restore_owb`), user-memory access (`get_user_ual`/`put_user_ual`), signal/syscall helpers (`force_sig_fault`, `do_syscall`, `process_pending_signals`).
- **Integration role:** Bridges translated CPU traps to linux-user semantics (signals/syscalls), and ensures Xtensa register-window ABI behavior matches guest expectations.
- **Risks:** Register-window spill/fill code is fragile and pointer arithmetic heavy; malformed guest stack/state can cause bad user-memory accesses. `g_assert_not_reached()` paths turn unknown causes into hard aborts.
- **Study notes:** Track PS/OWB/WINDOW_BASE/WINDOW_START transitions through overflow/underflow and `ALLOCA_CAUSE`; validate syscall argument register mapping (`a2/a6/a3/a4/a5/a8/a9`).

## `sources/virtualization-containers/qemu/linux-user/xtensa/elfload.c`
- **Purpose:** Xtensa ELF/linux-user hooks for CPU model selection and core-dump register export.
- **Important symbols/config:** `get_elf_cpu_model`, `elf_core_copy_regs`, `XTENSA_DEFAULT_CPU_MODEL`, `HAVE_ELF_CORE_DUMP` path via target headers.
- **Dependencies:** `target_elf_gregset_t`, Xtensa state (`sregs`, `uregs`, `phys_regs`), endian conversion (`tswap32`), `xtensa_sync_phys_from_window`.
- **Integration role:** Ensures core dumps contain coherent Xtensa architectural register state, including windowed register materialization.
- **Risks:** Cast-away const in `xtensa_sync_phys_from_window((CPUXtensaState *)env)` is intentional but easy to misuse; wrong `nareg` assumptions would corrupt dump layout.
- **Study notes:** Correlate `target_user_pt_regs` layout with Linux `ptrace` ABI to confirm ordering/width.

## `sources/virtualization-containers/qemu/linux-user/xtensa/meson.build`
- **Purpose:** Registers Xtensa syscall-number header generator in Meson.
- **Important symbols/config:** `syscall_nr_generators += {'xtensa': generator(... 'syscallhdr.sh' ...)}`.
- **Dependencies:** Meson `sh` helper, `syscallhdr.sh`, `syscall.tbl` as input in broader build flow.
- **Integration role:** Produces `*_nr.h` used by linux-user syscall dispatch/constants.
- **Risks:** Build-time only; wrong generator args silently produce wrong syscall defines.
- **Study notes:** Confirm extra args order consumed by `syscallhdr.sh` (`abis`, `prefix`, optional `offset`).

## `sources/virtualization-containers/qemu/linux-user/xtensa/signal.c`
- **Purpose:** Xtensa linux-user signal frame setup/restore and `rt_sigreturn` implementation.
- **Important symbols/config:** `target_sigcontext`, `target_ucontext`, `target_rt_sigframe`, `setup_rt_frame`, `do_rt_sigreturn`, `flush_window_regs`, `TARGET_SA_RESTORER`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- **Dependencies:** User memory lock/copy helpers, altstack helpers, sigset translation, Xtensa window helpers, FDPIC descriptor loading, tracing hooks (`trace_user_*`).
- **Integration role:** Converts host-delivered signals into guest ABI-compatible stack frames and restores guest CPU state on return.
- **Risks:** High ABI fragility: exact frame layout, alignment, and register-window flushing must match kernel ABI; bad user pointers fall back to forced SIGSEGV. `xtregs` marked TODO means partial context handling.
- **Study notes:** Verify call0 vs windowed-call path (`PS_WOE`, `PS_CALLINC`) and RA encoding rules; audit `flush_window_regs` rotation logic for edge window patterns.

## `sources/virtualization-containers/qemu/linux-user/xtensa/sockbits.h`
- **Purpose:** Reuses generic socket constant definitions for Xtensa target.
- **Important symbols/config:** Single include of `../generic/sockbits.h`.
- **Dependencies:** Generic linux-user socket ABI layer.
- **Integration role:** Avoids Xtensa-specific duplication when generic values/layout are sufficient.
- **Risks:** If Xtensa diverges from generic socket ABI, this include would hide incompatibility.
- **Study notes:** Cross-check against Xtensa UAPI only if socket ioctl/flag bugs appear.

## `sources/virtualization-containers/qemu/linux-user/xtensa/syscall.tbl`
- **Purpose:** Canonical Xtensa syscall-number table for generated `TARGET_NR_*` constants and dispatch mapping.
- **Important symbols/config:** `<nr> common <name> <entry>` rows, many `sys_ni_syscall` placeholders, Xtensa-specific entries (`xtensa_fadvise64_64`, `xtensa_shmat`, `xtensa_rt_sigreturn`), mixed time32/time64 era.
- **Dependencies:** `syscallhdr.sh` parser/generator; linux-user syscall implementation symbols.
- **Integration role:** Defines guest-visible syscall ABI numbering and which internal handler each number routes to.
- **Risks:** Number drift vs kernel ABI is catastrophic; placeholder/reserved gaps must remain stable. Time32/time64 coexistence is easy to break.
- **Study notes:** Treat as ABI contract; compare with upstream kernel Xtensa syscall tables when updating.

## `sources/virtualization-containers/qemu/linux-user/xtensa/syscallhdr.sh`
- **Purpose:** Shell generator turning `syscall.tbl` into C header defines.
- **Important symbols/config:** ABI filter regex (`my_abis`), include guard synthesis, optional `offset`, emits `#define TARGET_NR_<prefix><name>`.
- **Dependencies:** POSIX shell tools (`grep`, `sort`, `basename`, `sed`), Meson generator invocation.
- **Integration role:** Build glue from table-format syscall spec to compile-time constants.
- **Risks:** Parsing is simple/positional; malformed table lines or unusual whitespace/comments can mis-generate output.
- **Study notes:** Output ordering relies on numeric `sort -n`; verify hex/decimal handling for any future table changes.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_cpu.h`
- **Purpose:** Xtensa-specific cpu state helpers for clone/TLS/stack access in linux-user.
- **Important symbols/config:** `cpu_clone_regs_child`, `cpu_set_tls`, `get_sp_from_cpustate`, reset of `WINDOW_BASE/START` on child stack override.
- **Dependencies:** `CPUXtensaState`, thread pointer register index `THREADPTR`.
- **Integration role:** Hooks used by generic linux-user clone/thread setup code.
- **Risks:** Incorrect window reset on clone would break child ABI immediately.
- **Study notes:** Parent hook is intentionally empty; confirm against generic expectations for return register setup.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_elf.h`
- **Purpose:** Xtensa ELF target identity and core-regset type binding.
- **Important symbols/config:** `ELF_CLASS ELFCLASS32`, `ELF_MACHINE EM_XTENSA`, `HAVE_ELF_CORE_DUMP`, `target_elf_gregset_t`.
- **Dependencies:** `target_ptrace.h` for `target_user_pt_regs`.
- **Integration role:** Drives ELF loader/core-dump code paths with Xtensa ABI types.
- **Risks:** Struct size/layout mismatch with kernel expectations breaks debugger/core tooling.
- **Study notes:** Keep synchronized with kernel `elf_gregset_t` mapping comments.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_errno_defs.h`
- **Purpose:** Declares Xtensa uses generic target errno mapping.
- **Important symbols/config:** Include `../generic/target_errno_defs.h`.
- **Dependencies:** Generic errno translation layer.
- **Integration role:** Avoids per-arch errno duplication.
- **Risks:** Any Xtensa-specific errno divergence would require override.
- **Study notes:** Low-maintenance unless kernel ABI evidence says otherwise.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_fcntl.h`
- **Purpose:** Xtensa fcntl/open flag ABI mapping via generic header reuse.
- **Important symbols/config:** Include `../generic/fcntl.h`.
- **Dependencies:** Generic linux-user fcntl definitions.
- **Integration role:** Supplies target constants/structs for fd-control syscalls.
- **Risks:** Hidden arch-specific differences would surface as syscall behavior bugs.
- **Study notes:** Validate only when encountering flag translation mismatches.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_flat.h`
- **Purpose:** Xtensa hooks/macros for FLAT binary loader support.
- **Important symbols/config:** relocation validity/address macros, `flat_put_addr_at_rp` using `put_user_ual`.
- **Dependencies:** Generic FLAT loader macro contract, user-memory helpers.
- **Integration role:** Provides architecture policy for relocation/address handling in FLAT executables.
- **Risks:** Macro-only interface can hide subtle relocation semantics mistakes.
- **Study notes:** Most macros are pass-through/simple; meaningful behavior is in caller logic.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_mman.h`
- **Purpose:** Xtensa-specific mmap/protection constants and address-space base policies.
- **Important symbols/config:** `TARGET_MAP_*` values, `TARGET_PROT_SEM`, `TASK_UNMAPPED_BASE`, `ELF_ET_DYN_BASE`.
- **Dependencies:** `TARGET_VIRT_ADDR_SPACE_BITS`, `TARGET_PAGE_ALIGN`, generic `target_mman.h`.
- **Integration role:** Controls guest virtual memory layout defaults and flag translation.
- **Risks:** Wrong constants affect loader placement/ASLR-like behavior and mmap compatibility.
- **Study notes:** Comments reference kernel headers; these values should track Xtensa UAPI/kernel conventions.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_prctl.h`
- **Purpose:** Declares no Xtensa-specific `prctl` additions needed.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Generic `prctl` handling elsewhere.
- **Integration role:** Explicitly documents default path.
- **Risks:** Missing future Xtensa-specific `prctl` support could go unnoticed.
- **Study notes:** Revisit if kernel adds arch-specific `prctl` options used by real workloads.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_proc.h`
- **Purpose:** Declares no Xtensa-specific `/proc` handling.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Generic procfs emulation paths.
- **Integration role:** Placeholder for arch overrides.
- **Risks:** Same as above: future divergence might require implementation.
- **Study notes:** Keep as sentinel that generic behavior is intentional.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_ptrace.h`
- **Purpose:** Defines Xtensa user register layout structure used by ptrace/core dump interfaces.
- **Important symbols/config:** `struct target_user_pt_regs` fields (`pc/ps/.../a[64]`, `reserved[6+48]`, `syscall`).
- **Dependencies:** Linux Xtensa UAPI register layout.
- **Integration role:** Shared ABI contract for `elf_core_copy_regs` and ptrace-adjacent code.
- **Risks:** Field order/size errors break debugging, crash dump consumers, and toolchain expectations.
- **Study notes:** `a[64]` indicates full physical register file export, not just visible window.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_resource.h`
- **Purpose:** Reuses generic resource-limit/usage target definitions.
- **Important symbols/config:** Include `../generic/target_resource.h`.
- **Dependencies:** Generic rlimit/resource ABI mappings.
- **Integration role:** Supplies constants/structs for resource-related syscalls.
- **Risks:** Potential arch divergence masked by generic include.
- **Study notes:** Usually stable; audit only when rlimit syscall mismatches are observed.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_signal.h`
- **Purpose:** Xtensa signal ABI flags and sigtramp capability markers.
- **Important symbols/config:** `TARGET_SA_RESTORER`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- **Dependencies:** Generic signal header for baseline types/flags.
- **Integration role:** Enables Xtensa-specific restorer semantics used in `signal.c`.
- **Risks:** Wrong flag value breaks user handler/restorer flows.
- **Study notes:** Coupled tightly with `setup_rt_frame` and `setup_sigtramp`.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_structs.h`
- **Purpose:** Xtensa ABI struct layouts for SysV IPC (`ipc_perm`, sem/shm descriptors).
- **Important symbols/config:** `target_ipc_perm`, `target_semid64_ds` (endianness-conditional time fields), `target_shmid_ds`, `TARGET_SEMID64_DS`.
- **Dependencies:** ABI scalar typedefs (`abi_*`), endian config macros.
- **Integration role:** Used by syscall marshalling for IPC commands.
- **Risks:** Layout/padding mistakes cause silent data corruption across guest-host boundary.
- **Study notes:** Endian branches are key; verify against Xtensa UAPI headers during updates.

## `sources/virtualization-containers/qemu/linux-user/xtensa/target_syscall.h`
- **Purpose:** Xtensa syscall ABI policy constants.
- **Important symbols/config:** `UNAME_MACHINE "xtensa"`, minimum reported release `3.19`, `TARGET_CLONE_BACKWARDS`, `MMAP_SHIFT`, `TARGET_MCL_*`.
- **Dependencies:** Generic linux-user syscall core interpreting these macros.
- **Integration role:** Shapes syscall argument conventions and uname/mmap behavior exposed to guest.
- **Risks:** Wrong clone direction or mmap shift yields pervasive ABI breakage.
- **Study notes:** `TARGET_CLONE_BACKWARDS` is particularly architecture-sensitive for argument unpacking.

## `sources/virtualization-containers/qemu/linux-user/xtensa/termbits.h`
- **Purpose:** Xtensa termios/ioctl constant and struct definitions for tty-related syscall/ioctl translation.
- **Important symbols/config:** `target_termios{,2}`, `target_ktermios`, `TARGET_*` flags (`c_iflag/c_oflag/c_cflag/c_lflag`), baud constants, large set of `TIOC*`/`TC*` ioctl numbers.
- **Dependencies:** Linux ioctl encoding macros/types (`_IO*`, `pid_t`, `loff_t`, etc.), xtensa UAPI compatibility.
- **Integration role:** Provides target-side ABI constants so generic ioctl translation can map data correctly.
- **Risks:** Dense constant surface; a single wrong value can break terminal behavior subtly. Some macros reference non-`TARGET_` names (`B19200`, `FIONREAD`, `TIOCM_*`) and depend on surrounding macro environment.
- **Study notes:** High-value regression area for interactive apps/pty behavior; prioritize automated ioctl/termios compatibility checks.

