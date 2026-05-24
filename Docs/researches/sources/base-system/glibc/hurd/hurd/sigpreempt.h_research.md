# Research: sources/base-system/glibc/hurd/hurd/sigpreempt.h

Source group: `group-002297-80598a87c2c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/hurd/hurd/fd.h`
- **Purpose:** Core Hurd libc descriptor-table API: descriptor cell model, safe port-use macros, error/signal translation for FD RPCs, allocation/close/read-write helpers, and `*at` lookup flag normalization.
- **Important symbols/config:**
  - `struct hurd_fd { struct hurd_port port; int flags; struct hurd_port ctty; }`
  - Global dtable state: `_hurd_dtablesize`, `_hurd_dtable`, `_hurd_dtable_lock`
  - Access macros: `HURD_FD_USE`, `HURD_DPORT_USE`, `HURD_FD_PORT_USE`
  - Error pipeline: `_hurd_fd_error_signal`, `_hurd_fd_error`, `__hurd_dfail`, `__hurd_sockfail`
  - `__hurd_at_flags` maps `AT_SYMLINK_*` to `O_NOLINK`, rejects invalid combos.
- **Dependencies:** `hurd/port.h`, `hurd/signal.h`, Mach error constants, POSIX socket/select/fcntl/signal types.
- **Integration role:** Bridge between POSIX FD syscalls and Mach/Hurd port RPC model; central for open/close/read/write/select/poll and `openat`-style translation.
- **Risks:** Heavy macro-based critical-section/lock flow; misuse can cause race/use-after-close semantics. `expr` inside macros may have side effects. Signal generation (`SIGPIPE`, `SIGLOST`) depends on consistent use of `_hurd_fd_error`.
- **Study notes:** Track lock order (`_hurd_dtable_lock` then per-port lock), and follow reference lifecycle via `_hurd_port_get/_free`. Review where `HURD_FD_PORT_USE_CANCEL` is defined/used.

## `sources/base-system/glibc/hurd/hurd/id.h`
- **Purpose:** Process authorization identity cache (uids/gids/auth token) shared inside libc.
- **Important symbols/config:**
  - `struct hurd_id_data` with `lock`, `valid`, `{gen,aux}` uid/gid vectors, `rid_auth`
  - Global `_hurd_id`; refresh helper `_hurd_check_ids()`.
- **Dependencies:** `hurd/hurd_types.h` (`uid_t/gid_t/auth_t`), `lock-intern.h`, `error_t`.
- **Integration role:** Backend state for identity-sensitive operations (permission checks, effective auth decisions).
- **Risks:** Cached data staleness if `valid` handling or lock discipline is wrong; dynamic arrays imply ownership/lifetime hazards.
- **Study notes:** Inspect `_hurd_check_ids` implementation for refresh trigger, allocator behavior, and lock coverage across `gen` vs `aux`.

## `sources/base-system/glibc/hurd/hurd/ioctl.h`
- **Purpose:** Extensible ioctl dispatch layer (user-registered and libc-internal handlers).
- **Important symbols/config:**
  - `ioctl_handler_t`, `struct ioctl_handler {first_request,last_request,handler,next}`
  - `hurd_register_ioctl_handler(...)`
  - Internal registration macros: `_HURD_HANDLE_IOCTL(S)` using `text_set_element`.
  - `_hurd_lookup_ioctl_handler`, `_hurd_locked_install_cttyid`.
- **Dependencies:** `bits/ioctls.h` (`_IOC_NOTYPE`), Mach ports, linker set infra via `text_set_element`.
- **Integration role:** Lets architecture- or subsystem-specific ioctl requests hook into libc routing without monolithic switch statements.
- **Risks:** Request-range overlap ambiguity; ordering of handler resolution matters. Casting handler signatures in macros can hide type mismatches.
- **Study notes:** Verify lookup precedence between runtime-registered list and linker-set handlers; review synchronization around handler list mutation.

## `sources/base-system/glibc/hurd/hurd/lookup.h`
- **Purpose:** Public/internal APIs for pathname translation and retry logic over Hurd translators/Mach RPC.
- **Important symbols/config:**
  - Lookup/split families: `__hurd_file_name_lookup`, `__hurd_file_name_split`, `__hurd_directory_name_split`
  - Retry engine: `__hurd_file_name_lookup_retry` handling `retry_type`/`retry_name`
  - PATH scanning helpers: `file_name_path_scan`, `hurd_file_name_path_lookup`
  - Callback contracts: `use_init_port`, `get_dtable_port`, custom `lookup`.
- **Dependencies:** `hurd_types` (`file_t`, `retry_type`, `string_t`), Mach ports, `errno/error_t`.
- **Integration role:** Central abstraction for `open`/`*at`/name-based operations across cwd, init ports, and translator-directed retries.
- **Risks:** Complex retry state machine; incorrect ownership of returned ports can leak/deallocate wrongly. Prefix path scanning must preserve first non-`ENOENT` error semantics.
- **Study notes:** Map call chain from syscall wrappers into `__hurd_file_name_lookup_retry`, focusing on retry cases (`FS_RETRY_*`) and port consumption rules.

## `sources/base-system/glibc/hurd/hurd/port.h`
- **Purpose:** Lightweight safe-reference management for shared Mach ports (`struct hurd_port`) using userlink chains.
- **Important symbols/config:**
  - `struct hurd_port { spin_lock_t lock; struct hurd_userlink *users; mach_port_t port; }`
  - Helpers: `_hurd_port_init/get/locked_get/free/set/locked_set/move`
  - Macro wrapper: `HURD_PORT_USE(portcell, expr)`.
- **Dependencies:** Mach (`mach_port_t`, deallocate RPC), `hurd/userlink.h`, spin locks, critical-section macros from signal layer.
- **Integration role:** Foundational primitive reused by FD table, ctty handling, and other mutable port cells to prevent stale-port use and coordinate delayed deallocation.
- **Risks:** Requires strict critical-section and lock discipline; wrong unlink/clear handling can double-deallocate or leak send rights.
- **Study notes:** Pair this with `userlink.h` to understand the “detach chain then last user deallocates” pattern and non-local-exit cleanup behavior.

## `sources/base-system/glibc/hurd/hurd/resource.h`
- **Purpose:** Hurd libc resource-limit and priority conversion declarations.
- **Important symbols/config:**
  - `_hurd_rlimits[RLIM_NLIMITS]`, `_hurd_rlimit_lock`
  - `_hurd_priority_which_map(...)` iterator helper for `getpriority/setpriority`
  - Macros: `MACH_PRIORITY_TO_NICE`, `NICE_TO_MACH_PRIORITY`.
- **Dependencies:** `<sys/resource.h>`, `hurd/process.h` (`procinfo`), mutex/error types.
- **Integration role:** Shared state and helpers for POSIX resource/priority APIs implemented atop proc server.
- **Risks:** Global limit array needs consistent locking; priority mapping constants are policy-sensitive and must stay aligned with kernel scheduler expectations.
- **Study notes:** Confirm where `_hurd_rlimits` is initialized and synchronized with kernel/proc server, and how `_hurd_priority_which_map` handles partial failures.

## `sources/base-system/glibc/hurd/hurd/signal.h`
- **Purpose:** Core Hurd signal subsystem interface: per-thread/process signal state, critical sections, signal thread/message-port model, exception translation, and interruptible RPC behavior.
- **Important symbols/config:**
  - `struct hurd_signal_detail`, `struct hurd_sigstate` (blocked/pending/actions/altstack/preemptors/context/cancel state)
  - Globals: `_hurd_sigstates`, `_hurd_global_sigstate`, `_hurd_msgport_thread`, `_hurd_msgport`, `_hurd_core_limit`
  - Critical-section API/macros: `_hurd_critical_section_lock/unlock`, `HURD_CRITICAL_BEGIN/END`
  - Delivery/translation: `_hurd_raise_signal`, `_hurd_exception2signal`, `_hurd_internal_post_signal`, `_hurd_setup_sighandler`
  - RPC semantics: `_hurd_intr_rpc_mach_msg`, `_hurd_interrupted_rpc_timeout`, `HURD_MSGPORT_RPC`.
- **Dependencies:** Mach thread/port/message APIs, POSIX signal ABI types, Hurd message and sigstate internals.
- **Integration role:** Synchronization and interruption backbone for nearly all libc-on-Hurd operations that can block or receive async faults/signals.
- **Risks:** High concurrency complexity; subtle deadlock/EINTR behavior in critical sections; retry loops around dead msgports can mask lifecycle bugs if misused.
- **Study notes:** Understand invariants around `ss->lock` vs `critical_section_lock`; trace how global vs thread-local action/pending state is selected.

## `sources/base-system/glibc/hurd/hurd/sigpreempt.h`
- **Purpose:** Pre-POSIX signal preemption hooks and safe memory access helpers that trap signal/fault conditions.
- **Important symbols/config:**
  - `struct hurd_signal_preemptor` with signal mask, sigcode range, custom preemptor callback/handler, chaining
  - Registration: `hurd_preempt_signals`, `hurd_unpreempt_signals`
  - Wrapper API: `hurd_catch_signal`
  - Convenience: `hurd_safe_memset`, `hurd_safe_copyin/out`, `hurd_safe_memmove`.
- **Dependencies:** signal types, `error_t`, forward declarations from `signal.h`.
- **Integration role:** Mechanism to intercept selected faults/signals around risky operations (notably memory probing/copying) before normal handler semantics.
- **Risks:** Handler semantics rely on longjmp/restart correctness; wrong preemptor range/mask can steal signals unexpectedly.
- **Study notes:** Review exact interaction with `ss->lock` and ordering of multiple preemptors; check how `SIG_ERR` return is interpreted in implementation.

## `sources/base-system/glibc/hurd/hurd/threadvar.h`
- **Purpose:** Declares signal-thread stack bounds used to identify the dedicated signal thread.
- **Important symbols/config:** `__hurd_sigthread_stack_base`, `__hurd_sigthread_stack_end`.
- **Dependencies:** `tls.h` and libc feature plumbing.
- **Integration role:** Lightweight shared metadata for code paths needing special-case behavior on signal-thread context.
- **Risks:** Mis-set bounds would misidentify thread role and break assumptions in signal internals.
- **Study notes:** Find initialization site (likely signal startup) and consumers that compare stack pointer against these bounds.

## `sources/base-system/glibc/hurd/hurd/userlink.h`
- **Purpose:** Generic dual-linked “active user” tracking primitive for shared resources with non-local-exit safety.
- **Important symbols/config:**
  - `struct hurd_userlink` has per-resource and per-thread link nodes plus cleanup callback/data
  - Ops: `_hurd_userlink_link`, `_hurd_userlink_unlink`, `_hurd_userlink_move`, `_hurd_userlink_clear`
  - TLS-dependent behavior via `__LIBC_NO_TLS()` and `_hurd_self_sigstate()->active_resources`.
- **Dependencies:** `<setjmp.h>`, critical-section assumptions from signal subsystem, optional `hurd/signal.h`.
- **Integration role:** Underpins `hurd_port` reference safety and cleanup across longjmp/cancellation-like unwinding.
- **Risks:** Strong invariant: links must be stack-resident and managed inside critical sections; violating this can corrupt lists or leak/deallocate wrong resources.
- **Study notes:** Study deallocation condition in `_hurd_userlink_unlink` (`!next && !prevp`) and chain detachment semantics in `_hurd_userlink_clear`.

## `sources/base-system/glibc/hurd/hurd/xattr.h`
- **Purpose:** Internal Hurd extended-attribute RPC wrappers.
- **Important symbols/config:** `_hurd_xattr_get/set/remove/list` operating on `io_t port`; honors `XATTR_*` flags from `<sys/xattr.h>`.
- **Dependencies:** Hurd IO port type (`io_t`), xattr flag definitions, `error_t`.
- **Integration role:** Backend for libc `getxattr/setxattr/listxattr/removexattr` functionality on GNU/Hurd filesystems/translators.
- **Risks:** Buffer-size and length negotiation correctness is critical (`size` in/out); translator support variability may produce non-Linux error behaviors.
- **Study notes:** Inspect implementation for two-pass size query patterns, flag validation (`XATTR_CREATE/REPLACE`), and errno mapping consistency.

