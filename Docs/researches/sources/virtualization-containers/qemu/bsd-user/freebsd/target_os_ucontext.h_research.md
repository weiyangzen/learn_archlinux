# Research: sources/virtualization-containers/qemu/bsd-user/freebsd/target_os_ucontext.h

Source group: `group-036091-8bbceb571f7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/host-os.h`
- **Purpose:** Declares FreeBSD as the default BSD target flavor for this host layer.
- **Key symbols/config:** `HOST_DEFAULT_BSD_TYPE target_freebsd`.
- **Dependencies:** Consumed by common BSD-user build/runtime selection logic.
- **Integration role:** Tiny compile-time selector.
- **Risks:** Minimal; wrong default would route to wrong syscall ABI set.
- **Study notes:** Entry point for “which BSD personality” defaults.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/meson.build`
- **Purpose:** Build wiring for FreeBSD-specific BSD-user sources.
- **Key symbols/config:** `custom_target('bsd-syscall-h', ...)` generates syscall number header from `/usr/include/sys/syscall.h`; adds `os-stat.c`, `os-proc.c`, `os-sys.c`, `os-syscall.c`.
- **Dependencies:** `scripts/syscallhdr.sh`, host FreeBSD headers, Meson `bsd_user_ss`.
- **Integration role:** Connects FreeBSD host headers to generated target syscall table.
- **Risks:** Hardcoded input path (`/usr/include/...`) is host-environment sensitive.
- **Study notes:** Trace syscall-number drift here first.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-ioctl-cmds.h`
- **Purpose:** Master ioctl mapping table for FreeBSD emulation.
- **Key symbols/config:** `IOCTL(...)`, `IOCTL_SPECIAL(...)` entries across tty/filio/in6/disk/sockio/lagg/etc; conditional entries via `#ifdef`.
- **Dependencies:** Macro framework from BSD ioctl core plus struct descriptors (`STRUCT_*`) from type tables.
- **Integration role:** Drives command decoding + argument marshalling rules.
- **Risks:** Missing/wrong direction or struct type causes silent memory corruption or bad ioctl behavior.
- **Study notes:** This is the highest-value file when debugging ioctl incompatibility.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-ioctl-cryptodev.h`
- **Purpose:** Target-side cryptodev ABI structs and ioctl constants.
- **Key symbols/config:** `target_session_op`, `target_session2_op`, `target_crypt_op`, `target_crypt_aead`, `TARGET_CIOC*`.
- **Dependencies:** `abi_*` types, `TARGET_IO*` macros from ioccom layer.
- **Integration role:** Defines exact wire layout for cryptodev ioctl translation.
- **Risks:** Pointer-size/packing mismatches are high risk; cryptography paths are sensitive to subtle ABI drift.
- **Study notes:** Compare against host `opencrypto/cryptodev.h` for version skew.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-ioctl-disk.h`
- **Purpose:** Disk ioctl constants and minimal struct definitions.
- **Key symbols/config:** `TARGET_DIOCG*` set, `target_diocgattr_arg`, path/ident size constants.
- **Dependencies:** `TARGET_IO*` macros and ABI scalar typedefs.
- **Integration role:** Enables basic disk query/control ioctl translation.
- **Risks:** Several advanced ioctls intentionally unsupported/commented out.
- **Study notes:** Good map of supported vs deferred disk ioctl surface.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-ioctl-filio.h`
- **Purpose:** `sys/filio.h` ioctl ABI definitions for target.
- **Key symbols/config:** `TARGET_FIOCLEX`, `TARGET_FIONREAD`, `TARGET_FIOSEEKDATA/HOLE`, `target_fiodgname_arg`.
- **Dependencies:** `TARGET_IO*` macros, `abi_ulong`.
- **Integration role:** Supports fd-level generic file ioctl translation.
- **Risks:** `off_t` in macros can vary by ABI; needs consistency with target model.
- **Study notes:** Small but frequently hit by userland libraries.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-ioctl-in6_var.h`
- **Purpose:** IPv6 interface/ioctl target structures and constants.
- **Key symbols/config:** `target_in6_addr`, `target_sockaddr_in6`, `target_in6_ifreq`, ND structs, many `TARGET_SIOC*IN6`.
- **Dependencies:** Includes `os-ioctl-sockio.h`; relies on `target_time_t`, `TARGET_IFNAMSIZ`.
- **Integration role:** Marshals complex IPv6 network ioctl payloads.
- **Risks:** Large unions/arrays and time fields are ABI-fragile; many `notyet` gaps.
- **Study notes:** Cross-check struct field order carefully when extending support.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-ioctl-ioccom.h`
- **Purpose:** Recreates FreeBSD ioctl encoding scheme for target ABI.
- **Key symbols/config:** `TARGET_IOCPARM_SHIFT/MASK`, `TARGET_IOC_*`, `TARGET_IO/IOR/IOW/IOWR`.
- **Dependencies:** `abi_ulong`.
- **Integration role:** Foundation macro layer used by all ioctl constant headers.
- **Risks:** Any constant mismatch breaks command-number compatibility globally.
- **Study notes:** Core reference for command bit layout.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-ioctl-sockio.h`
- **Purpose:** Socket/interface ioctl structs + constants (`sys/sockio.h`, `net/if.h`, related subsystems).
- **Key symbols/config:** `target_ifreq`, `target_ifconf`, `target_ifdrv`, group/media/stat/80211/lagg structs; extensive `TARGET_SIOC*`.
- **Dependencies:** `target_sockaddr` type, `ETHER_ADDR_LEN`, ABI typedefs.
- **Integration role:** Major networking ioctl ABI bridge.
- **Risks:** Dense union-rich structs; field-size mismatch can break interface configuration queries.
- **Study notes:** Pair with `os-ioctl-types.h` (flattened structure descriptors).

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-ioctl-ttycom.h`
- **Purpose:** TTY termios/winsize constants, flags, and ioctl numbers.
- **Key symbols/config:** `target_termios`, `target_winsize`, `TARGET_TIOC*`, many flag bitmasks and control-char indices.
- **Dependencies:** Includes `os-ioctl-ioccom.h`; uses `target_timeval`.
- **Integration role:** Terminal behavior compatibility for interactive apps.
- **Risks:** Flag bit mismatches lead to subtle terminal mode bugs.
- **Study notes:** This mirrors FreeBSD termios semantics rather than Linux defaults.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-ioctl-types.h`
- **Purpose:** Declarative ioctl-argument structure schemas for translator.
- **Key symbols/config:** `STRUCT(...)`, `STRUCT_SPECIAL(termios)`, `TYPE_*`, `MK_ARRAY/MK_STRUCT` descriptors for ifreq/lagg/in6/etc.
- **Dependencies:** Macro DSL from ioctl translation core; constants from sockio headers.
- **Integration role:** Enables generic pack/unpack without handwritten per-ioctl codecs.
- **Risks:** Descriptor drift from C struct definitions causes silent corruption.
- **Study notes:** Validate this file whenever struct definitions change.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-misc.h`
- **Purpose:** FreeBSD-specific misc syscall shims (`shm_open2`, `shm_rename`).
- **Key symbols/config:** `do_freebsd_shm_open2`, `do_freebsd_shm_rename`; version guards on `__FreeBSD_version`.
- **Dependencies:** host libc/syscall symbols (`__sys_shm_open2`, `shm_rename`), flag tables.
- **Integration role:** Adds newer shm APIs while preserving build on older systems.
- **Risks:** Version gating and symbol availability are portability hotspots.
- **Study notes:** Good example of safe user-pointer lock/unlock pattern.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-proc.c`
- **Purpose:** FreeBSD process-side implementations: exec argument marshalling + `procctl` translation.
- **Key symbols/config:** `freebsd_exec_common`, `do_freebsd_procctl`, converters `t2h_procctl_cmd`, `h2t_*`, `t2h_*`.
- **Dependencies:** QEMU user-memory helpers (`lock_user*`, `get_user_ual`), FreeBSD `procctl` structs, glib allocators.
- **Integration role:** Bridges high-impact process control syscalls and ABI conversion.
- **Risks:** Complex 32-bit arg-pair alignment logic; reaper struct conversions are error-prone. `t2h_procctl_cmd` handles only a subset of target commands while later code references `PROC_REAP_GETPIDS`, suggesting potential command-mapping gap.
- **Study notes:** Audit error paths and unlock behavior first when debugging exec/procctl failures.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-proc.h`
- **Purpose:** Inline syscall wrappers for process operations.
- **Key symbols/config:** `do_freebsd_*` wrappers for `wait4/wait6`, fork/rfork/pdfork, loginclass, procdesc PID, exec/fexec.
- **Dependencies:** `safe_wait4/safe_wait6`, signal/rusage converters, CPU register helpers (`set_second_rval`, `target_cpu_clone_regs`).
- **Integration role:** Direct syscall glue used by dispatcher.
- **Risks:** `rfork` intentionally rejects `TARGET_RFSPAWN`; ABI-arg shifting for `wait6` is architecture sensitive.
- **Study notes:** Behavior comments explain why some FreeBSD semantics are constrained under emulation.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-stat.c`
- **Purpose:** Host↔target conversion for stat/statfs/fhandle and fcntl-cmd mapping.
- **Key symbols/config:** `h2t_freebsd11_stat`, `h2t_freebsd_stat`, `h2t_freebsd*_statfs`, `t2h_freebsd_fhandle`, `target_to_host_fcntl_cmd`.
- **Dependencies:** target struct definitions, byte-order helpers, user-memory lock APIs.
- **Integration role:** Central ABI conversion backend for stat-family syscalls.
- **Risks:** Potential copy/paste bug in `fh_fsid.val[1]` assignment reads/writes `val[0]` slot in both directions.
- **Study notes:** Conversion code is repetitive; good candidate for focused regression tests.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-stat.h`
- **Purpose:** Declarations and inline wrappers for stat/fh/getfsstat/getdirentries/fcntl/realpathat.
- **Key symbols/config:** FreeBSD11 compat symbol declarations (`__sym_compat`), `do_freebsd*` wrappers, `TARGET_F_*` handling in `do_freebsd_fcntl`.
- **Dependencies:** libc compat symbols, conversion functions from `os-stat.c`, lock/unlock path macros.
- **Integration role:** Exposes both legacy and modern FreeBSD stat ABI entrypoints.
- **Risks:** Uses `alloca` based on user-provided sizes in getfsstat paths; needs size sanity.
- **Study notes:** Important for compat behavior across FreeBSD ABI generations.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-strace.h`
- **Purpose:** FreeBSD strace hook for `sysarch` printing.
- **Key symbols/config:** `do_os_print_sysarch` delegating to `do_freebsd_arch_print_sysarch`.
- **Dependencies:** `target_arch_sysarch.h`.
- **Integration role:** OS-specific trace formatting shim.
- **Risks:** Minimal; correctness depends on arch-specific printer.
- **Study notes:** Thin adapter by design.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-sys.c`
- **Purpose:** Emulation of FreeBSD `sysctl`/`sysctlbyname` and `sysarch` with host-target ABI conversion.
- **Key symbols/config:** `guest_ctl_size`/`host_ctl_size`, `do_freebsd_sysctl_oid`, special handling for `KERN_USRSTACK`, `HW_*`, name2oid/oidfmt converters, 32-bit saturation/scaling helpers.
- **Dependencies:** host `sysctl` API, QEMU page/ABI helpers, endian swap helpers.
- **Integration role:** Critical virtualization layer for kernel-tunable and environment queries.
- **Risks:** Complex type/length conversion paths (especially ABI32 long/ulong) are high bug surface.
- **Study notes:** Read with FreeBSD `ctl_size` semantics in mind; this file encodes many compatibility policies.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-syscall.c`
- **Purpose:** Main FreeBSD syscall dispatcher and common helper implementations.
- **Key symbols/config:** `freebsd_syscall` giant switch, `do_freebsd_syscall` wrapper with strace hooks, `lock_iovec`/`unlock_iovec`, `get_errno`.
- **Dependencies:** BSD-independent shims (`bsd-file/ioctl/mem/proc/misc`), FreeBSD-specific wrappers (`os-stat/proc/misc/sys`), generated syscall numbers.
- **Integration role:** Core execution path for all guest syscalls.
- **Risks:** Large switch must track syscall-number tables exactly; iovec partial-failure semantics are subtle.
- **Study notes:** Start here for unsupported syscall triage and end-to-end call flow.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/os-syscall.h`
- **Purpose:** OS-specific syscall definitions shared by generic syscall layer.
- **Key symbols/config:** includes generated `syscall_nr.h`; defines `target_time_t` (i386 special-case), `target_suseconds_t`.
- **Dependencies:** target arch macros.
- **Integration role:** Normalizes time-type ABI for syscall structs.
- **Risks:** Time type mismatch can break many structures.
- **Study notes:** Small but foundational ABI typedef file.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/qemu-os.h`
- **Purpose:** FreeBSD OS-layer public declarations and required system headers.
- **Key symbols/config:** prototypes for stat/fhandle/statfs converters and fcntl-cmd mapper.
- **Dependencies:** FreeBSD kernel/user headers and forward declaration of `freebsd11_stat`.
- **Integration role:** Shared include for FreeBSD-specific implementation units.
- **Risks:** Header drift can cause compile issues across FreeBSD versions.
- **Study notes:** Acts as central declaration hub for this OS subtree.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/strace.list`
- **Purpose:** Static syscall-to-string/formatter table for FreeBSD strace output.
- **Key symbols/config:** entries `{ NR, "name", "fmt", pre, post }` with custom printers like `print_sysctl`, `print_ioctl`, `print_execve`.
- **Dependencies:** generated syscall numbers and strace printer functions.
- **Integration role:** Human-readable tracing for debugging emulation.
- **Risks:** Stale/inaccurate format specifiers can mislead debugging.
- **Study notes:** Coverage map of which syscalls have enriched trace formatting.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/target_os_elf.h`
- **Purpose:** FreeBSD ELF loader constants and auxv construction.
- **Key symbols/config:** FreeBSD aux keys (`FREEBSD_AT_NCPUS/HWCAP/HWCAP2`), mapping limits, `target_create_elf_tables`.
- **Dependencies:** arch ELF headers, endian helpers, loader arg builder, uid/gid syscalls.
- **Integration role:** Builds initial process metadata visible to guest runtime/linker.
- **Risks:** Auxv ordering/count (`DLINFO_ITEMS`) and stack alignment must remain exact.
- **Study notes:** Essential for loader/runtime startup compatibility.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/target_os_siginfo.h`
- **Purpose:** Target FreeBSD signal ABI types and si_code constants.
- **Key symbols/config:** `target_sigset_t`, `target_sigaction`, `target_siginfo_t`, `target_sigevent`, code enums (`TARGET_SEGV_*`, etc.).
- **Dependencies:** ABI scalar types.
- **Integration role:** Shared signal payload contract between emulation and guest expectations.
- **Risks:** Layout/union mismatch can corrupt signal handlers.
- **Study notes:** Keep aligned with FreeBSD `siginfo` growth semantics.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/target_os_signal.h`
- **Purpose:** FreeBSD signal number/flag constants and signal API glue declarations.
- **Key symbols/config:** `TARGET_SIG*` map, `TARGET_SA_*`, `TARGET_SS_*`, `setup_sigframe_arch` prototype.
- **Dependencies:** `target_os_siginfo.h`, `target_arch_signal.h`.
- **Integration role:** Unifies OS-level signal semantics across architectures.
- **Risks:** Numeric mismatch would break delivered/handled signal behavior.
- **Study notes:** Reference file for signal constant parity checks.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/target_os_stack.h`
- **Purpose:** FreeBSD initial user stack construction for new processes.
- **Key symbols/config:** `setup_initial_stack`, `target_ps_strings`, sigtramp install, SSP canary injection, page-size array, argv/env copyout.
- **Dependencies:** VM params (`target_stkbas/stksiz`), sigtramp arch helper, guest random API, target memory copy helpers.
- **Integration role:** Defines guest-visible startup stack layout and metadata.
- **Risks:** Tight pointer arithmetic and boundary checks; layout deviations can break runtime/linker assumptions.
- **Study notes:** Comment documents deliberate divergence to avoid QEMU code-page/stack conflict.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/target_os_thread.h`
- **Purpose:** Thread OS shim include.
- **Key symbols/config:** Includes `target_arch_thread.h` only.
- **Dependencies:** Architecture-specific thread ABI layer.
- **Integration role:** Placeholder for OS-level thread customization.
- **Risks:** Minimal currently.
- **Study notes:** Extension point if FreeBSD-specific thread glue grows.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/target_os_ucontext.h`
- **Purpose:** Common FreeBSD `ucontext` ABI definitions and interfaces.
- **Key symbols/config:** `target_ucontext_t`, `TARGET_MC_GET_CLEAR_RET`, static-size asserts, mcontext/ucontext helper prototypes.
- **Dependencies:** Requires `target_mcontext_t` predefined by architecture layer.
- **Integration role:** Bridges signal frame context save/restore and `sigreturn`.
- **Risks:** Strict size assertions indicate ABI brittleness.
- **Study notes:** Critical interface between OS-generic and arch-specific signal context code.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/target_os_user.h`
- **Purpose:** Large set of FreeBSD `sys/user.h`-style target structures and constants.
- **Key symbols/config:** `target_kinfo_proc`, `target_kinfo_file`, `target_kinfo_vmentry`, capability rights, sockaddr storage, numerous size constants.
- **Dependencies:** signal/rusage/time structs, PATH constants, FreeBSD version conditionals for layout variants.
- **Integration role:** Sysctl/process-introspection ABI definitions for data marshaling.
- **Risks:** Very high layout complexity; version-conditional fields increase mismatch risk.
- **Study notes:** Use as authoritative target layout reference for proc/vm/file info paths.

## `sources/virtualization-containers/qemu/bsd-user/freebsd/target_os_vmparam.h`
- **Purpose:** FreeBSD VM-related target definitions (`ps_strings`, stack base/size linkage).
- **Key symbols/config:** `target_ps_strings`, `TARGET_PS_STRINGS` macro, extern `target_stkbas/target_stksiz`.
- **Dependencies:** `target_arch_vmparam.h`.
- **Integration role:** Shared constants used by stack setup and sysctl emulation (`KERN_PS_STRINGS`).
- **Risks:** Wrong stack-top math affects process metadata consumers.
- **Study notes:** Simple but central to process startup ABI consistency.

