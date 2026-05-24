# Research: sources/base-system/systemd/src/libsystemd/sd-daemon/sd-daemon.c

Source group: `group-008698-bcf627a3d16d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-daemon/sd-daemon.c`

### Purpose
Implements the client-side `sd-daemon` API used by services to interact with systemd runtime protocols: socket activation intake, readiness/status notification, watchdog negotiation, basic boot detection, and pidfd identity checks.

### Important Symbols / Configuration
- `sd_listen_fds()`: Reads `LISTEN_PID`, optional `LISTEN_PIDFDID`, `LISTEN_FDS`; validates ownership; sets `FD_CLOEXEC` on passed descriptors; optionally unsets env.
- `sd_listen_fds_with_names()`: Adds `LISTEN_FDNAMES` parsing (`:` split) and returns aligned fd-name vector (or `"unknown"` fill).
- Descriptor type validators:
  - `sd_is_fifo()`, `sd_is_special()`
  - `sd_is_socket()`, `sd_is_socket_inet()`, `sd_is_socket_sockaddr()`, `sd_is_socket_unix()`
  - `sd_is_mq()`
- Notify path:
  - Core: `pid_notify_with_fds_internal()`
  - Public wrappers: `sd_notify*`, `sd_pid_notify*`, `sd_pid_notify_barrier()`, formatted variants, fd-carrying variants.
- `sd_pid_notify_barrier()`: Sends `BARRIER=1` with pipe fd and waits for HUP/timeout for synchronization.
- `sd_pidfd_get_inode_id()`: Validates pidfd-on-pidfs and returns inode id via internal helper.
- `sd_booted()`: Checks `/run/systemd/system/` existence.
- `sd_watchdog_enabled()`: Reads `WATCHDOG_USEC` and optional `WATCHDOG_PID`, validates applicability and timestamp.
- Environment unsetting helpers:
  - `unsetenv_listen()`, `unsetenv_notify()`, `unsetenv_watchdog()`.
- Constants:
  - `SNDBUF_SIZE = 8 MiB` for notification socket send buffer growth.

### Dependencies
- POSIX/Linux syscalls and socket APIs: `fstat`, `stat`, `getsockopt`, `getsockname`, `sendmsg`, `connect`, `shutdown`, `recv`, `mq_getattr`, `pipe2`, etc.
- Linux-specific facilities: `AF_VSOCK`, pidfd/pidfs (`PID_FS_MAGIC`), `SCM_CREDENTIALS`, `SCM_RIGHTS`.
- Internal systemd utility layers:
  - Parsing/safety: `parse_pid`, `safe_atoi`, `safe_atou64`, timestamp helpers.
  - FD/socket helpers: `fd_cloexec`, `fd_wait_for_event`, `socket_address_parse_*`, `sockaddr_port`.
  - Path/stat helpers: `path_join`, `path_is_absolute`, `stat_inode_same`.
  - Logging/error normalization: `log_debug_errno`, `RET_NERRNO`, synthetic errno helpers.
  - iovec/string utilities for partial send handling and debug escaping.

### Integration Role
- This file is the core compatibility surface for daemon processes linked with `libsystemd` to consume service manager contracts.
- It bridges environment-variable contracts (`LISTEN_*`, `NOTIFY_SOCKET`, `WATCHDOG_*`) to robust syscall-level behavior.
- Supports both classic AF_UNIX notifications and VSOCK transport variants, including fallback socket types and end-of-message semantics.

### Risks / Edge Cases
- Env-derived trust boundary:
  - Strong PID + optional pidfd inode checks mitigate cross-process env leakage/misdelivery.
- Notification transport complexity:
  - VSOCK fallback logic and stream/seqpacket partial-send loops are correctness-critical.
  - For non-stream sockets, short send is treated as error; stream path strips control data after first chunk.
- Credential sending:
  - Tries requested/fake ucred first, then retries with local creds if rejected; behavior may vary by receiver policy.
- Name/fd cardinality:
  - `LISTEN_FDNAMES` mismatch with `LISTEN_FDS` returns `-EINVAL`.
- Strict address checks:
  - `NOTIFY_SOCKET` VSOCK without concrete CID is rejected.
- Potential timeout path:
  - Barrier wait returns `-ETIMEDOUT`; callers must handle sync failure.
- `sd_booted()` heuristic:
  - Directory existence test is intentional but not a full manager liveness check.

### Study Notes
- The file is mostly a hardened adapter around ABI/environment contracts rather than business logic.
- Return convention is mixed boolean-like (`0/1`) and negative errno; callers must not treat all positive values uniformly (`sd_listen_fds` returns count).
- Good focus areas for deeper reading:
  - `socket_address_parse_unix/vsock` behavior and accepted textual formats.
  - `pidfd_check_pidfs()` caching semantics and pidfs availability assumptions.
  - How systemd manager consumes `SCM_CREDENTIALS`/`SCM_RIGHTS` on the receiving side.

