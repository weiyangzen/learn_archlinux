# Research: sources/virtualization-containers/qemu/linux-user/alpha/target_errno_defs.h

Source group: `group-036486-fc4702361330`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/cpu_loop.c`
- **Purpose:** Main Alpha linux-user execution loop: runs translated guest code, handles traps/exceptions, dispatches syscalls, and injects guest-visible signals.
- **Important symbols/config:**
  - `cpu_loop(CPUAlphaState *env)` core dispatcher.
  - Trap cases: `EXCP_CALL_PAL`, `EXCP_ARITH`, `EXCP_DEBUG`, `EXCP_ATOMIC`, etc.
  - Syscall path uses `env->error_code == 0x83` (`CALLSYS`) and guest regs `IR_V0`, `IR_A*`.
  - Clears `ENV_FLAG_RX_FLAG` and `lock_addr` after most architectural trap transitions.
- **Dependencies:** `cpu_exec*`, `qemu_process_cpu_events`, `do_syscall`, `force_sig_fault`, `process_pending_signals`, Alpha register constants.
- **Integration role:** Bridge between TCG execution and linux-user ABI semantics (syscall returns, restart behavior, PAL/trap-to-signal mapping).
- **Risks:** Trap-to-signal mapping correctness is critical; wrong `A3/V0` error convention or PC rewind on `-QEMU_ERESTARTSYS` can break libc/syscall wrappers.
- **Study notes:** Verify PAL code numbers (`0x80/0x83/0xAA`) against Alpha/Linux ABI docs and compare with kernel behavior for edge syscalls/signals.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/elfload.c`
- **Purpose:** Selects default CPU model for Alpha ELF loading.
- **Important symbols/config:** `get_elf_cpu_model()` returns constant `"ev67"`.
- **Dependencies:** ELF loader flow calls this hook.
- **Integration role:** Influences default CPU type when running Alpha user binaries.
- **Risks:** Hardcoded model may mismatch binaries targeting older/newer Alpha variants.
- **Study notes:** Check where `eflags` is expected to influence model selection; currently ignored.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/meson.build`
- **Purpose:** Registers Alpha syscall-number header generation.
- **Important symbols/config:** Adds `syscall_nr_generators['alpha']` invoking `syscallhdr.sh`.
- **Dependencies:** Meson `generator(sh, ...)`, `syscall.tbl`, shell script.
- **Integration role:** Build-time creation of `*_nr.h` constants used by syscall emulation.
- **Risks:** Script argument contract must stay aligned with top-level Meson logic.
- **Study notes:** Trace where generated header is consumed in linux-user syscall dispatch.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/signal.c`
- **Purpose:** Alpha-specific signal frame setup/teardown and sigtramp construction.
- **Important symbols/config:**
  - Frame structs: `target_sigcontext`, `target_ucontext`, `target_sigframe`, `target_rt_sigframe`.
  - `setup_frame`, `setup_rt_frame`, `do_sigreturn`, `do_rt_sigreturn`, `setup_sigtramp`.
  - Trampoline opcodes: `INSN_MOV_R30_R16`, `INSN_LDI_R0`, `INSN_CALLSYS`.
- **Dependencies:** `signal-common` helpers (`target_sigsp`, altstack helpers, sigset conversion), user-memory access macros (`__put_user`, `lock_user_struct`), syscall numbers (`TARGET_NR_sigreturn`).
- **Integration role:** Implements Linux user-space signal ABI contract for Alpha (stack layout, handler entry registers, restorer/syscall return path).
- **Risks:**
  - `setup_rt_frame` shows no explicit `unlock_user_struct` on success in this snippet; confirm full-source intent.
  - `do_rt_sigreturn` badframe path calls `unlock_user_struct(frame,...)` after failed lock; relies on macro null-safety.
  - Several `FIXME` traparg fields are zeroed, so advanced diagnostic fidelity is incomplete.
- **Study notes:** Cross-check layouts/field widths against kernel Alpha `sigcontext/ucontext`; validate trampoline bytes with disassembly tests.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/sockbits.h`
- **Purpose:** Alpha target socket option and socket-flag constants.
- **Important symbols/config:** `TARGET_SOL_SOCKET`, many `TARGET_SO_*`, and `TARGET_SOCK_NONBLOCK` override.
- **Dependencies:** Used by socket syscall translation and `setsockopt/getsockopt` marshalling.
- **Integration role:** Keeps guest-visible socket ABI numeric values independent of host.
- **Risks:** Constant drift from kernel ABI causes subtle networking misbehavior.
- **Study notes:** Note explicit comment about `TARGET_O_NONBLOCK` bit clash; this is a key Alpha quirk.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/syscall.tbl`
- **Purpose:** Canonical Alpha syscall-number table (including legacy OSF entries).
- **Important symbols/config:** `<nr> <abi> <name> <entry>` rows; many `sys_ni_syscall` placeholders; Alpha-specific entries (`alpha_clone3`, etc.).
- **Dependencies:** Consumed by `syscallhdr.sh` and likely other generation/parsing logic.
- **Integration role:** Source of truth for generated `TARGET_NR_*` macros and syscall dispatch alignment.
- **Risks:** Table updates must stay synchronized with handlers and compatibility behavior; gaps/reservations matter.
- **Study notes:** Contains both modern and historical OSF-style calls; useful for understanding compatibility burden.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/syscallhdr.sh`
- **Purpose:** Generates header macros from `syscall.tbl`.
- **Important symbols/config:** Filters by ABI set (`$3`), optional `prefix`/`offset`, emits include guard + `#define TARGET_NR_*`.
- **Dependencies:** POSIX shell tools (`grep`, `sort`, `sed`), Meson generator invocation.
- **Integration role:** Build pipeline glue from table data to compile-time constants.
- **Risks:** Parsing assumes 4-column whitespace format; malformed rows or unusual names can break generation.
- **Study notes:** `offset` mode emits expressions `(<offset> + <nr>)`, useful for ABI namespace shifting.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_cpu.h`
- **Purpose:** Alpha linux-user CPU ABI helpers for clone/TLS/SP behavior.
- **Important symbols/config:**
  - `cpu_clone_regs_child`, `cpu_clone_regs_parent`.
  - OSF secondary return in `IR_A4`.
  - `cpu_set_tls` writes `env->unique`.
- **Dependencies:** Clone flags (`CLONE_SETTLS`), Alpha reg indices.
- **Integration role:** Ensures guest-visible fork/clone register semantics match Alpha kernel ABI.
- **Risks:** Incorrect secondary-return handling breaks thread libraries and fork detection logic.
- **Study notes:** Distinctive Alpha/OSF convention (`A4` parent/child indicator) is easy to overlook.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_elf.h`
- **Purpose:** Declares target ELF class/machine for Alpha linux-user.
- **Important symbols/config:** `ELF_CLASS = ELFCLASS64`, `ELF_MACHINE = EM_ALPHA`.
- **Dependencies:** ELF loader and binary format checks.
- **Integration role:** Ensures Alpha binaries are recognized/handled with correct ELF expectations.
- **Risks:** Minimal; mismatch would prevent correct loading.
- **Study notes:** Confirms Alpha user ABI here is strictly 64-bit ELF.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_errno_defs.h`
- **Purpose:** Overrides generic errno mapping with Alpha-specific numeric values.
- **Important symbols/config:** Large set of `#undef/#define TARGET_E*` remaps (notably `TARGET_EAGAIN=35`, `TARGET_ENOSYS=78`, etc.).
- **Dependencies:** Includes generic errno baseline, used across syscall return translation.
- **Integration role:** Converts host errno behavior into guest ABI-correct errno numbers.
- **Risks:** Any wrong mapping causes user-visible incorrect error handling; especially dangerous for retry logic (`EAGAIN`, `EINPROGRESS`).
- **Study notes:** This file is foundational for correctness despite being “just constants.”

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_fcntl.h`
- **Purpose:** Alpha-specific open/fcntl constants and lock op values.
- **Important symbols/config:** `TARGET_O_*`, `TARGET_F_*`, `TARGET_F_*LCK`, then includes generic `fcntl.h`.
- **Dependencies:** File syscall translation (`open`, `fcntl`, `dup*`, etc.).
- **Integration role:** Defines guest bitmasks/commands before generic helpers fill the rest.
- **Risks:** Bit mismatch leads to wrong open-mode semantics; `TARGET_O_LARGEFILE=0` assumes always-64-bit ABI.
- **Study notes:** Check interaction with socket constant overrides (`TARGET_SOCK_NONBLOCK` in `sockbits.h`).

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_mman.h`
- **Purpose:** Alpha target `mmap/madvise/msync` constants and VA layout anchors.
- **Important symbols/config:** `TARGET_MAP_*`, `TARGET_MADV_DONTNEED`, `TASK_UNMAPPED_BASE`, `ELF_ET_DYN_BASE`.
- **Dependencies:** Memory syscall translation, ELF loader address placement.
- **Integration role:** Aligns virtual address policy and mapping flags with Alpha Linux expectations.
- **Risks:** Wrong base constants can cause ASLR/loader collisions or incompatibilities.
- **Study notes:** Comments cite upstream Alpha kernel headers for chosen address bases.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_prctl.h`
- **Purpose:** Reuses generic unaligned-access `prctl` definitions for Alpha.
- **Important symbols/config:** Single include of `../generic/target_prctl_unalign.h`.
- **Dependencies:** Generic prctl translation layer.
- **Integration role:** Indicates Alpha uses generic unaligned prctl ABI constants.
- **Risks:** If Alpha diverges from generic values, this indirection could hide mismatch.
- **Study notes:** Lightweight arch shim file; behavior lives in generic header.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_proc.h`
- **Purpose:** Alpha-specific `/proc/cpuinfo` emulation helpers.
- **Important symbols/config:**
  - `alpha_phys_addr_space_bits()` maps `implver` to 34/40/44 bits.
  - `open_cpuinfo()` prints synthetic Alpha cpuinfo text.
  - `HAVE_ARCH_PROC_CPUINFO` enables arch override.
- **Dependencies:** QEMU object model (`object_class_get_name`), host syscalls (`sysconf`, `sched_getaffinity`, `dprintf`), CPU state.
- **Integration role:** Provides guest-visible procfs identity and capabilities in linux-user mode.
- **Risks:** Affinity mask uses `unsigned long`-sized buffer; may truncate on large host CPU counts.
- **Study notes:** Model string extracted from class name prefix before `-`; fragile if naming changes.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_resource.h`
- **Purpose:** Alpha overrides for resource-limit constants.
- **Important symbols/config:** `TARGET_RLIM_INFINITY`, `TARGET_RLIMIT_NOFILE/AS/NPROC/MEMLOCK`.
- **Dependencies:** Generic resource header.
- **Integration role:** Keeps `getrlimit/setrlimit` ABI numbers and infinities guest-correct.
- **Risks:** Incorrect constants produce silent policy misreporting.
- **Study notes:** Small but high-impact for compatibility with tooling that inspects limits.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_signal.h`
- **Purpose:** Alpha target signal numbers, sigaction flags, altstack structs, and gentrap codes.
- **Important symbols/config:**
  - `TARGET_SIG*` numbering (`SIGRTMIN=32`).
  - `target_sigaltstack` layout and `TARGET_SS_*`.
  - `TARGET_SA_*` flags and `TARGET_ARCH_HAS_*` feature toggles.
  - `TARGET_GEN_*` trap reason codes used by `cpu_loop.c`.
- **Dependencies:** Signal delivery/restoration code, syscall handlers, trap translation.
- **Integration role:** Defines ABI contract for all signal-related paths.
- **Risks:** Number/flag mismatch breaks handlers and libc assumptions.
- **Study notes:** Includes Alpha-specific semantic notes (`SIGSTKFLT` actually `SIGEMT`, `SIGPWR` actually `SIGINFO`).

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_structs.h`
- **Purpose:** Alpha ABI layouts for selected SysV IPC structs.
- **Important symbols/config:** `target_ipc_perm`, `target_shmid_ds`.
- **Dependencies:** IPC syscall marshalling (`shmctl`, etc.).
- **Integration role:** Ensures guest<->host struct conversion uses correct field sizes/order.
- **Risks:** Any padding/alignment mistake causes data corruption or incorrect metadata in IPC syscalls.
- **Study notes:** Contains explicit unused fields; preserve for binary compatibility.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/target_syscall.h`
- **Purpose:** Alpha syscall-related constants and uname policy.
- **Important symbols/config:** `UNAME_MACHINE "alpha"`, `UNAME_MINIMUM_RELEASE "2.6.32"`, `TARGET_GSI_*`, `TARGET_SSI_*`, UAC/MCL flags.
- **Dependencies:** OSF compatibility syscall handlers (`getsysinfo/setsysinfo`), uname emulation.
- **Integration role:** Supplies arch-specific constants used by syscall implementation logic.
- **Risks:** Typo/comment mismatch: comment says `sys_ofs_setsysinfo` while constants are `SSI`; verify naming consistency.
- **Study notes:** Constants indicate retained support for legacy Alpha OSF control APIs.

### FILE: `sources/virtualization-containers/qemu/linux-user/alpha/termbits.h`
- **Purpose:** Alpha termios/tty ABI structures, flags, and ioctl numbers.
- **Important symbols/config:**
  - Structs: `target_termios`, `target_termios2`, `target_ktermios`.
  - Many `TARGET_` bitmasks and `TARGET_TIOC*` ioctl encodings.
- **Dependencies:** ioctl translation framework/macros (`TARGET_IO*`) and terminal-related syscall handling.
- **Integration role:** Core mapping layer for tty behavior and termios data exchange.
- **Risks:**
  - Several aliases reference unprefixed names (`FIONREAD`, `B19200`, `TIOCM_CAR`, etc.); may rely on external macro context and can be brittle.
  - Mixed octal/hex constants require careful review during maintenance.
- **Study notes:** High-volume constants file; automated ABI comparison against kernel Alpha headers is worthwhile.

