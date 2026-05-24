# Research: sources/virtualization-containers/qemu/bsd-user/signal-common.h

Source group: `group-036088-320f67a7e0fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/bsd-user/bsd-file.h`
- **Purpose:** Inline syscall shims for BSD file/path I/O in user-mode emulation, including read/write/readv/writev/open/path operations, mount/link/chown/chmod, and shared helpers.
- **Key symbols/config:** `LOCK_PATH/UNLOCK_PATH`, `LOCK_PATH2`, `lock_iovec/unlock_iovec`, `safe_*` wrappers, `regpairs_aligned()` + `target_arg64()` for 32-bit ABI 64-bit args.
- **Dependencies:** `qemu/path.h`, `qemu.h` user-memory lock helpers, host libc/syscalls, target errno mapping via `get_errno()`.
- **Integration role:** Used by syscall dispatch layer (`do_freebsd_syscall`) to safely bridge guest pointers and host syscalls.
- **Risks/study notes:** Many calls are marked `/* XXX path(p)? */`, meaning path-rewrite policy is inconsistently applied; `mount` explicitly skips locking opaque arg4; several wrappers mix direct host calls and safe-syscall wrappers, so EINTR/restart behavior should be audited.

## `sources/virtualization-containers/qemu/bsd-user/bsd-ioctl.c`
- **Purpose:** BSD `ioctl(2)` translation engine from target ABI command/struct layouts to host ABI.
- **Key symbols/config:** `IOCTLEntry`, `ioctl_entries[]` (from `os-ioctl-cmds.h`), struct type registry via `thunk_*`, special handlers (`do_ioctl_in6_ifreq_sockaddr_int`), `MAX_STRUCT_SIZE`.
- **Dependencies:** Heavy BSD kernel headers (`sockio`, `ttycom`, `disk`, `cryptodev`, net headers), QEMU thunk framework, `safe_ioctl`, target/host bit/byte-swap helpers.
- **Integration role:** Central ioctl dispatcher (`do_bsd_ioctl`) used by syscall path; `init_bsd_ioctl()` performs runtime struct registration and ioctl size patching.
- **Risks/study notes:** Fixed `MAX_STRUCT_SIZE=4096` can be a hard ceiling for complex ioctl payloads; unsupported commands return `-TARGET_ENOSYS`/`-TARGET_ENXIO`; size-field patching logic depends on sentinel-encoded command defs being correct.

## `sources/virtualization-containers/qemu/bsd-user/bsd-ioctl.h`
- **Purpose:** Public interface for BSD ioctl emulation unit.
- **Key symbols/config:** `do_bsd_ioctl()`, `init_bsd_ioctl()`.
- **Dependencies:** `abi_long` types via shared QEMU headers.
- **Integration role:** Called by syscall dispatcher and startup init path.
- **Risks/study notes:** Minimal header; behavior complexity is entirely in `bsd-ioctl.c`.

## `sources/virtualization-containers/qemu/bsd-user/bsd-mem.c`
- **Purpose:** Shared-memory and IPC descriptor conversion helpers plus target `brk` globals.
- **Key symbols/config:** `bsd_shm_regions[]`, `target_brk`, `initial_target_brk`, `target_set_brk`, `target_to_host_shmid_ds`, `host_to_target_shmid_ds`.
- **Dependencies:** `qemu.h`, `qemu-bsd.h`, guest-user memory access macros (`lock_user_struct`, `__get_user`, `__put_user`).
- **Integration role:** Back-end conversion support used by memory/IPC syscall shims in `bsd-mem.h`/`bsd-misc.h`.
- **Risks/study notes:** Correctness depends on exact struct layout parity in `syscall_defs.h`; brk initialization is page-aligned and becomes baseline for `obreak`.

## `sources/virtualization-containers/qemu/bsd-user/bsd-mem.h`
- **Purpose:** Inline memory/VM syscall shims (`mmap`, `mprotect`, `shm*`, `obreak`, `madvise`, etc.) for guest ABI.
- **Key symbols/config:** `do_bsd_mmap`, `do_obreak`, `do_bsd_shmat/shmdt`, `do_bsd_shmctl`, `WITH_MMAP_LOCK_GUARD`, `PAGE_PASSTHROUGH` checks.
- **Dependencies:** `target_mmap/munmap/mprotect` from `mmap.c`, page-flag APIs, `qemu-bsd.h` conversion helpers, host SysV SHM APIs.
- **Integration role:** Core VM syscall bridge between guest process model and host mappings/page tables.
- **Risks/study notes:** `MADV_DONTNEED` emulation is intentionally partial; SHM tracking is bounded by `N_BSD_SHM_REGIONS` and can become untracked if exhausted; `IPC_STAT` path in `do_bsd_shmctl` should be reviewed for read/write direction assumptions.

## `sources/virtualization-containers/qemu/bsd-user/bsd-misc.c`
- **Purpose:** Conversion helpers for UUID, semaphores, and message queue descriptor structures/arrays.
- **Key symbols/config:** `host_to_target_uuid`, `target_to_host_semarray`, `host_to_target_semarray`, `*_semid_ds`, `*_msqid_ds`.
- **Dependencies:** SysV IPC headers, UUID header, `qemu-bsd.h`, user-memory lock/get/put helpers.
- **Integration role:** Utility conversion layer consumed by inline syscall wrappers in `bsd-misc.h`.
- **Risks/study notes:** Multiple assignments appear directionally inconsistent (host↔target writes), so this file is high-priority for semantic verification with tests.

## `sources/virtualization-containers/qemu/bsd-user/bsd-misc.h`
- **Purpose:** Inline shims for miscellaneous syscalls: `uuidgen`, System V sem/msg APIs, unsupported stubs (`quotactl`, `reboot`), `getdtablesize`.
- **Key symbols/config:** `bsd_msgmax` lazy cache via `sysctlbyname`, `do_bsd___semctl`, `do_bsd_msgsnd/msgrcv`, `bsd_validate_msgsz`.
- **Dependencies:** `qemu-bsd.h` conversion functions, host `semctl/msgctl/msgrcv/msgsnd`, target constants from `syscall_defs.h`.
- **Integration role:** Syscall-emulation front-end for IPC-heavy BSD APIs.
- **Risks/study notes:** Several code paths should be audited for pointer locking and copy direction (`semop`, semctl union handling, message buffer locking/copy bounds); some wrappers return raw host results instead of standardized `get_errno()` style.

## `sources/virtualization-containers/qemu/bsd-user/bsd-proc.c`
- **Purpose:** Process/resource conversion helpers: rlimit/rusage mapping, waitstatus signal translation, CPU-count probing.
- **Key symbols/config:** `target_to_host_rlim`, `host_to_target_rlim`, `h2g_rusage`, `host_to_target_waitstatus`, `bsd_get_ncpu`.
- **Dependencies:** `sys/resource.h`, `sys/wait.h`, `sys/cpuset.h`, signal mapping from `signal-common.h`.
- **Integration role:** Shared helper layer for process syscalls in `bsd-proc.h` and other syscall handlers.
- **Risks/study notes:** `h2g_rusage` field mapping should be checked carefully (duplicate/omitted fields are easy here); CPU count falls back to `sysconf` then hardcoded `1`.

## `sources/virtualization-containers/qemu/bsd-user/bsd-proc.h`
- **Purpose:** Inline process/account/sysid syscall shims (exit, ids, groups, rlimit/rusage, session/process group, priority, and stubs).
- **Key symbols/config:** `do_bsd_exit`, `do_bsd_getrlimit/setrlimit`, `do_bsd_getresuid/getresgid`, many direct passthrough wrappers.
- **Dependencies:** `qemu-bsd.h` converters, `gdbstub/syscalls.h`, plugin hooks (`qemu_plugin_user_exit`), host libc process APIs.
- **Integration role:** Main process-related syscall bridge for BSD user-mode runtime.
- **Risks/study notes:** Group list size assumptions and target-width conversions need validation on platforms where `gid_t` width differs; several syscalls intentionally `-TARGET_ENOSYS`.

## `sources/virtualization-containers/qemu/bsd-user/bsdload.c`
- **Purpose:** Binary loader front-end: validates executable, resolves path, prepares `bsd_binprm`, and dispatches ELF load.
- **Key symbols/config:** `prepare_binprm`, `loader_build_argptr`, `loader_exec`, `memcpy_to_target`.
- **Dependencies:** Host filesystem APIs (`stat`, `realpath`, `open`, `read`), ELF loader (`load_elf_binary`), target user-memory helpers.
- **Integration role:** Entry from `main.c` into architecture/OS ELF loading flow.
- **Risks/study notes:** Error handling mixes errno returns and hard `exit()` in some paths; only ELF supported here; pointer ownership (`path` from different sources) should be reviewed for lifecycle consistency.

## `sources/virtualization-containers/qemu/bsd-user/elfcore.c`
- **Purpose:** Stub core-dump implementation.
- **Key symbols/config:** `elf_core_dump` creates/bswaps empty `elf_note`, returns success.
- **Dependencies:** Included by `elfload.c`; relies on note byte-swap helper.
- **Integration role:** Placeholder when core dump hook is wired.
- **Risks/study notes:** Function is non-functional by design; signal core output is effectively disabled/minimal.

## `sources/virtualization-containers/qemu/bsd-user/elfload.c`
- **Purpose:** Full ELF image/interpreter loader, stack setup, PT_LOAD mapping, aux/table prep, symbol loading for debug logs.
- **Key symbols/config:** endianness swap helpers (`bswap_*`), `copy_elf_strings`, `setup_arg_pages`, `load_elf_sections`, `load_elf_interp`, `load_elf_binary`.
- **Dependencies:** `target_os_*` includes, `target_mmap/mprotect`, `qemu/path.h`, disassembly symbol infra, bsd binprm/image structs.
- **Integration role:** Core executable loading engine used by `loader_exec`; establishes entry point, stack, brk, and runtime metadata.
- **Risks/study notes:** Several fatal paths call `exit()` instead of returning cleanly; loader correctness depends on subtle host/target page-size interactions (`padzero`, partial-page handling); parser/read control flow around `lseek/read` deserves targeted tests.

## `sources/virtualization-containers/qemu/bsd-user/errno_defs.h`
- **Purpose:** Target errno namespace for BSD emulation.
- **Key symbols/config:** `TARGET_E*` constants, internal `TARGET_EJUSTRETURN`/`TARGET_ERESTART`, static assert with `QEMU_ERESTARTSYS`.
- **Dependencies:** `special-errno.h`, shared syscall error translation.
- **Integration role:** Canonical errno values used by syscall shims and conversion routines.
- **Risks/study notes:** Any host/target mismatch here propagates globally; alias lines should be checked for consistent target-prefixed usage.

## `sources/virtualization-containers/qemu/bsd-user/main.c`
- **Purpose:** BSD user-mode emulator entrypoint: CLI parsing, environment shaping, CPU/TCG init, guest VA reservation, binary load, signal/syscall loop startup.
- **Key symbols/config:** `MAX_RESERVED_VA`, `guest_base/reserved_va`, `adjust_ssize`, `fork_start/fork_end`, `thread_cpu`, `cpu_loop`.
- **Dependencies:** Broad QEMU subsystems (trace, plugins, gdbstub, accel, crypto, page-vary, guest-random), loader (`loader_exec`), syscall/signal init.
- **Integration role:** Top-level orchestrator that wires all bsd-user modules and runs guest CPU loop.
- **Risks/study notes:** Manual option parsing has places that appear to rely on `optarg` semantics (`seed`/`trace`) and should be validated; reserve/guest-base logic is critical for 32-on-64 safety and failure modes should be integration-tested.

## `sources/virtualization-containers/qemu/bsd-user/meson.build`
- **Purpose:** Build manifest for bsd-user subsystem.
- **Key symbols/config:** `have_bsd_user` gate, `bsd_user_ss` sources list, required libs `elf/procstat/kvm`, host OS subdir inclusion.
- **Dependencies:** Meson source sets and host-specific build glue under `host_os`.
- **Integration role:** Controls compilation/link inclusion under `CONFIG_BSD_USER`.
- **Risks/study notes:** Hard-required external libs make portability sensitive to host package availability.

## `sources/virtualization-containers/qemu/bsd-user/mmap.c`
- **Purpose:** Target address-space mapping engine and mmap lock implementation for bsd-user.
- **Key symbols/config:** `mmap_lock/unlock`, `target_mmap/munmap/mprotect/msync`, `mmap_find_vma`, `mmap_next_start`, reserved-VA logic.
- **Dependencies:** Host `mmap/mprotect/munmap`, QEMU page tables (`page_get/set_flags`, range checks), guest-host address translation helpers.
- **Integration role:** Foundation for all guest memory syscalls and ELF/load-time mappings.
- **Risks/study notes:** This code handles many host-vs-target page-size corner cases and is regression-prone; MAP flag compatibility checks and fragmented-page mapping paths (`mmap_frag`) are high-value fuzz/test targets.

## `sources/virtualization-containers/qemu/bsd-user/plugin-api.c`
- **Purpose:** BSD-user-specific plugin API glue.
- **Key symbols/config:** Includes common user plugin implementation `common-user/plugin-api.c.inc`.
- **Dependencies:** QEMU plugin framework and bsd-user runtime headers.
- **Integration role:** Exposes plugin hooks for bsd-user targets.
- **Risks/study notes:** Thin wrapper; behavior tracks shared plugin include.

## `sources/virtualization-containers/qemu/bsd-user/qemu-bsd.h`
- **Purpose:** Cross-module conversion function declarations for BSD-specific ABI structs.
- **Key symbols/config:** prototypes for rusage/rlimit/waitstatus, IPC (`ipc_perm`, `shmid_ds`, sem/msg conversions), UUID conversion.
- **Dependencies:** BSD system headers + target struct defs.
- **Integration role:** Shared contract between `bsd-proc.c`, `bsd-mem.c`, `bsd-misc.c`, and inline syscall headers.
- **Risks/study notes:** Declaration-level coupling; signature drift here quickly breaks conversion call sites.

## `sources/virtualization-containers/qemu/bsd-user/qemu.h`
- **Purpose:** Central bsd-user internal header: core structs (`TaskState`, `image_info`, `bsd_binprm`), memory-access helpers/macros, subsystem declarations.
- **Key symbols/config:** `lock_user/unlock_user`, `put_user/get_user`, `target_arg64`, `VERIFY_READ/WRITE`, global tunables (`target_*siz`), function prototypes.
- **Dependencies:** CPU/TCG headers, user-mode memory/protection abstractions, syscall/signal target headers.
- **Integration role:** Primary shared API across almost every bsd-user compilation unit.
- **Risks/study notes:** Highly sensitive ABI glue; mistakes in access macros or struct layout assumptions ripple across all syscall handlers.

## `sources/virtualization-containers/qemu/bsd-user/signal-common.h`
- **Purpose:** Public interface/constants for BSD signal emulation internals.
- **Key symbols/config:** `block_signals`, `process_pending_signals`, sigset/siginfo conversion APIs, `QEMU_SI_*` internal si_code tagging.
- **Dependencies:** target signal types and CPU state.
- **Integration role:** Contract between syscall layer and `signal.c`.
- **Risks/study notes:** Internal si_code tagging must stay consistent with `signal.c` swap/unswap logic and guest-visible semantics.

## `sources/virtualization-containers/qemu/bsd-user/signal.c`
- **Purpose:** Full host↔target signal emulation: handler installation, pending queue, frame setup/sigreturn, synchronous fault translation.
- **Key symbols/config:** `sigact_table`, `host_signal_handler`, `queue_signal`, `process_pending_signals`, `do_sigaction`, `do_sigaltstack`, `do_sigreturn`.
- **Dependencies:** host signal/ucontext APIs, QEMU CPU loop exit helpers, gdbstub hooks, tracepoints, target arch signal-frame helpers.
- **Integration role:** Critical runtime safety path connecting host signal delivery to guest signal semantics.
- **Risks/study notes:** Complex concurrency and mask transitions (especially around `SIGSEGV/SIGBUS`, safe-syscall rewind, and forced synchronous signals) require careful stress testing.

## `sources/virtualization-containers/qemu/bsd-user/strace.c`
- **Purpose:** BSD syscall tracing output for user-mode emulation (`-strace` / `QEMU_STRACE`).
- **Key symbols/config:** syscall table include (`freebsd/strace.list`), printers for `execve/ioctl/sysctl/sysarch`, result formatting, signal print helper.
- **Dependencies:** `gemu_log`, user-memory lock helpers, target byte-swap helpers, OS-specific print hooks.
- **Integration role:** Diagnostics/observability path for syscall behavior debugging.
- **Risks/study notes:** Output quality depends on format descriptors and lock success paths; tracing is best-effort and can omit details on memory access failures.

## `sources/virtualization-containers/qemu/bsd-user/syscall_defs.h`
- **Purpose:** Target-side syscall ABI definitions: IPC structs/constants, rlimit/rusage/stat/statfs shapes, socket structs, and safe-syscall helper macros.
- **Key symbols/config:** `struct target_*` definitions, `TARGET_*` constants, `safe_syscallN` macro family, identity bitmask mapping macros.
- **Dependencies:** host syscall headers, `errno_defs.h`, OS syscall wrappers.
- **Integration role:** Structural ABI source of truth for conversion code and syscall wrappers.
- **Risks/study notes:** Large compatibility surface; incorrect field sizing/packing breaks binary ABI silently. Identity bitmask macros assume host==target bit layouts.

## `sources/virtualization-containers/qemu/bsd-user/thunk.c`
- **Purpose:** Generic host/target structure thunking (size/align metadata, recursive conversion/printing, bitmask table translation).
- **Key symbols/config:** `thunk_register_struct`, `thunk_convert`, `thunk_print`, `thunk_type_size/align`, `StructEntry` registry.
- **Dependencies:** `user/thunk.h`, byte-swap helpers, shared logging.
- **Integration role:** Core machinery behind ioctl struct conversion and other ABI-bridged structured arguments.
- **Risks/study notes:** Type-descriptor correctness is critical; malformed descriptors or host/target width assumptions can corrupt arguments across ioctl boundaries.

## `sources/virtualization-containers/qemu/bsd-user/trace-events`
- **Purpose:** Tracepoint schema for bsd-user signal flow.
- **Key symbols/config:** `user_setup_frame`, `user_handle_signal`, `user_host_signal`, `user_queue_signal`, etc.
- **Dependencies:** QEMU tracing generator (`trace/trace-bsd_user.h` output).
- **Integration role:** Enables runtime instrumentation used by `signal.c`.
- **Risks/study notes:** Format strings should be sanity-checked (one appears to have a malformed trailing parenthesis in message text).

## `sources/virtualization-containers/qemu/bsd-user/trace.h`
- **Purpose:** Local include wrapper for generated bsd-user trace header.
- **Key symbols/config:** `#include "trace/trace-bsd_user.h"`.
- **Dependencies:** Trace code generation step.
- **Integration role:** Single include point used by bsd-user C files.
- **Risks/study notes:** Build-time dependency on generated trace header must remain aligned with `trace-events`.

## `sources/virtualization-containers/qemu/bsd-user/uaccess.c`
- **Purpose:** Generic guest memory buffer helpers (`copy_from_user`, `copy_to_user`) and safe guest string-length scan (`target_strlen`).
- **Key symbols/config:** page-by-page lock/scan loop in `target_strlen`, `VERIFY_READ/WRITE`.
- **Dependencies:** `qemu.h` lock/unlock primitives, `qemu_strnlen`.
- **Integration role:** Fundamental utility used by many syscall shims for pointer-safe guest memory access.
- **Risks/study notes:** `target_strlen` hard-stops on wrap/very large spans; behavior is safety-oriented but can reject pathological inputs aggressively.

