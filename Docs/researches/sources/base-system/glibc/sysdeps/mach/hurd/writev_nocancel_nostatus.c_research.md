# Research: sources/base-system/glibc/sysdeps/mach/hurd/writev_nocancel_nostatus.c

Source group: `group-002790-316e2b22e5d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `setrlimit.c`
- **Purpose:** Implements Hurd `setrlimit(2)` as `__setrlimit`, validating input and updating per-process `_hurd_rlimits`.
- **Key symbols/config:** `RLIMIT_NLIMITS`, `_hurd_rlimit_lock`, `_hurd_rlimits`, optional `HAVE_MACH_VM_SET_SIZE_LIMIT` path for `RLIMIT_AS`.
- **Dependencies/integration:** Uses Mach/Hurd RPCs (`__vm_set_size_limit`, `__get_privileged_ports`, `__mach_host_self`) plus `HURD_CRITICAL_BEGIN/END`.
- **Risks/study notes:** Intentionally permissive semantics (“let calls succeed” even if limits mostly unenforced); `EINTR` retry loop; maps `KERN_NO_ACCESS` to `EPERM`; host port deallocation path is subtle.

### `setsid.c`
- **Purpose:** Implements `setsid(2)` with proc-server RPC and controlling-tty cleanup.
- **Key symbols/config:** `_hurd_dtable_lock`, `_hurd_pids_changed_stamp`, `_hurd_locked_install_cttyid`, `_hurd_pgrp`.
- **Dependencies/integration:** `__proc_setsid` via `PROC` port, then waits (`lll_wait`) for signal thread to process ID-change notification.
- **Risks/study notes:** Locking and stamp synchronization are critical to avoid stale `getpgrp()` visibility across threads; retries on `EINTR`.

### `setsockopt.c`
- **Purpose:** Thin Hurd wrapper for `setsockopt(2)`.
- **Key symbols/config:** `HURD_DPORT_USE`, `__socket_setopt`, `__hurd_dfail`.
- **Dependencies/integration:** Bridges fd table to socket RPC endpoint.
- **Risks/study notes:** Minimal logic; error translation relies entirely on shared Hurd fd-failure helpers.

### `setuid.c`
- **Purpose:** Implements `setuid(2)` by constructing a new auth handle and installing it via `__setauth`.
- **Key symbols/config:** `_hurd_id` state (`gen`/`aux` uid sets), `_hurd_check_ids`, `__auth_makeauth`.
- **Dependencies/integration:** AUTH/proc identity model on Hurd (ports, not just kernel creds); critical section + id lock.
- **Risks/study notes:** Code contains explicit `XXX` warning about unprivileged `setuid(0)` implications in one branch; correctness depends on auth server policy and ID set composition.

### `setxattr.c`
- **Purpose:** Implements path-based `setxattr`.
- **Key symbols/config:** `__file_name_lookup`, `_hurd_xattr_set`.
- **Dependencies/integration:** Lookup file port, call xattr helper, deallocate port, return via `__hurd_fail`.
- **Risks/study notes:** Straight-line wrapper; path lookup failure is primary early-exit.

### `shlib-versions`
- **Purpose:** Hurd-specific shared-library ABI version map.
- **Key symbols/config:** `DEFAULT GLIBC_2.2.6`, `libmachuser=1`, `libhurduser=0.3`, `libc=0.3`.
- **Dependencies/integration:** Feeds glibc symbol/version scripts and compatibility selection.
- **Risks/study notes:** Any change impacts ABI compatibility guarantees.

### `shutdown.c`
- **Purpose:** Implements `shutdown(2)` on Hurd sockets.
- **Key symbols/config:** `__socket_shutdown`, maps `MIG_BAD_ID/EOPNOTSUPP -> ENOTSOCK`.
- **Dependencies/integration:** fd-to-port dispatch via `HURD_DPORT_USE`.
- **Risks/study notes:** Explicit protocol-mismatch remapping is important for POSIX-like errno behavior.

### `sigaltstack.c`
- **Purpose:** Implements `sigaltstack(2)` state update per-thread.
- **Key symbols/config:** `struct hurd_sigstate`, `s->sigaltstack`, `SS_DISABLE`, `SS_ONSTACK`.
- **Dependencies/integration:** Uses Hurd signal-state lock (`__spin_lock`).
- **Risks/study notes:** Contains deliberate “fault-before-lock” pattern for pointer validation; rejects disabling active alt stack (`EINVAL`).

### `siglist-compat.h`
- **Purpose:** Defines backward-compatible signal name lists for older glibc symbol versions.
- **Key symbols/config:** `DEFINE_COMPAT_SIGLIST`, `SHLIB_COMPAT`, `_NSIG`.
- **Dependencies/integration:** Tied to shared-lib versioning windows (`GLIBC_2_0..2_1`, `2_1..2_32`).
- **Risks/study notes:** Pure ABI-compat glue; easy to regress legacy binaries if version guards change.

### `sigpending.c`
- **Purpose:** Implements `sigpending(2)` on Hurd.
- **Key symbols/config:** `_hurd_sigstate_pending`, `_hurd_sigstate_lock/unlock`.
- **Dependencies/integration:** Reads current thread signal state and exports pending mask.
- **Risks/study notes:** Null `set` check returns `EINVAL`; function named non-`__` with comment noting potential naming cleanup.

### `sigprocmask.c`
- **Purpose:** Public wrapper for changing blocked-signal mask.
- **Key symbols/config:** `__sigthreadmask(..., clear_pending=0)`.
- **Dependencies/integration:** Delegates to internal per-thread signal-mask engine.
- **Risks/study notes:** Behavior depends on `__sigthreadmask` semantics and `_SIG_CANT_MASK` enforcement there.

### `sigstack.c`
- **Purpose:** Legacy `sigstack` API shim over `sigaltstack`.
- **Key symbols/config:** Converts `struct sigstack` <-> `stack_t`.
- **Dependencies/integration:** Calls `__sigaltstack`.
- **Risks/study notes:** Compatibility wrapper; `ss_size` is forced to `0` (legacy semantics).

### `sigsuspend.c`
- **Purpose:** Implements `sigsuspend(2)` by temporarily replacing mask and waiting on a reply port.
- **Key symbols/config:** `ss->blocked`, `ss->suspended`, `__msg_sig_post`, cancellation guards.
- **Dependencies/integration:** Coordinates with Hurd signal thread via message port and Mach receive.
- **Risks/study notes:** Always returns `EINTR` by design; careful mask restore/post-pending logic avoids lost wakeups.

### `sigthreadmask.c`
- **Purpose:** Core helper for per-thread signal mask updates.
- **Key symbols/config:** `SIG_BLOCK/SIG_UNBLOCK/SIG_SETMASK`, `_SIG_CANT_MASK`, optional `clear_pending`.
- **Dependencies/integration:** Internal signal-state mutation + wake signal thread via `__msg_sig_post`.
- **Risks/study notes:** Asserts non-global sigstate; wrong callers could trigger assertion failures.

### `sigtimedwait.c`
- **Purpose:** Implements `sigtimedwait(2)` with Hurd preemptor mechanism and Mach messaging.
- **Key symbols/config:** `struct hurd_signal_preemptor`, local `setjmp/longjmp` handler pair, timeout to Mach ms.
- **Dependencies/integration:** Hooks into `ss->preemptors`, temporary unblock mask, cancellation-safe wait.
- **Risks/study notes:** Complex control flow; timeout rounding to milliseconds; multiple assertions/abort paths imply strong invariants.

### `sigwait.c`
- **Purpose:** Implements `sigwait(3)` using `__sigtimedwait(set,NULL,NULL)`.
- **Key symbols/config:** Returns `errno` value on failure per `sigwait` contract.
- **Dependencies/integration:** Thin semantic adapter around `sigtimedwait`.
- **Risks/study notes:** Converts negative return to errno integer; special `ret==0` path maps to `EAGAIN`.

### `sigwaitinfo.c`
- **Purpose:** Implements `sigwaitinfo(2)` via `__sigtimedwait(..., timeout=NULL)`.
- **Key symbols/config:** Direct passthrough wrapper.
- **Dependencies/integration:** Reuses timed-wait machinery.
- **Risks/study notes:** No extra validation; all semantics inherited.

### `socket.c`
- **Purpose:** Implements `socket(2)` using domain-specific socket server translators.
- **Key symbols/config:** `sock_to_o_flags`, `_hurd_socket_server(domain,retry)`, `__socket_create`, `_hurd_intern_fd`.
- **Dependencies/integration:** Mach RPC to socket server + fd table integration; supports `O_CLOEXEC`/`O_NONBLOCK`.
- **Risks/study notes:** Explicit retry on dead server ports; protocol mismatch mapped to `EAFNOSUPPORT`; TODO notes around post-`io_set_some_openmodes` error handling.

### `socketpair.c`
- **Purpose:** Implements `socketpair(2)` by creating two sockets and connecting them with `__socket_connect2`.
- **Key symbols/config:** same flag handling as `socket`, plus `fds[2]` output and cleanup paths.
- **Dependencies/integration:** Domain socket server RPCs + fd internment.
- **Risks/study notes:** More complex resource cleanup; TODO comments note missing error-massaging parity with `__socket`.

### `spawn_int_def.h`
- **Purpose:** Hurd internal spawn feature definition header.
- **Key symbols/config:** `__SPAWN_SUPPORT_CLOSEFROM 1`.
- **Dependencies/integration:** Enables close-from file action support in spawn internals.
- **Risks/study notes:** Small but capability-defining macro; impacts accepted file-action tags.

### `spawni.c`
- **Purpose:** Main Hurd `posix_spawn` engine (`__spawni`), implementing forkless spawn via fresh task + exec RPC.
- **Key symbols/config:** `POSIX_SPAWN_*` flags handling, child port/dtable/auth reconstruction, file-actions dispatcher, PATH search, `__file_exec_paths` with fallback `__file_exec`.
- **Dependencies/integration:** Heavy integration with Mach task/proc/auth/file RPCs, Hurd signal state/critical sections, fd table internals, argz packing.
- **Risks/study notes:** High-complexity lifecycle/cleanup code; many ownership transitions for Mach rights; documented behavioral caveat that parent may block doing child-side opens/lookups; multiple compatibility and retry paths (`EINTR`, `MIG_BAD_ID`).

### `stat.c`
- **Purpose:** Implements `stat(2)` via common `fstatat64` path + down-conversion.
- **Key symbols/config:** `__fstatat64_common`, `stat64_conv`.
- **Dependencies/integration:** Shares conversion helper from `statconv.c`.
- **Risks/study notes:** Conversion may overflow and fail with `EOVERFLOW`.

### `stat64.c`
- **Purpose:** Implements `stat64(2)` as direct `__fstatat64(AT_FDCWD,...)`.
- **Key symbols/config:** `hidden_def(__stat64)`, `weak_alias`.
- **Dependencies/integration:** Delegates to generic fstatat64 backend.
- **Risks/study notes:** Minimal wrapper.

### `statconv.c`
- **Purpose:** Converts `struct stat64` to `struct stat`.
- **Key symbols/config:** Fast-path memcpy when layouts match; field-by-field copy otherwise; overflow checks on `st_ino/st_size/st_blocks`.
- **Dependencies/integration:** Included into `stat.c`.
- **Risks/study notes:** Correct overflow detection is ABI-critical on mixed-width builds.

### `statfs.c`
- **Purpose:** Implements `statfs(2)` via `statfs64` + converter.
- **Key symbols/config:** `statfs64_conv`.
- **Dependencies/integration:** Shared conversion model with `stat/stat64`.
- **Risks/study notes:** Same down-conversion overflow concerns.

### `statfs64.c`
- **Purpose:** Implements `statfs64(2)` by looking up file port and calling `__file_statfs`.
- **Key symbols/config:** `__file_name_lookup`, `__file_statfs`.
- **Dependencies/integration:** Translator RPC boundary for filesystem stats.
- **Risks/study notes:** Straight-line wrapper with correct port deallocation.

### `statfsconv.c`
- **Purpose:** Converts `struct statfs64` to `struct statfs`.
- **Key symbols/config:** `DO()` macro copies each member and checks truncation, returns `EOVERFLOW` on mismatch.
- **Dependencies/integration:** Used by `statfs.c`.
- **Risks/study notes:** Macro-based repetitive copy reduces omission risk but conversion list must track struct evolution.

### `statvfs.c`
- **Purpose:** Implements `statvfs` by type-punning to `statfs`.
- **Key symbols/config:** Assumes `struct statvfs` == `struct statfs`.
- **Dependencies/integration:** Delegates to `__statfs`.
- **Risks/study notes:** Depends on Hurd ABI identity of structs; brittle if layouts diverge.

### `statvfs64.c`
- **Purpose:** Implements `statvfs64` through `statfs64`.
- **Key symbols/config:** Assumes `struct statvfs64` == `struct statfs64`.
- **Dependencies/integration:** Delegates to `__statfs64`.
- **Risks/study notes:** Same ABI-layout coupling as `statvfs.c`.

### `symlink.c`
- **Purpose:** `symlink` wrapper to `__symlinkat(..., AT_FDCWD, ...)`.
- **Key symbols/config:** Minimal alias wrapper.
- **Dependencies/integration:** Centralizes real logic in `symlinkat.c`.
- **Risks/study notes:** None beyond delegated implementation.

### `symlinkat.c`
- **Purpose:** Implements symlink creation by making a node and setting translator payload.
- **Key symbols/config:** `_HURD_SYMLINK` payload format `"/hurd/symlink\0target\0"`, `__dir_mkfile`, `__file_set_translator`, `__dir_link`.
- **Dependencies/integration:** Hurd translator-based symlink semantics (not inode flag only).
- **Risks/study notes:** Two-step create+link flow; careful cleanup of `dir`/`node` rights; rejects empty final path component with `EEXIST`.

### `sync.c`
- **Purpose:** Implements global `sync()` via current-root `__file_syncfs`.
- **Key symbols/config:** Calls `__file_syncfs(port,0,1)`.
- **Dependencies/integration:** Uses `CRDIR` port.
- **Risks/study notes:** Explicitly asynchronous (“we don’t wait”), so semantics are weaker than strict synchronous interpretation.

### `syncfs.c`
- **Purpose:** Implements `syncfs(fd)` for one filesystem.
- **Key symbols/config:** `HURD_DPORT_USE(fd, __file_syncfs(port,1,0))`.
- **Dependencies/integration:** fd-scoped translator RPC.
- **Risks/study notes:** Error path through `__hurd_dfail`.

### `sysconf.c`
- **Purpose:** Hurd overlay for `sysconf`, setting `SYMLOOP_MAX` from `MIN_ELOOP_THRESHOLD`.
- **Key symbols/config:** Includes generic `sysdeps/posix/sysconf.c` after macro override.
- **Dependencies/integration:** Build-time composition pattern for platform specialization.
- **Risks/study notes:** Macro value affects runtime-reported limits and pathname loop behavior expectations.

### `sysdep-cancel.h`
- **Purpose:** Hurd cancellation macros used around blocking syscalls/RPCs.
- **Key symbols/config:** weak refs to `__pthread_enable_asynccancel`/`disable`, `LIBC_CANCEL_ASYNC`, `LIBC_CANCEL_RESET`, `SINGLE_THREAD_P=0`.
- **Dependencies/integration:** Shared by wait/write/signal waits etc.
- **Risks/study notes:** Assumes multithreaded environment always; if pthread cancel hooks absent, macros degrade to no-op safely.

### `telldir.c`
- **Purpose:** Implements `telldir` by returning internal stream pointer index.
- **Key symbols/config:** `dirp->__entry_ptr`.
- **Dependencies/integration:** Relies on `dirstream.h` internal layout.
- **Risks/study notes:** Non-opaque dependency on DIR internals; portability constrained to glibc internals.

### `times.c`
- **Purpose:** Implements `times(2)` using Mach task info and optional proc child-rusage RPC.
- **Key symbols/config:** `TASK_BASIC_INFO`, `TASK_THREAD_TIMES_INFO`, optional `HAVE_HURD_PROC_GETCHILDREN_RUSAGE`.
- **Dependencies/integration:** Task/host Mach calls plus proc server.
- **Risks/study notes:** Computes in microseconds (comment says CLK_TCKths, but conversion here is microsecond-based); child times zeroed when proc extension unavailable.

### `tls.h`
- **Purpose:** Hurd TLS/TCB helper macros and sizing definitions.
- **Key symbols/config:** `TLS_INIT_TCB_SIZE`, `TLS_TCB_SIZE`, `INSTALL_DTV`, `GET_DTV`.
- **Dependencies/integration:** Used by runtime/loader thread-local initialization.
- **Risks/study notes:** `TLS_TCB_SIZE` marked `/* XXX */` (placeholder-like); ABI-sensitive.

### `tmpfile.c`
- **Purpose:** Implements `tmpfile()` by creating an unnamed file in temp dir and fdopening it.
- **Key symbols/config:** `TMPDIR`/`P_tmpdir`, `__dir_mkfile`, `_hurd_intern_fd`, `_IO_fdopen`, versioned symbol `GLIBC_2_1`.
- **Dependencies/integration:** Uses unnamed-node semantics; stream closes final reference and file disappears.
- **Risks/study notes:** Depends on directory accessibility and translator semantics; correct fd cleanup on `fdopen` failure is handled.

### `tmpfile64.c`
- **Purpose:** Documentation stub; `tmpfile64` alias is defined in `tmpfile.c`.
- **Key symbols/config:** No code.
- **Dependencies/integration:** Keeps source layout for 64-bit API naming.
- **Risks/study notes:** None.

### `truncate.c`
- **Purpose:** Implements `truncate(path,len)` via writable file lookup and `__file_set_size`.
- **Key symbols/config:** `O_WRITE`, `__file_name_lookup`, `__file_set_size`.
- **Dependencies/integration:** File translator size-change RPC.
- **Risks/study notes:** Standard wrapper; ensures port deallocation on both success/fail.

### `truncate64.c`
- **Purpose:** 64-bit length variant of `truncate`.
- **Key symbols/config:** `off64_t`.
- **Dependencies/integration:** Same RPC path as `truncate.c`.
- **Risks/study notes:** Duplicate logic; low risk.

### `ttyname.c`
- **Purpose:** Implements `ttyname(fd)` by querying terminal nodename.
- **Key symbols/config:** `__term_get_nodename`, static `string_t nodename`.
- **Dependencies/integration:** Terminal translator RPC via fd port.
- **Risks/study notes:** Static storage means non-thread-safe returned buffer semantics; maps protocol mismatch to `ENOTTY`.

### `ttyname_r.c`
- **Purpose:** Reentrant `ttyname_r`.
- **Key symbols/config:** local `nodename`, length check -> `ERANGE`.
- **Dependencies/integration:** Same terminal RPC as `ttyname`.
- **Risks/study notes:** Returns errno value directly (POSIX style for `_r`); still depends on translator support for nodename RPC.

### `umask.c`
- **Purpose:** Implements `umask` as process-global `_hurd_umask` update.
- **Key symbols/config:** masks with `0777`.
- **Dependencies/integration:** Used by creation wrappers (e.g., symlink/tmpfile paths that apply `_hurd_umask`).
- **Risks/study notes:** No locking shown; assumes acceptable race model for process-global umask on Hurd/glibc internals.

### `uname.c`
- **Purpose:** Implements `uname(2)` using proc server plus `gethostname` fill-in.
- **Key symbols/config:** `__proc_uname`, fallback handling for `ENAMETOOLONG` on `nodename`.
- **Dependencies/integration:** Combines proc-sourced fields with local hostname data.
- **Risks/study notes:** Preserves prior `errno` around hostname call; only ignores truncation error.

### `unlink.c`
- **Purpose:** `unlink` wrapper to `unlinkat(AT_FDCWD, ...)`.
- **Key symbols/config:** direct delegation.
- **Dependencies/integration:** Core behavior in `unlinkat.c`.
- **Risks/study notes:** None beyond delegation.

### `unlinkat.c`
- **Purpose:** Implements `unlinkat`/`rmdirat` behavior for relative paths.
- **Key symbols/config:** validates only `AT_REMOVEDIR`; `__directory_name_split_at`; calls `__dir_unlink` or `__dir_rmdir`.
- **Dependencies/integration:** Directory translator operations.
- **Risks/study notes:** Invalid flags -> `EINVAL`; correct dir port cleanup.

### `utime-helper.c`
- **Purpose:** Shared validation/conversion helpers for `utimes`/`utimens*` operations with old/new RPC fallback.
- **Key symbols/config:** `check_tval`, `check_tspec`, `UTIME_NOW/UTIME_OMIT`, `hurd_futimes`, `hurd_futimens`.
- **Dependencies/integration:** Tries `__file_utimens`; falls back to `__file_utimes` on `MIG_BAD_ID/EOPNOTSUPP`.
- **Risks/study notes:** Conversion correctness (nsec/usec bounds and special sentinel mappings `-1/-2`) is critical for semantic parity.

### `utimensat.c`
- **Purpose:** Implements `utimensat`.
- **Key symbols/config:** `__file_name_lookup_at` for path case, `HURD_DPORT_USE` for fd case, uses `hurd_futimens`.
- **Dependencies/integration:** Reuses helper conversion/fallback logic.
- **Risks/study notes:** `file==NULL` means operate on `fd`; all errors normalized through `__hurd_fail`.

### `utimes.c`
- **Purpose:** Implements `utimes` via `__futimesat(AT_FDCWD, ...)`.
- **Key symbols/config:** simple wrapper.
- **Dependencies/integration:** Path routed to common futimesat backend.
- **Risks/study notes:** Minimal; helper include present for related build context.

### `wait4.c`
- **Purpose:** Cancelable `wait4` implementation using proc RPC.
- **Key symbols/config:** `LIBC_CANCEL_ASYNC/RESET`, `__proc_wait`, `EAGAIN` -> return `0` when `WNOHANG`.
- **Dependencies/integration:** Process server wait semantics adapted to POSIX return contract.
- **Risks/study notes:** Correctly handles RPC/API semantic mismatch for no-status-yet case.

### `wait4_nocancel.c`
- **Purpose:** Non-cancelable companion to `wait4`.
- **Key symbols/config:** same status mapping logic without cancel wrappers.
- **Dependencies/integration:** Used in contexts where cancellation points are forbidden.
- **Risks/study notes:** Must stay behaviorally aligned with cancelable variant.

### `waitid.c`
- **Purpose:** Implements `waitid` with `idtype` translation, proc wait RPC, and `siginfo_t` population.
- **Key symbols/config:** supports `__proc_waitid` when interface version allows, fallback to `__proc_wait`; decodes `WIF*`.
- **Dependencies/integration:** Proc server + cancellation + compatibility macro `HURD_INTERFACE_VERSION`.
- **Risks/study notes:** Handles `WNOHANG` TC1 requirement by zeroing `si_signo/si_code`; strict input validation for `P_PID/P_PGID/P_ALL`.

### `write.c`
- **Purpose:** Cancelable `write` wrapper over nocancel primitive.
- **Key symbols/config:** `__libc_write`, `LIBC_CANCEL_ASYNC/RESET`, aliases to `write`/`__write`.
- **Dependencies/integration:** Cancellation behavior centralized here.
- **Risks/study notes:** Must preserve exact errno/return from nocancel path.

### `write_nocancel.c`
- **Purpose:** Core non-cancelable write implementation.
- **Key symbols/config:** `HURD_FD_USE`, `_hurd_fd_write`, updates `nbytes` by reference.
- **Dependencies/integration:** fd abstraction to translator write RPC.
- **Risks/study notes:** Partial-write semantics depend on `_hurd_fd_write` behavior and returned `nbytes` mutation.

### `writev_nocancel_nostatus.c`
- **Purpose:** Fire-and-forget nocancel `writev` variant that preserves caller’s `errno`.
- **Key symbols/config:** saves/restores `errno` around `__writev_nocancel`.
- **Dependencies/integration:** Used where best-effort output should not clobber error state (e.g., diagnostics paths).
- **Risks/study notes:** Intentionally discards write status/errors.

### `xmknod.c`
- **Purpose:** Legacy-versioned `__xmknod` compatibility wrapper.
- **Key symbols/config:** `SHLIB_COMPAT(...GLIBC_2_0..2_33)`, validates `vers == _MKNOD_VER`.
- **Dependencies/integration:** Delegates to `__mknodat(AT_FDCWD,...)`.
- **Risks/study notes:** ABI-compat only; wrong version yields `EINVAL`.

### `xmknodat.c`
- **Purpose:** Legacy-versioned `__xmknodat` compatibility wrapper for dirfd-relative device creation.
- **Key symbols/config:** `SHLIB_COMPAT(...GLIBC_2_4..2_33)`, `_MKNOD_VER` check.
- **Dependencies/integration:** Delegates to modern `__mknodat`.
- **Risks/study notes:** Same compatibility/version-gate concerns.

### `xstat.c`
- **Purpose:** Legacy `__xstat` ABI entrypoint.
- **Key symbols/config:** `LIB_COMPAT(...GLIBC_2_0..2_33)`, `_STAT_VER` validation.
- **Dependencies/integration:** Calls `__stat`.
- **Risks/study notes:** Compatibility shim; strict version check prevents mis-sized struct usage.

### `xstat64.c`
- **Purpose:** Legacy `__xstat64` ABI entrypoint.
- **Key symbols/config:** `LIB_COMPAT(...GLIBC_2_1..2_33)`, `_STAT_VER` check, `__fstatat64_common`.
- **Dependencies/integration:** Path-based stat64 compatibility layer.
- **Risks/study notes:** Same versioning/ABI guard role as `xstat.c`; no extra logic beyond delegation.

