# Research: sources/gaming/wine/dlls/ntdll/unix/syscall.c

Source group: `group-019262-c846bfa171dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntdll/unix/socket.c`

- **Purpose:** Implements Wine’s Unix-side socket backend for NTDLL/AFD socket I/O and socket-related ioctls, translating Windows/Winsock behavior to Unix `socket`/`recvmsg`/`sendmsg`/`getsockopt`/`setsockopt`.
- **Important symbols/configuration:**
  - Address translation: `sockaddr_to_unix()`, `sockaddr_from_unix()`, `union unix_sockaddr`.
  - Error mapping: `sock_errno_to_status()`.
  - Async I/O state: `async_recv_ioctl`, `async_send_ioctl`, `async_transmit_ioctl`; callbacks `async_recv_proc()`, `async_send_proc()`, `async_transmit_proc()`.
  - Ancillary/control conversion: `convert_control_headers()`, `fill_control_message()`, WOW64 path `wow64_translate_control()`.
  - ICMP-over-dgram fixups: `is_icmp_over_dgram()`, `fixup_icmp_over_dgram()`, `fixup_icmpv6_over_dgram()`, checksum helpers.
  - Main dispatch: `sock_ioctl()` handling many `IOCTL_AFD_*` and `IOCTL_AFD_WINE_*`.
  - Heavy `#ifdef` platform feature gates (`IP_PKTINFO`, `IPV6_*`, `HAS_IPX`, `HAS_IRDA`, Linux-specific behavior).
- **Dependencies:**
  - Unix networking headers and ioctls.
  - Wine server RPC macros (`SERVER_START_REQ`, `wine_server_call`, fd handoff).
  - Wine internal async/file helpers from `unix_private.h`.
  - Winsock/AFD ABI headers (`wine/afd.h`, `winsock2.h`, `mswsock.h`, etc.).
- **Integration role:** Core compatibility layer between higher-level `ws2_32`/AFD requests and host OS socket APIs; enforces Windows-like semantics (status codes, OOB behavior, partial-send handling, ancillary data shape).
- **Risks/edge cases:**
  - Fixed control buffer sizes (`512`) can truncate ancillary data.
  - Many `FIXME`/`WARN` branches indicate partial or platform-dependent behavior.
  - Complex partial-send queueing path (`sock_send`) can be correctness-sensitive.
  - ICMP fixups rely on server-side ID tracking; errors degrade behavior silently to warnings.
  - Unsupported/ignored flags (e.g., some `MSG_WAITALL` paths) may diverge from Windows apps’ expectations.
- **Study notes:**
  - Trace `sock_ioctl()` cases first; it is the behavioral map.
  - Then follow recv/send flow (`sock_ioctl_recv`/`sock_ioctl_send` → `sock_recv`/`sock_send` → `try_recv`/`try_send`).
  - Review server request counterparts (`recv_socket`, `send_socket`, `socket_get_events`, ICMP requests) for end-to-end semantics.

---

## `sources/gaming/wine/dlls/ntdll/unix/sync.c`

- **Purpose:** Implements a large part of NTDLL synchronization/object/time syscalls on Unix, mixing direct in-process fast paths and Wine server fallbacks.
- **Important symbols/configuration:**
  - Object attribute marshaling/validation: `alloc_object_attributes()`, `validate_open_object_attributes()`.
  - In-process sync cache: `struct inproc_sync`, `get_inproc_sync()`, `cache_inproc_sync()`, `release_inproc_sync()`, `close_inproc_sync()`.
  - Linux ntsync backend wrappers: `linux_*_obj()` and `linux_wait_objs()` under `NTSYNC_IOC_EVENT_READ`; otherwise `STATUS_NOT_IMPLEMENTED`.
  - Wait paths: `NtWaitForSingleObject`, `NtWaitForMultipleObjects`, `NtSignalAndWaitForSingleObject`, with optional `inproc_wait()` fast path.
  - Alert-by-thread-id mechanism: futex/kqueue/event-based `NtAlertThreadByThreadId()` and `NtWaitForAlertByThreadId()`.
  - Broad syscall surface: events, semaphores, mutants, timers, keyed events, IO completion, jobs, directories/symlinks, atoms, debug objects, plus multiple LPC/transaction stubs.
- **Dependencies:**
  - Wine server protocol for object operations and waits.
  - Platform primitives: futex (`__linux__`), Apple ulock/os_sync, kqueue, `clock_gettime`, `sched_yield`.
  - Windows type/ABI headers (`winternl.h`, `wdm.h`, etc.).
- **Integration role:** This is a foundational NTDLL Unix implementation layer; almost every user-mode wait/signaling/object API funnels through here before kernel/server interaction.
- **Risks/edge cases:**
  - Behavior differs by platform capability (ntsync present vs fallback), so timing/ordering semantics can vary.
  - Inproc cache correctness depends on lock-free refcount protocol and handle-reuse handling.
  - Several APIs are stubs or semi-stubs (`STATUS_NOT_IMPLEMENTED` or permissive returns), which can mask missing behavior.
  - Timeout conversions (relative/absolute, realtime/monotonic, 100ns units) are subtle and easy to regress.
- **Study notes:**
  - Read in layers: attribute marshaling → inproc cache/refcount model → wait/signal fast paths → server fallback paths.
  - For regressions, diff by feature macro (`NTSYNC_IOC_EVENT_READ`, `USE_FUTEX`, `HAVE_KQUEUE`).
  - Audit `FIXME` sites to identify unsupported Windows semantics that may affect apps.

---

## `sources/gaming/wine/dlls/ntdll/unix/syscall.c`

- **Purpose:** Defines syscall entry plumbing in NTDLL: syscall table registration, per-arch ABI wrappers for problematic compilers/platforms, stub generation, and syscall tracing.
- **Important symbols/configuration:**
  - ABI wrapper machinery: `WRAP_FUNC` + `ARG*` macros for clang x86_64 and macOS arm64 parameter-extension/stack-packing quirks.
  - Stub trap path: `stub_syscall()` + `SYSCALL_STUB(name)` + `ALL_SYSCALL_STUBS`.
  - Service table: `syscalls[]`, `syscall_args[]`, `KeServiceDescriptorTable`.
  - Debug metadata: `ntdll_add_syscall_debug_info()`, `trace_syscall()`, `trace_sysret()`, `trace_usercall()`, `trace_userret()`.
- **Dependencies:**
  - Generated syscall lists/macros from `ntsyscalls.h` (`ALL_SYSCALLS`, `ALL_SYSCALL_STUBS`).
  - Wine asm/debug infrastructure (`wine/asm.h`, `wine/debug.h`).
  - NT context/exception APIs used by `stub_syscall()`.
- **Integration role:** Central dispatcher metadata for NT syscalls and usercalls; ensures correct call ABI on affected toolchains and provides low-level tracing hooks used during debugging.
- **Risks/edge cases:**
  - Wrapper lists are manual and can drift from true signatures if syscall prototypes change.
  - Arch/compiler-specific assumptions are brittle; wrong stack/register fixups would corrupt calls.
  - Table consistency (`syscalls`, `syscall_args`, name arrays) relies on macro expansion alignment.
- **Study notes:**
  - Verify generated macro inputs in `ntsyscalls.h` when adding/changing syscalls.
  - On ABI bugs, inspect only wrapper-affected functions first (listed `WRAP_FUNC` calls).
  - Tracing helpers are useful instrumentation points for syscall-level debugging.

