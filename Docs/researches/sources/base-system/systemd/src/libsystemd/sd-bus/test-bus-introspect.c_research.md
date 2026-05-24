# Research: sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-introspect.c

Source group: `group-008695-a83dddcf3fe4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd/sd-bus/sd-bus.c`

- **Purpose**
  - Primary implementation of `sd-bus` connection lifecycle, transport setup, message I/O, dispatch, match/filter routing, sync/async calls, and event-loop integration.
- **Important symbols/config**
  - Thread-local defaults: `default_system_bus`, `default_user_bus`, `default_starter_bus`.
  - State machine: `BUS_UNSET → ... → BUS_RUNNING/BUS_CLOSING/BUS_CLOSED` via `bus_set_state()`.
  - Open/start APIs: `sd_bus_new`, `sd_bus_set_*`, `sd_bus_start`, `sd_bus_open_*`, `sd_bus_default_*`.
  - Address parsing: `parse_unix_address`, `parse_tcp_address`, `parse_exec_address`, `parse_container_unix_address`, `bus_parse_next_address`.
  - Queues/callback infra: `rqueue/wqueue`, `reply_callbacks` (`ordered_hashmap`) + timeout `prioq`.
  - Fiber-aware behavior: `sd_bus_call()` fast-path to `bus_call_suspend()` when current fiber shares event loop; closing cancels `fiber_futures`.
  - Cookie handling: `next_cookie()`, `COOKIE_CYCLED` logic to avoid reuse collisions.
- **Dependencies**
  - Tight coupling with internal modules: socket/auth (`bus-socket.*`), message encode/decode (`bus-message.*`), object dispatch (`bus-objects.*`), match engine (`bus-match.*`), slots (`bus-slot.*`), tracking (`bus-track.*`), event/fiber/future (`sd-event`, `sd-future`, `bus-future`), credential/runtime helpers.
- **Integration role**
  - Central coordinator for all public `sd_bus_*` behavior; higher-level callers and tests exercise this file’s state transitions, timeout semantics, and message dispatch guarantees.
- **Risks / edge cases**
  - Fork-origin protection (`bus_origin_changed`) returns `-ECHILD` broadly; callers must handle stale bus objects after fork.
  - Queue limits (`BUS_RQUEUE_MAX`, `BUS_WQUEUE_MAX`) can surface `-ENOBUFS` under load.
  - FD-passing mismatch (`accept_fd=false`) converts replies/messages into errors or drops.
  - `BUS_HELLO` strictness (`process_hello`) rejects unexpected early traffic.
  - Closing is staged; fibers/callbacks can still be unwinding before final disconnect signal.
- **Study notes**
  - Follow critical path: `sd_bus_start()` → transport open → `bus_send_hello()` → `hello_callback()` → `BUS_RUNNING`.
  - Dispatch order in `process_message()`: hello check → reply handling → FD policy → filters → matches → built-ins → object handlers.
  - Event bridge: `prepare_callback()` computes poll events/timeouts from `sd_bus_get_events/get_timeout`.

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-address.c`

- **Purpose**
  - Validates remote system bus host-spec parsing in `bus_set_address_system_remote()`.
- **Important symbols/config**
  - `test_one_address()` asserts return code and exact generated `unixexec:path=ssh,...` address string.
  - Covers host/user/port/IPv6/bracket/error syntaxes.
- **Dependencies**
  - Uses internal `bus_set_address_system_remote` and `saved_argv` from test harness.
- **Integration role**
  - Regression guard for CLI-like remote target parsing and escaping.
- **Risks**
  - String-format regressions can silently break remote bridge invocation.
- **Study notes**
  - Cases explicitly encode expected escaping (`@` → `%40`, `::` → `%3a%3a`).

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-benchmark.c`

- **Purpose**
  - Throughput benchmark comparing copy vs memfd payload transfer and legacy bus vs direct socket modes.
- **Important symbols/config**
  - Modes: `MODE_BISECT` and `MODE_CHART`.
  - Transport types: `TYPE_LEGACY` (session bus) vs `TYPE_DIRECT` (socketpair server/client).
  - Payload loop window: `arg_loop_usec`; max payload `MAX_SIZE`.
  - Toggle path via internal `b->use_memfd`.
- **Dependencies**
  - Relies on `sd_bus` sync call path and internal fields from `bus-internal.h`.
- **Integration role**
  - Performance characterization tool; informs threshold where memfd beats copying.
- **Risks**
  - Uses internal fields (`use_memfd`) and scheduler/priority affinity tweaks; not API-stable behavior.
- **Study notes**
  - `client_bisect()` binary-searches crossover size; `client_chart()` prints full size curve.

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-chat.c`

- **Purpose**
  - End-to-end behavioral test of user-bus interactions: methods, signals, matches, credentials, fd passing, sync/async timeout handling.
- **Important symbols/config**
  - Server registers name, fallback object, signal matches; handles methods `LowerCase`, `Slow`, `FileDescriptor`, exit methods.
  - Clients exercise method calls, directed signals, peer interface calls, async callback timeout path.
  - `TEST(ctrunc)` validates FD truncation handling behavior under reduced `RLIMIT_NOFILE`.
- **Dependencies**
  - Uses fibers (`sd-future`, `sd_fiber_*`), match tree dump, bus internals.
- **Integration role**
  - Broad integration coverage across message dispatch, credentials query, and error propagation.
- **Risks**
  - Environment-dependent behavior (`dbus-daemon` truncation disconnect differences are explicitly skipped).
- **Study notes**
  - Useful for tracing real-world flow through `sd_bus_process`/`sd_bus_wait` loops and callback error mapping.

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-cleanup.c`

- **Purpose**
  - Verifies lifecycle/refcount/fork cleanup semantics.
- **Important symbols/config**
  - `test_bus_fork()` expects child-side operations to fail/return `NULL` due to origin checks.
  - Confirms message refs remain valid after bus close/unref.
- **Dependencies**
  - `pidref_safe_fork`, bus/message internals.
- **Integration role**
  - Guards fork-safety contract for API users.
- **Risks**
  - If origin checks regress, post-fork use-after-fork behavior could become unsafe.
- **Study notes**
  - `use_system_bus` fallback shows test resilience when user bus unavailable.

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-creds.c`

- **Purpose**
  - Exercises credential acquisition from PID and from bus name.
- **Important symbols/config**
  - `sd_bus_creds_new_from_pid(..., _SD_BUS_CREDS_ALL)` for PID 0 and optionally PID 1.
  - Optional system-bus path: `sd_bus_default_system` + `sd_bus_get_name_creds`.
- **Dependencies**
  - cgroup availability (`cg_is_available`) and credential dump helper.
- **Integration role**
  - Validates creds plumbing and privilege-sensitive paths.
- **Risks**
  - Output/coverage depends on host privileges and system bus availability.
- **Study notes**
  - Explicitly tolerates privilege errors for PID 1 creds on restricted systems.

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-error.c`

- **Purpose**
  - Comprehensive validation of `sd_bus_error` API semantics and errno mapping tables.
- **Important symbols/config**
  - Tests `sd_bus_error_set*`, `copy`, const/non-const ownership, name checks, `get_errno`.
  - ELF-registered custom maps via `BUS_ERROR_MAP_ELF_REGISTER`.
  - Runtime add-map tests with valid/invalid map entries.
- **Dependencies**
  - `bus-common-errors`, `errno-list`, internal dirty-check helper.
- **Integration role**
  - Ensures stable error translation between D-Bus names and errno values.
- **Risks**
  - Mapping regressions can alter externally observed error codes/messages.
- **Study notes**
  - `dump_mapping_table()` inspects full linker-collected mapping range.

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-fiber.c`

- **Purpose**
  - Verifies fiber-dispatched method handlers: true concurrency and correct error conversion.
- **Important symbols/config**
  - Vtable marks methods with `SD_BUS_VTABLE_METHOD_FIBER`.
  - `method_concurrent` synchronizes two in-flight calls to prove overlap (`max_in_flight >= 2`).
  - `method_fail_errno` and `method_fail_error` validate errno/error-name propagation.
- **Dependencies**
  - `sd-event`, `sd-future`, internal fiber/event integration in `sd-bus`.
- **Integration role**
  - Targets newer fiber execution path and cancellation/deferred reply behavior.
- **Risks**
  - Subtle scheduler/order assumptions; regressions likely in suspend/resume or callback plumbing.
- **Study notes**
  - Directly complements `sd-bus.c` logic around `bus_call_suspend` and closing-time fiber cancellation.

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-introspect.c`

- **Purpose**
  - Tests manual introspection XML generation from vtables.
- **Important symbols/config**
  - `introspect_begin`, `introspect_write_interface`, `introspect_finish`.
  - Repeats same vtable across multiple interface names.
- **Dependencies**
  - `bus-introspect` and shared vtable fixtures.
- **Integration role**
  - Regression coverage for introspection text generation format.
- **Risks**
  - XML formatting/schema regressions can break client tooling.
- **Study notes**
  - Includes deprecated/legacy-format vtables to test compatibility surface.

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-marshal.c`

- **Purpose**
  - Stress-tests message marshaling/unmarshaling, type traversal, path/label codecs, fd truncation handling, and parser safety limits.
- **Important symbols/config**
  - Roundtrip message creation/read/copy/dump for many signatures and containers.
  - Path helpers: `sd_bus_path_encode/decode(_many)`, unique path helpers.
  - FD truncation tests around `bus_message_from_malloc(..., got_ctrunc=...)`.
  - Security regression test: nested variant depth beyond `BUS_CONTAINER_DEPTH` must fail `-EBADMSG`.
- **Dependencies**
  - Internal message APIs, memfd/stat helpers, optional glib/libdbus dynamic inspection.
- **Integration role**
  - High-value serialization correctness and robustness suite.
- **Risks**
  - Complex test depends on internal behavior/flags; parser regressions can become crash/security issues.
- **Study notes**
  - The depth-limit test is a targeted anti-stack-overflow guard in unknown-field skipping.

---

## `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-match.c`

- **Purpose**
  - Validates match parsing/tree insertion/execution/removal and scope classification.
- **Important symbols/config**
  - `bus_match_parse`, `bus_match_add`, `bus_match_run`, `bus_match_remove`, `bus_match_get_scope`.
  - `mask[]` bookkeeping verifies exact callback set fired for a crafted signal.
- **Dependencies**
  - `bus-match` and `bus-message` internals; uses live bus only to build/seal message.
- **Integration role**
  - Protects matching semantics that `sd_bus_add_match*` ultimately relies on.
- **Risks**
  - Subtle grammar/scope regressions could overmatch/undermatch and affect correctness/perf.
- **Study notes**
  - Includes generic/local/driver scope checks, useful for understanding server-side match install decisions.

