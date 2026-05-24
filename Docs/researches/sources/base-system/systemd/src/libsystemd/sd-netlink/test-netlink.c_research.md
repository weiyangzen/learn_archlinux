# Research: sources/base-system/systemd/src/libsystemd/sd-netlink/test-netlink.c

Source group: `group-008714-ffbda33d8d65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/sd-netlink.c`

**Purpose**
- Core `sd-netlink` runtime for libsystemd: socket lifecycle, send/receive, sync/async request handling, callback dispatch, timeout management, multicast match subscriptions, and `sd-event` integration.

**Important symbols / configuration**
- `netlink_new()`: initializes `sd_netlink`, including nonzero serial seeded from `CLOCK_MONOTONIC` to reduce restart/late-reply collisions.
- `sd_netlink_open_fd()`, `sd_netlink_open()`: open/bind netlink socket, enable `NETLINK_EXT_ACK` and `NETLINK_GET_STRICT_CHK` when possible.
- `sd_netlink_send()`, `sd_netlink_call()`, `sd_netlink_read()`: basic send and blocking reply flow by serial.
- `sd_netlink_call_async()`: registers reply callback slot keyed by serial; optional timeout goes into `reply_callbacks_prioq`.
- `process_timeout()`, `process_reply()`, `process_match()`, `sd_netlink_process()`: main dispatcher for timed-out calls, unicast replies, and broadcast match callbacks.
- `sd_netlink_wait()`, `sd_netlink_get_events()`, `sd_netlink_get_timeout()`: poll/event-loop facing readiness and deadline API.
- `sd_netlink_attach_event()` / `detach`: binds to `sd-event` with IO + timer sources and `prepare_callback`.
- `sd_netlink_add_match()` / `netlink_add_match_internal()`: maps RTNL message types to multicast groups and installs match callbacks.
- `timespan_to_timestamp()`: default timeout resolved once from `SYSTEMD_NETLINK_DEFAULT_TIMEOUT` (if set), else built-in default.
- `REPLY_CALLBACKS_MAX` (`UINT16_MAX`): hard cap to catch runaway async registrations.
- `sd_netlink_ignore_serial()`: ignore specific serials until expiry (or infinity).

**Dependencies**
- Internal helpers: `netlink-internal.h`, `netlink-slot.h`, `netlink-util.h`, `netlink-genl.h`.
- Data structures: `hashmap`, `ordered_set`, `prioq`.
- Eventing: `sd-event`.
- IO/socket/time/process helpers: `fd-util`, `socket-util`, `time-util`, `process-util`, etc.
- Linux netlink/sockopt constants from kernel headers.

**Integration role**
- Central orchestration layer between message construction/parsing code and kernel netlink transport.
- Exposes both synchronous API (`call/read`) and event-driven async API (`call_async` + match callbacks), making it a shared substrate for RTNL, GENL, and sock_diag paths.

**Risks / edge cases**
- Serial collision risk is reduced but not impossible (32-bit wrap, long-lived activated sockets, delayed replies).
- `-ENOBUFS` on receive is logged and ignored in dispatch path; possible dropped notifications under pressure.
- Static env-derived timeout cache in `timespan_to_timestamp()` is process-global and only parsed once.
- Callback lifecycle complexity: floating slots, destroy callbacks, timeout queue/map dual bookkeeping.
- Strict fork-safety checks (`netlink_pid_changed`) reject use after PID change.

**Study notes**
- Follow control flow from `sd_netlink_process()` into `process_running()` to understand dispatch order: trim ignored serials -> timeout -> read queue -> reply/match.
- Track serial-indexed state across `rqueue_by_serial`, `reply_callbacks`, and `reply_callbacks_prioq`.
- Event integration behavior is mostly in `prepare_callback` (dynamic IO mask + oneshot timer scheduling).

---

## `sources/base-system/systemd/src/libsystemd/sd-netlink/test-netlink.c`

**Purpose**
- Broad functional test suite for `sd-netlink` covering message encoding/decoding, sync/async call semantics, callback lifecycle, event-loop integration, generic netlink usage, RTNL helper behavior, and sock_diag.

**Important symbols / configuration**
- Message construction/parsing tests: `message_newlink_bridge`, `message_getlink`, `message_address`, `message_route`, `message_container`, `message_array`, `message_strv`.
- Async and slot lifecycle: `netlink_event_loop`, `netlink_call_async`, `async_destroy_callback`, `pipe`.
- Match subscription coverage: `sd_netlink_add_match`, `genl` (including `sd_genl_add_match` callback flow).
- Error path check: `sd_netlink_message_get_errno` with synthetic timeout error.
- Privileged RTNL mutation test: `rtnl_set_link_name` (dummy link create/rename/alt-name operations).
- Sock diag coverage: `sock_diag_unix`.
- Test harness entry: `DEFINE_TEST_MAIN(LOG_DEBUG)`.

**Dependencies**
- Uses both RTNL and GENL APIs from libsystemd netlink stack.
- Linux headers for specific families/features (`fou`, `l2tp`, `if_macsec`, `nl80211`, `unix_diag`).
- Local test infra macros (`ASSERT_*`, skip logging), utility helpers (`strv`, `socket-util`, `time-util`).

**Integration role**
- Validates behavior expected by higher-level components that depend on netlink reliability, especially callback ordering, ownership/destroy semantics, and container/attribute codecs.
- Acts as regression coverage for protocol helpers and event-loop attach/detach pathways.

**Risks / edge cases**
- Environment-sensitive outcomes: kernel config/capabilities, interface state, root requirement, optional netlink families.
- Several tests intentionally skip on `-EPERM`, `-EOPNOTSUPP`, `-ENOENT`, so pass/fail interpretation depends on platform features.
- Async tests rely on timing/event progression (`sd_event_run`, wait/process loops), which can hide race-sensitive issues if behavior changes.

**Study notes**
- For lifecycle understanding, read `netlink_call_async` and `async_destroy_callback` tests alongside `sd-netlink.c` slot cleanup paths.
- `rtnl_set_link_name` is a good end-to-end study of mutable RTNL operations plus alternative-name invariants and rollback expectations.
- `genl` test demonstrates practical family lookup, command parsing, and graceful handling of unsupported families.

