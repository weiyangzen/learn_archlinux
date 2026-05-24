# Research: sources/gaming/wine/server/symlink.c

Source group: `group-020483-8d0bc8a98173`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/server/sock.c`

- **Purpose:** Implements Wine server-side socket object lifecycle and AFD ioctl surface, translating Winsock behavior to Unix sockets across IPv4/IPv6/IPX/IrDA/Bluetooth, including async I/O, polling, bind/connect/listen/accept, and socket option semantics.
- **Important symbols/config:**
  - `struct sock`: central per-socket state (connection state, event masks, async queues, shutdown/reset flags, bound tracking, cached addr/peer, timeouts/buffers).
  - `sock_ioctl()`: large dispatcher for `IOCTL_AFD_*` operations (`CREATE`, `BIND`, `CONNECT`, `LISTEN`, `ACCEPT`, `POLL`, options, shutdown, address-change, etc.).
  - Poll/event pipeline: `sock_get_poll_events()` -> `sock_poll_event()` -> `sock_dispatch_asyncs()` / `sock_dispatch_events()` / `complete_async_polls()`.
  - Address conflict model: `bound_addresses_tree`, `check_addr_usage()`, `update_addr_usage()`, `reuseaddr` vs `exclusiveaddruse`.
  - Address conversion: `sockaddr_to_unix()`, `sockaddr_from_unix()`, plus IPv6-v4 mapping helper `ipv4addr_from_v6()`.
  - Platform feature paths: `HAS_IPX`, `HAS_IRDA`, `HAS_BLUETOOTH`, `HAVE_LINUX_RTNETLINK_H`, `IP_BOUND_IF`/`IP_UNICAST_IF`.
- **Dependencies:** Strongly coupled to server core (`object`, `fd`, `async`, `handle`, `thread`, `request`) and Wine networking structs (`wine/afd.h`), plus Unix socket/poll/ifaddr APIs and optional Linux netlink/BPF paths.
- **Integration role:** This is the Wine server networking backend for ws2_32/ntdll socket syscalls via AFD ioctls; it enforces Windows-visible semantics (event ordering, async completion/status mapping, option behavior) despite Unix kernel differences.
- **Risks/hotspots:**
  - Semantics gaps are explicitly handled with many OS-specific workarounds (POLLHUP/EOF behavior, nonblocking connect retries, bind/interface tricks); regressions here are easy.
  - Complex async ownership and callback teardown (`accept_req`, `connect_req`, `poll_req`) is leak/UAF-sensitive.
  - Address reuse/exclusive logic uses a custom RB tree and dual v6/v4 tracking; mismatch can cause false conflicts or missed conflicts.
  - Poll reselect/reporting state (`pending_events` vs `reported_events`) is subtle and central to avoiding duplicate/lost notifications.
- **Study notes:** Trace a few key flows end-to-end first: `IOCTL_AFD_BIND`, `IOCTL_AFD_WINE_CONNECT`, `IOCTL_AFD_POLL`, and `recv_socket`/`send_socket`; then validate how `sock_error()` feeds `sock_get_error()`/`sock_get_ntstatus()` and event bits.

## `sources/gaming/wine/server/symlink.c`

- **Purpose:** Defines Wine server symbolic-link object type, creation/open/query handlers, and link resolution logic in object namespace traversal.
- **Important symbols/config:**
  - `struct symlink` with `target` (WCHAR buffer) and `len`.
  - `symlink_ops` and `symlink_type` (`SYMBOLIC_LINK_ALL_ACCESS`, query mapping).
  - Resolution path: `symlink_lookup_name()` uses `lookup_named_object()` on stored target and enforces full resolution (`name_left` must be empty).
  - Constructors: `create_root_symlink()`, `create_symlink()`, `create_obj_symlink()`.
  - RPC handlers: `DECL_HANDLER(create_symlink/open_symlink/query_symlink)`.
- **Dependencies:** Uses object manager/name lookup infrastructure (`object.h`, `handle.h`, `unicode.h`, `request.h`) and NT status/access constants.
- **Integration role:** Provides NT object-manager style symbolic links in Wine server namespace, enabling path indirection for other object types.
- **Risks/hotspots:**
  - Correctness depends on object namespace semantics (`OBJ_OPENLINK`, `root` checks, path remainder handling).
  - `create_symlink()` behavior on existing names is subtle (`STATUS_OBJECT_NAME_EXISTS` path + handle allocation policy).
- **Study notes:** Compare `symlink_lookup_name()` behavior with Windows object manager expectations (open-link vs follow-link) and test empty-target/root-link semantics.

## `sources/gaming/wine/server/thread.c`

- **Purpose:** Core Wine server thread runtime: creation/init/termination, waits/select, APC queuing/execution handoff, context suspend/resume, affinity/priority management, and per-thread request/reply fd plumbing.
- **Important symbols/config:**
  - `struct thread_wait`: wait state machine over object queues, timeout user, select op, cookie.
  - `struct thread_apc`: APC object with sync, owner/caller linkage, call/result payload.
  - `struct context`: suspended thread context staging for native/WoW register sets.
  - `thread_ops`, `thread_apc_ops`, `context_ops`; global `thread_list`.
  - Wait engine: `wait_on()`, `check_wait()`, `end_wait()`, `wake_thread()`, `select_on()`, `DECL_HANDLER(select)`.
  - APC engine: `queue_apc()`, `thread_queue_apc()`, `thread_dequeue_apc()`, `thread_cancel_apc()`, `get_apc_result`.
  - Lifecycle: `create_thread()`, `init_first_thread`, `init_thread`, `kill_thread()`, `cleanup_thread()`.
  - Platform priority hooks: Linux `RLIMIT_NICE`/`setpriority`; macOS Mach QoS and realtime policy.
- **Dependencies:** Central coupling with `process`, `object`, `handle`, `file/fd`, security/token, user/desktop/window/message subsystems, ptrace/context backends, and timeout/signal infrastructure.
- **Integration role:** Acts as the scheduler-facing control plane for Wine processes/threads and synchronization semantics, bridging client protocol requests to server object waits and Unix thread/process primitives.
- **Risks/hotspots:**
  - High complexity around nested waits + APC + suspend interactions; easy to introduce starvation or missed wakeups.
  - Cleanup paths are critical; `kill_thread()` + `cleanup_thread()` touch many subsystems and fd ownership.
  - Cross-arch context handling (`native` vs WoW) in `select`, `get/set_thread_context` is error-prone.
  - APC ownership/handle transfer logic (e.g., `APC_CREATE_THREAD`, `APC_MAP_VIEW`, `APC_DUP_HANDLE`) is security-sensitive.
- **Study notes:** Build a mental model around `select` request lifecycle first, then map APC flow and suspend/context flow separately; these three intersect in several edge conditions.

## `sources/gaming/wine/server/thread.h`

- **Purpose:** Declares thread object layout and public thread/runtime APIs used across Wine server modules.
- **Important symbols/config:**
  - `struct thread`: full shared state (sync objects, wait/APC queues, request/reply fds, run state, context, affinity/priority, security token, desktop linkage, description).
  - `enum run_state`, `struct inflight_fd`, `MAX_INFLIGHT_FDS`.
  - Exported APIs for wait/APC/thread lifecycle, inflight-fd transfer, affinity/priority/suspend, context signal helpers.
  - Global error helpers: `get_error()`, `set_error()`, `clear_error()`, `set_win32_error()`.
- **Dependencies:** Includes `object.h`; references `process`, `token`, wait/APC/context types, and select protocol enums defined elsewhere.
- **Integration role:** Contract surface between `thread.c` and the rest of server code; many modules depend on `current` thread and error helper semantics.
- **Risks/hotspots:**
  - `current`-thread-dependent error macros can hide call-context bugs (no current thread => `global_error`).
  - Large shared mutable `struct thread` encourages tight coupling and subtle invariants across modules.
- **Study notes:** Treat this as the index to thread subsystem capabilities; cross-reference each exported API to callsites for ownership/error conventions.

## `sources/gaming/wine/server/timer.c`

- **Purpose:** Implements waitable timer objects (manual/auto), expiration scheduling, optional APC callback delivery, periodic rescheduling, and query/cancel operations.
- **Important symbols/config:**
  - `struct timer`: sync object, signaled/manual state, period, next expiration (`when`), timeout handle, callback thread/function/arg.
  - `timer_callback()`: sets signal, queues user APC (`APC_USER`) if callback configured, reschedules periodic timers.
  - `set_timer()` / `cancel_timer()` core behavior; `create_timer()` initialization path.
  - Handlers: `create_timer`, `open_timer`, `set_timer`, `cancel_timer`, `get_timer_info`.
- **Dependencies:** Uses server object/sync framework plus timeout scheduler (`add_timeout_user`/`remove_timeout_user`) and thread APC APIs (`thread_queue_apc`, `thread_cancel_apc`).
- **Integration role:** Server-side implementation backing NT waitable timer APIs, including APC-style timer callbacks into requesting thread context.
- **Risks/hotspots:**
  - Manual timer semantics intentionally zero period; behavior changes if modified.
  - APC target thread lifetime must be handled correctly; callback queue failure path drops stored thread reference.
  - Absolute vs relative expiration conversion (`current_time` vs `monotonic_time`) is subtle and timing-sensitive.
- **Study notes:** Verify time-base handling (`expire <= 0` relative) and periodic drift behavior; inspect callers that rely on `reply->signaled` previous-state return from `set_timer`/`cancel_timer`.

