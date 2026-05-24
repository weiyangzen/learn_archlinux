# Research: sources/virtualization-containers/qemu/linux-user/syscall.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/linux-user/syscall.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/linux-user/syscall.c/chunk-6366c69f541b-00001-of-00002_research.md` |
| 2 | 262144-471896 | `Docs/researches/chunks/sources/virtualization-containers/qemu/linux-user/syscall.c/chunk-6366c69f541b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6366c69f541b-00001-of-00002`

## CHUNK: `sources/virtualization-containers/qemu/linux-user/syscall.c` (bytes 0–262144)

### Purpose
This chunk is the core of QEMU linux-user syscall emulation: it translates guest Linux ABI/syscalls to host syscalls, including argument marshalling, structure/endianness conversion, signal-safe syscall paths, and target errno semantics.

### Important symbols and configuration
- Syscall wrapper generators: `_syscall0..6`, `safe_syscall0..6`, plus wrappers like `safe_sendmsg`, `safe_ppoll`, `sys_futex`, `sys_prlimit64`.
- Error translation: `host_to_target_errno()`, `target_to_host_errno()`, `get_errno()`, `target_strerror()`.
- ABI compatibility helpers: `copy_struct_from_user()`, many `target_to_host_*` / `host_to_target_*` converters for `timespec`, `timeval`, `rusage`, `rlimit`, `sockaddr`, `cmsg`, `flock`, IPC structs, etc.
- Clone/fork policy macros: `CLONE_THREAD_FLAGS`, `CLONE_OPTIONAL_*`, `CLONE_INVALID_*`; implementation in `do_fork()`.
- Socket path: `do_socket`, `do_bind`, `do_connect`, `do_sendrecvmsg(_locked)`, `do_sendrecvmmsg`, `do_setsockopt`, `do_getsockopt`, `do_socketcall`.
- Poll/select path: `do_select`, `do_pselect6`, `do_ppoll` with fdset copying and time32/time64 handling.
- IPC path: `do_ipc`, `do_semctl`, `do_semtimedop`, `do_msgctl`, `do_msgsnd`, `do_msgrcv`, `do_shmctl`.
- Ioctl framework: `ioctl_entries[]` from `ioctls.h`, dispatcher `do_ioctl()`, plus many special handlers (`do_ioctl_dm`, `_blkpg`, `_ifconf`, `_usbdevfs_*`, `_drm*`, `_SIOCGSTAMP*`, `_TUNSETTXFILTER`).
- TTY termios translation tables: `iflag_tbl`, `oflag_tbl`, `cflag_tbl`, `lflag_tbl`, and converters for `termios`/`termios2`.
- Memory mapping and brk: `do_mmap()`, `do_brk()`, `target_set_brk()`.
- Arch-specific branches: x86 LDT/TLS (`do_modify_ldt`, `do_set_thread_area`), `do_arch_prctl`, MIPS `do_sysmips`, AArch64 shadow stack mapping.

### Dependencies and cross-file coupling
- Heavy coupling to linux-user internals: `qemu.h`, `user-internals.h`, `user/safe-syscall.h`, `user/signal.h`, `fd-trans.h`, `user-mmap.h`, `special-errno.h`, `signal-common.h`.
- Data-driven thunk/ABI conversion depends on `syscall_types.h`, `ioctls.h`, `errnos.c.inc`, and target ABI macros/types from `target_*` headers.
- Uses glib (`g_*` alloc/hash), QEMU locking (`mmap_lock`, clone mutex), and per-CPU/task state APIs (`env_cpu`, `get_task_state`, `cpu_clone_regs_*`, `cpu_loop`).

### Integration role
This file is the translation boundary between guest userspace and host kernel for linux-user mode. It enforces ABI correctness, syscall restart behavior, and host capability gating, while feeding into QEMU CPU/task/signal/memory subsystems.

### Risks and correctness hotspots
- Extremely high complexity and wide syscall surface; regressions can be subtle and architecture-specific.
- Endianness/size pitfalls across 32/64-bit and cross-endian guests (`tswap*`, packed structs, time64 transitions).
- `alloca` use with guest-controlled lengths in several paths increases stack-pressure risk.
- Partial/unsupported ioctl/cmsg/setsockopt branches log `LOG_UNIMP` and may fail with protocol-specific behavior gaps.
- Concurrency-sensitive clone/thread startup (`clone_lock`, signal masking, parent/child tid writes) is delicate.
- FD translation hooks (`fd_trans_*`) can mutate payloads; easy place for silent data-format bugs.

### Study notes
- Read this file by subsystem slices: `errno+copy helpers` → `poll/select` → `socket` → `ipc` → `ioctl` → `process/clone` → `fcntl/prctl/mmap`.
- Track every guest pointer path through `lock_user`/`unlock_user` and conversion helpers; that is where most ABI bugs emerge.
- For behavior questions, compare the paired converters and syscall wrappers together (input and output path).
- This chunk ends mid-function (`host_to_target_statx`), so syscall dispatch and later helpers are incomplete in this partial view.

### Chunk 2: `chunk-6366c69f541b-00002-of-00002`

### `sources/virtualization-containers/qemu/linux-user/syscall.c` (Chunk `...00002-of-00002`)

**Purpose**
- Implements the core Linux-user syscall translation/dispatch path for QEMU (target ABI guest -> host kernel syscalls), plus several syscall-specific emulation helpers.
- This chunk is dominated by `do_syscall1()` (large `switch` over `TARGET_NR_*`) and wrappers around tracing/filtering (`do_syscall`).

**Important symbols and configuration**
- Dispatch core: `do_syscall1`, `do_syscall`, `sys_dispatch`, `send_through_syscall_filters`, `record_syscall_start`, `record_syscall_return`.
- ABI translation helpers used everywhere: `lock_user*`, `unlock_user*`, `get_user_*`, `put_user_*`, `tswap*`, `target_to_host_*`, `host_to_target_*`, `get_errno`, `is_error`.
- Safe syscall wrappers used for signal-safe behavior: `safe_*` variants (`safe_execve`, `safe_read`, `safe_rt_sigtimedwait`, etc.).
- Conditional feature gates/macros heavily shape behavior: `TARGET_NR_*`, `__NR_*`, `CONFIG_*` (e.g. `CONFIG_OPEN_BY_HANDLE`, `CONFIG_ATTR`, `CONFIG_TIMERFD`, `CONFIG_SETNS`), arch-specific blocks (`TARGET_ALPHA`, `TARGET_MIPS`, `TARGET_AARCH64`, etc.).
- `/proc` emulation path: `maybe_do_fake_open`, `open_self_maps`, `open_self_smaps`, `open_self_stat`, `open_self_auxv`, `open_self_cmdline`, `is_proc_myself`.
- Futex and time64 handling: `do_futex`, `do_safe_futex`, `do_sys_futex` with host-bitness and `__NR_futex_time64` decisions.
- RISC-V probe support: constants for hwprobe keys and `do_riscv_hwprobe` / `risc_hwprobe_fill_pairs`.
- FD translation hooks: `fd_trans_register`, `fd_trans_unregister`, `fd_trans_dup`, data translators for `read`/`write`.

**Dependencies and integration role**
- Sits at the boundary between emulated CPU/task state (`CPUArchState`, `CPUState`, `TaskState`) and host syscalls.
- Integrates with:
  - signal delivery/restart logic (`block_signals`, `do_sigaction`, `safe_rt_sigsuspend`, `queue_signal`),
  - memory/address translation (`g2h`, `h2g`, `cpu_untagged_addr`, `path()`),
  - plugin/GDB observability (`qemu_plugin_vcpu_syscall*`, `gdb_syscall_entry/return`),
  - per-fd data format adapters (inotify/signalfd/eventfd/timerfd translation tables),
  - procfs emulation and diagnostic dumping (`target_exception_dump`, `open_self_maps`).

**Notable behaviors/quirks in this chunk**
- Some semantics are intentionally approximated:
  - robust futex APIs (`set/get_robust_list`) return `-ENOSYS` intentionally.
  - memory-related `setrlimit` resources may be reported success without applying host limits.
- `/proc/self/exe` and selected `/proc/self/*` files are synthesized and can bypass normal host path resolution.
- `openat2` handling includes explicit resolve-flag behavior for magic links/symlinks and absolute-path rules.
- Extensive ABI compatibility branches for old/new structs (`stat`, `stat64`, `statx`, `fcntl64`, 32-bit pair args, time64).

**Risks and maintenance concerns**
- Very high complexity and regression surface due to giant monolithic switch and many arch/feature ifdefs.
- Subtle correctness risk from host/target ABI mismatches (endianness, struct packing, 32/64-bit time and offsets).
- Security/safety-sensitive path translation is spread across many cases; easy to miss `path()`/`lock_user` rules in new syscall additions.
- Several code comments indicate known limitations (futex atomicity assumptions, mount-data locking FIXME, softmmu caveats).
- Error-path consistency is critical: many branches must preserve `-TARGET_*` errno and balanced lock/unlock.

**Study notes**
- Read flow in this order: `do_syscall` -> plugin/strace/filter path -> `do_syscall1`.
- Group syscall cases by pattern when studying:
  - pure passthrough,
  - structure marshaling (stat/time/sched/sig),
  - fd translation aware,
  - synthetic/emulated (`/proc`, uname tweaks, unsupported stubs).
- For changes, verify three invariants per case:
  - guest memory access safety (`lock_user`/`unlock_user` symmetry),
  - endian/width conversion correctness,
  - target errno contract (`-TARGET_*`, `get_errno`, no raw host `errno` leaks).
