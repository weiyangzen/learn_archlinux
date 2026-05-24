# Research: sources/virtualization-containers/qemu/linux-user/sparc/target_errno_defs.h

Source group: `group-036511-551ae21fd50b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-user/sparc/cpu_loop.c`
- **Purpose:** Main SPARC linux-user execution loop for QEMU; dispatches traps/syscalls, manages register-window spill/fill/flush, advances PC/NPC, and maps guest faults to host signals.
- **Important symbols/config:** `get_reg_index`, `save_window[_offset]`, `restore_window`, `flush_windows`, `do_getcc/do_setcc/do_getpsr`, `TARGET_TT_SYSCALL`, `TARGET_TT_SPILL/FILL`, `SPARC64_STACK_BIAS`, `cpu_loop`, `init_main_thread`.
- **Dependencies:** CPU state helpers (`cpu_exec*`, `cpu_cwp_inc/dec`, `cpu_get_*`/`cpu_put_*`), syscall layer (`do_syscall`), signal delivery (`force_sig_fault`, `process_pending_signals`), user memory access (`get_user_ual`/`put_user_ual`), SPARC trap constants.
- **Integration role:** Central bridge between translated guest execution and linux-user ABI behavior (syscall returns, trap semantics, signal translation).
- **Risks:** Register-window logic is architecture-sensitive and easy to break; `get_user/put_user` failures are explicitly marked FIXME; wrong PC/NPC or carry-flag handling can silently corrupt control flow/syscall behavior.
- **Study notes:** Compare 32-bit `wim` path vs 64-bit `cansave/canrestore/cleanwin`; verify trap-number mapping against kernel ABI; inspect restart/`-QEMU_E*` syscall paths for correctness.

### `sources/virtualization-containers/qemu/linux-user/sparc/elfload.c`
- **Purpose:** Supplies SPARC ELF personality details for linux-user startup/auxv.
- **Important symbols/config:** `get_elf_cpu_model`, `get_elf_hwcap`; hardcoded model strings and HWCAP bit composition.
- **Dependencies:** CPU feature bits from `CPUSPARCState->def.features`; ELF/HWCAP constants.
- **Integration role:** Feeds guest-visible hardware capability reporting (affects glibc/libc feature dispatch).
- **Risks:** Incorrect HWCAP advertisement can cause guest binaries to execute unsupported instructions or miss optimized code paths.
- **Study notes:** Validate feature-bit to HWCAP mapping (`VIS*`, `FSMULD`, `FMAF`, `IMA`) against target CPU definitions.

### `sources/virtualization-containers/qemu/linux-user/sparc/meson.build`
- **Purpose:** Registers syscall-number header generation for SPARC during build.
- **Important symbols/config:** `syscall_nr_generators['sparc']` uses `syscallhdr.sh`; output pattern `@BASENAME@_nr.h`.
- **Dependencies:** Meson `generator()`, shell script, syscall table input(s).
- **Integration role:** Build-time ABI glue turning `syscall.tbl` into C macros used by linux-user syscall dispatch.
- **Risks:** Generator argument mismatch or table format drift breaks syscall macro generation.
- **Study notes:** Track where generated headers are consumed in SPARC syscall codepaths.

### `sources/virtualization-containers/qemu/linux-user/sparc/signal.c`
- **Purpose:** Implements SPARC linux-user signal frame setup/teardown, FPU/context save-restore, and sparc64 `getcontext/setcontext` trap behavior.
- **Important symbols/config:** Frame structs (`target_signal_frame`, `target_rt_signal_frame`), `get_sigframe`, `save/restore_pt_regs`, `save/restore_fpu`, `setup_[rt_]frame`, `do_[rt_]sigreturn`, `setup_sigtramp` (ABI32), `sparc64_{set,get}_context`.
- **Dependencies:** Target signal ABI definitions, ptrace reg layout, user memory locking helpers (`lock_user*`, `__get_user/__put_user`), altstack helpers, sigset conversion helpers, trap/syscall numbers for sigreturn trampolines.
- **Integration role:** Core correctness boundary for asynchronous control transfer between emulated guest state and host signal delivery.
- **Risks:** Many alignment/validation constraints (SP/PC/NPC); incomplete register-window save/restore (`rwin_save` TODO paths); incorrect FPU/FPRS handling can produce rare state corruption.
- **Study notes:** Follow ABI32 vs sparc64 divergences carefully (`TARGET_STACK_BIAS`, restorer requirements, frame layout differences); audit all `goto segv_and_exit` paths for safe unlock/cleanup.

### `sources/virtualization-containers/qemu/linux-user/sparc/sockbits.h`
- **Purpose:** SPARC target socket option/level numeric constants for syscall translation.
- **Important symbols/config:** `TARGET_SOL_SOCKET`, `TARGET_SO_*`, `TARGET_SCM_*` aliases.
- **Dependencies:** Used by generic/linux-user socket option translation layers.
- **Integration role:** Ensures guest socket ABI numbers map correctly to host-side handling.
- **Risks:** Constant mismatches break `setsockopt/getsockopt` semantics in subtle ways.
- **Study notes:** Cross-check with SPARC UAPI headers when updating for newer kernel options.

### `sources/virtualization-containers/qemu/linux-user/sparc/syscall.tbl`
- **Purpose:** Canonical SPARC syscall number table (common/32/64 ABI variants plus compat entries).
- **Important symbols/config:** Columns `<nr> <abi> <name> <entry> <compat>`; includes modern syscalls and time64 split entries.
- **Dependencies:** Consumed by `syscallhdr.sh` generator; aligned with kernel syscall namespace.
- **Integration role:** Source-of-truth for generated `TARGET_NR_*` macros and dispatch numbering.
- **Risks:** Any numbering drift causes wrong syscall invocation; mixed ABI entries require careful filtering.
- **Study notes:** Pay attention to SPARC-specific entries (`sparc_exit`, `sys_sparc_*`) and NI/syscall placeholders.

### `sources/virtualization-containers/qemu/linux-user/sparc/syscallhdr.sh`
- **Purpose:** Generates SPARC syscall macro headers from `syscall.tbl`.
- **Important symbols/config:** ABI regex filter (`my_abis`), optional prefix/offset support, include-guard synthesis, sorted numeric output.
- **Dependencies:** POSIX shell tools (`grep`, `sort`, `sed`, `basename`).
- **Integration role:** Build pipeline transformer from table format to C preprocessor defines.
- **Risks:** Assumes stable table formatting and sortable numeric first column; malformed inputs silently create bad headers.
- **Study notes:** Verify generator invocation arguments from Meson when debugging missing syscall macros.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_cpu.h`
- **Purpose:** SPARC linux-user CPU ABI helpers: stack bias, clone register setup, TLS register, syscall carry-bit setter.
- **Important symbols/config:** `TARGET_STACK_BIAS`, `set_syscall_C`, `cpu_clone_regs_child/parent`, `cpu_set_tls`, `get_sp_from_cpustate`.
- **Dependencies:** `CPUSPARCState` window layout and clone semantics (`CLONE_VM`).
- **Integration role:** Used by fork/clone/syscall plumbing to present kernel-compatible register outcomes.
- **Risks:** Mis-handled clone child PC advance or carry flag leads to incorrect userspace-visible return semantics.
- **Study notes:** Understand distinction between `fork` and `clone(CLONE_VM)` handling described in comments.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_elf.h`
- **Purpose:** SPARC target ELF class/machine selection and HWCAP availability flags.
- **Important symbols/config:** `ELF_CLASS`, `ELF_MACHINE`, `elf_check_machine` (sparc32plus compatibility), `HAVE_ELF_HWCAP`.
- **Dependencies:** Build-time target defines (`TARGET_SPARC64`, `TARGET_ABI32`), ELF constants.
- **Integration role:** Governs ELF loader acceptance and auxv expectations.
- **Risks:** Wrong machine/class checks can reject valid binaries or accept incompatible ones.
- **Study notes:** ABI32-on-sparc64 compatibility path is a key special case.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_errno_defs.h`
- **Purpose:** Overrides generic target errno numbering with SPARC-specific values.
- **Important symbols/config:** Large set of `#undef/#define TARGET_E*` mappings.
- **Dependencies:** Includes generic errno definitions first.
- **Integration role:** Maintains guest-visible errno ABI correctness for translated syscalls.
- **Risks:** Single wrong value can break app error handling logic in non-obvious ways.
- **Study notes:** Treat as ABI contract file; update only with authoritative UAPI references.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_fcntl.h`
- **Purpose:** SPARC open/fcntl flag and lock command definitions plus arch flock padding.
- **Important symbols/config:** `TARGET_O_*`, `TARGET_F_*`, `TARGET_ARCH_FLOCK*_PAD`; `TARGET_O_NDELAY` differs for sparc64 vs others.
- **Dependencies:** Included by generic `fcntl` translation layer.
- **Integration role:** Correct translation of file open/control flags between guest and host.
- **Risks:** Bit mismatches can alter file mode behavior (`NONBLOCK`, `SYNC`, `CLOEXEC`) or struct layout compatibility.
- **Study notes:** Keep ABI32/64 difference in `O_NDELAY` in mind when debugging tty/socket nonblocking behavior.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_mman.h`
- **Purpose:** SPARC mmap layout constants and dynamic loader base defaults.
- **Important symbols/config:** `TARGET_MAP_*`, `TASK_UNMAPPED_BASE`, `ELF_ET_DYN_BASE`, ABI32 vs 64 split.
- **Dependencies:** Target virtual address-space bits and generic mmap definitions.
- **Integration role:** Influences guest virtual memory placement and PIE/ET_DYN load behavior.
- **Risks:** Bad base values can increase mmap collisions or break address-space assumptions.
- **Study notes:** Comments explain deliberate divergence from kernel `VA_EXCLUDE_END` for user-mode emulation constraints.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_prctl.h`
- **Purpose:** Declares no SPARC-specific `prctl` extensions needed in this layer.
- **Important symbols/config:** Comment-only placeholder.
- **Dependencies:** None direct.
- **Integration role:** Explicitly documents absence of arch override.
- **Risks:** Future SPARC-specific `prctl` ABI additions could be missed if this remains empty.
- **Study notes:** Check generic path for current behavior coverage.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_proc.h`
- **Purpose:** Implements SPARC `/proc/cpuinfo` text emission for linux-user.
- **Important symbols/config:** `open_cpuinfo`, `HAVE_ARCH_PROC_CPUINFO`; selects `sun4v` vs `sun4u` from `CPU_FEATURE_HYPV`.
- **Dependencies:** Host `sysconf(_SC_NPROCESSORS_ONLN)`, CPU model/feature metadata, `dprintf`.
- **Integration role:** Guest-facing procfs compatibility shim.
- **Risks:** Reports host CPU count, which may not match emulated topology expectations.
- **Study notes:** Output formatting is part of guest ABI expectations for some tooling/scripts.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_ptrace.h`
- **Purpose:** Defines target `pt_regs` layout for SPARC ptrace/signal frame interoperability.
- **Important symbols/config:** `struct target_pt_regs` with ABI64-specific `tstate/magic` layout.
- **Dependencies:** Target word-size types and compile-time ABI guards.
- **Integration role:** Shared struct contract for signal save/restore and ptrace-like state exposure.
- **Risks:** Layout drift vs kernel UAPI causes register corruption across signal/ptrace paths.
- **Study notes:** Must stay synchronized with `signal.c` save/restore code assumptions.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_resource.h`
- **Purpose:** SPARC resource-limit ABI overrides.
- **Important symbols/config:** `TARGET_RLIM_INFINITY` override for 32-bit; `TARGET_RLIMIT_NOFILE`=`6`, `TARGET_RLIMIT_NPROC`=`7`.
- **Dependencies:** Generic target resource definitions.
- **Integration role:** Ensures `getrlimit/setrlimit` numbering/value compatibility.
- **Risks:** Wrong indices/limits can break process control and library probes.
- **Study notes:** Validate against SPARC UAPI when adding new `RLIMIT_*` constants.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_signal.h`
- **Purpose:** SPARC signal numbers, sigaction/sigaltstack flags, and arch-specific signal-frame capability switches.
- **Important symbols/config:** `TARGET_SIG*`, `TARGET_SA_*`, `target_stack_t`, `TARGET_ARCH_HAS_SETUP_FRAME` (ABI32), `TARGET_ARCH_HAS_SIGTRAMP_PAGE`, `TARGET_SS_AUTODISARM`.
- **Dependencies:** Used by generic and SPARC-specific signal handling code.
- **Integration role:** Defines guest-visible signal ABI contract and feature toggles consumed by `signal.c`.
- **Risks:** Misnumbered signals or wrong feature flags break handler setup/return paths.
- **Study notes:** Key distinction: sparc64 requires user restorer (`KA_RESTORER`) instead of trampoline page.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_structs.h`
- **Purpose:** SPARC-specific IPC/shared-memory structure layouts.
- **Important symbols/config:** `target_ipc_perm`, `target_shmid_ds`; includes ABI32 padding notes and simplified 64-bit time fields.
- **Dependencies:** Generic IPC syscall translation that marshals these structs.
- **Integration role:** Memory layout contract for SysV IPC syscalls.
- **Risks:** Padding/field-size mistakes cause userspace structure misinterpretation.
- **Study notes:** Comments indicate intentional simplification vs sparc32 hi/lo split; verify translation helpers account for this.

### `sources/virtualization-containers/qemu/linux-user/sparc/target_syscall.h`
- **Purpose:** SPARC syscall-layer ABI constants and helpers.
- **Important symbols/config:** `UNAME_MACHINE`, `UNAME_MINIMUM_RELEASE`, `TARGET_CLONE_BACKWARDS`, `TARGET_MCL_*`, `TARGET_FORCE_SHMLBA`, `target_shmlba()`.
- **Dependencies:** CPU state and page-size constants.
- **Integration role:** Guides generic syscall emulation behavior where SPARC has ABI quirks (clone arg order, SHMLBA runtime behavior).
- **Risks:** Incorrect `target_shmlba` or clone semantics can break SysV SHM attachment or thread creation.
- **Study notes:** Comments tie behavior to kernel/glibc implementation details; useful for debugging shm/clone regressions.

### `sources/virtualization-containers/qemu/linux-user/sparc/termbits.h`
- **Purpose:** SPARC termios/tty ABI definitions and ioctl numbers for linux-user translation.
- **Important symbols/config:** `target_termios*` structs, `TARGET_*` flag bitmasks, baud constants, and large ioctl macro set (`TARGET_TC*`, `TARGET_TIOC*`, `TARGET_FIO*`).
- **Dependencies:** Generic ioctl encoding macros/types (`TARGET_IO*`), external struct types (`winsize`, `serial_rs485`, `target_termio`).
- **Integration role:** Critical mapping layer for tty-related ioctl/syscall compatibility.
- **Risks:** Constant/layout mismatch causes terminal misbehavior, broken line discipline control, or ioctl decode failures.
- **Study notes:** Contains Linux + SunOS legacy surface; some unsupported SunOS ioctls intentionally commented out to avoid false capability claims.

