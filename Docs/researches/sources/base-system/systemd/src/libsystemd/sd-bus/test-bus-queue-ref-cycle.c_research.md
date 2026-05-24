# Research: sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-queue-ref-cycle.c

Source group: `group-008696-4bfc58ace935`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-peersockaddr.c`
- **Purpose:** Verifies peer credential propagation over a manually created Unix abstract socket bus connection (`sd_bus_set_fd` + server/client fibers), including UID/GID/PID, `comm`, description, pidfd, and supplementary groups.
- **Important symbols/configuration:** `gid_list_contained()/gid_list_same()` set-style GID comparison; `server()` calls `sd_bus_negotiate_creds(...)` with `SD_BUS_CREDS_*`; client sets `sd_bus_set_description("wuffwuff")`; test uses auto-bound abstract AF_UNIX socket (`bind` with empty `sun_path`).
- **Dependencies:** `sd-bus`, `sd-event/sd-future/sd-fiber`, credential helpers (`pidref`, `user-util`, `process-util`), socket helpers.
- **Integration role:** End-to-end regression test for credential negotiation and identity metadata on peer sockets without relying on a system bus daemon.
- **Risks:** Environment/kernel differences can omit pidfd or supplementary gids (handled conditionally); relies on fiber/event timing and low-level socket behavior.
- **Study notes:** Good reference for minimal custom server bus setup and robust credential assertion patterns.

### `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-queue-ref-cycle.c`
- **Purpose:** Regression test for a historical reference cycle/leak when queuing a message before full connection setup, then unref’ing bus/message in different orders.
- **Important symbols/configuration:** `test_ref_unref()` does two runs: unref message then bus, and bus then message; comments document leak behavior in `<= v240` vs fixed in `v241`.
- **Dependencies:** `sd_bus_open_system`, message creation/sending APIs, test logging helpers.
- **Integration role:** Guards lifecycle correctness of queued outbound messages during early connection phase.
- **Risks:** Effectiveness depends on external leak detector (e.g., valgrind); may skip if system bus unavailable.
- **Study notes:** Useful for ownership-cycle audits in async queueing paths.

### `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-server.c`
- **Purpose:** Exercises client/server handshake and method call flow over `socketpair`, focusing on UNIX FD negotiation and anonymous auth policy combinations.
- **Important symbols/configuration:** `struct context` toggles: `client/server_negotiate_unix_fds`, `client/server_anonymous_auth`; server checks `sd_bus_can_send('h')` against negotiated expectations; main asserts expected pass/fail matrix (including `EACCES` case).
- **Dependencies:** `sd-bus`, `sd-event`, `sd-future`, socketpair, test/log helpers.
- **Integration role:** Compatibility matrix test for authentication and FD-passing negotiation behavior.
- **Risks:** Behavior tied to auth policy semantics; regression potential if handshake rules change.
- **Study notes:** Clear model for table-driven transport/auth capability testing using fibers.

### `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-signature.c`
- **Purpose:** Validates D-Bus type-signature parsing/validation and namespace/path matching helper semantics.
- **Important symbols/configuration:** `signature_is_single/pair/valid`, `namespace_complex_pattern`, `path_complex_pattern`, `namespace_simple_pattern`, `object_path_startswith`, `object_path_is_valid`, `OBJECT_PATH_FOREACH_PREFIX`.
- **Dependencies:** internal signature/path utilities (`bus-internal.h`, `bus-signature.h`), test/log framework.
- **Integration role:** Low-level parser/validator regression suite; protects API correctness used across message marshalling and object routing.
- **Risks:** Primarily logic regressions in parser edge cases (deep nesting, dict syntax, path normalization).
- **Study notes:** Dense corpus of valid/invalid examples; useful as authoritative behavior spec.

### `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-track.c`
- **Purpose:** Tests name tracking (`sd_bus_track`) callbacks on name disappearance/disconnect and recursive vs non-recursive counting semantics.
- **Important symbols/configuration:** callbacks `track_cb_x/y/z`, destroy callback `track_destroy_z`; `sd_bus_track_set_recursive`; `sd_bus_track_count_name`, `add/remove_name`; disconnect simulated via `sd_bus_close(b)` and shutdown in callback.
- **Dependencies:** user/system bus availability, `sd-event`, `sd-bus` tracking API.
- **Integration role:** Ensures lifecycle/callback correctness for bus-name watchers used by higher-level service tracking.
- **Risks:** Depends on ability to connect to bus (skips possible); callback sequencing around disconnect can be timing-sensitive.
- **Study notes:** Demonstrates expected differences between deduplicating (non-recursive) and refcounting (recursive) tracking modes.

### `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-vtable-cc.cc`
- **Purpose:** C++-mode build/runtime test for vtable registration, fallback object lookup, and backward-compatible vtable format handling.
- **Important symbols/configuration:** registers `test_vtable_2` and legacy `vtable_format_221`; `happy_finder` increments `happy_finder_object` and returns found object; connects to `DEFAULT_BUS_PATH`.
- **Dependencies:** `sd-bus`, `sd-bus-vtable`, shared definitions in `test-vtable-data.h`; optional C-only introspection block excluded under `__cplusplus`.
- **Integration role:** Confirms ABI/API usage remains valid in C++ compilation contexts and legacy table compatibility.
- **Risks:** Runtime start may return `-ENOENT` if system bus inactive (accepted); C++ path skips introspection assertions.
- **Study notes:** Useful for cross-language compatibility checks and fallback-vtable finder contract.

### `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-vtable.c`
- **Purpose:** C counterpart of vtable test: validates object/fallback vtable registration, legacy vtable format support, and introspection output generation path.
- **Important symbols/configuration:** same setup as C++ file plus C-only `introspect_path(...)` checks and assertion `happy_finder_object == 1`.
- **Dependencies:** `alloc-util`, `bus-objects`, `log` (C-only), `sd-bus`, `sd-bus-vtable`, `test-vtable-data.h`.
- **Integration role:** Verifies normal C build/runtime behavior for vtable metadata and introspection tooling.
- **Risks:** External bus dependency (`-ENOENT` tolerated), introspection behavior tied to internal object model.
- **Study notes:** Pair with `.cc` file to see what behavior is compile-language dependent.

### `sources/base-system/systemd/src/libsystemd/sd-bus/test-bus-watch-bind.c`
- **Purpose:** Stress-tests `sd_bus_set_watch_bind(true)` reconnection/readiness behavior when socket path appears through complex directory renames/symlink indirection and delayed bind/listen.
- **Important symbols/configuration:** server progressively creates path, renames dir, adds symlinks, binds/listens later; vtable methods `Foobar` and `Exit`; `method_exit` forces closing path via `bus_enter_closing(..., EXIT_FAILURE)` with `exit_on_disconnect`.
- **Dependencies:** `sd-bus`, `sd-event/sd-future/sd-fiber`, extensive fs/path/socket helpers, temp dir in `/dev/shm`.
- **Integration role:** High-value integration test for bind-watch robustness under filesystem churn and server restarts/disconnect semantics.
- **Risks:** Timing-heavy (`sd_fiber_sleep`) and filesystem/inotify behavior dependent; use of internal `bus_enter_closing` couples test to internals.
- **Study notes:** Strong reference for race-condition-oriented test construction around Unix socket availability.

### `sources/base-system/systemd/src/libsystemd/sd-bus/test-vtable-data.h`
- **Purpose:** Shared test fixtures defining context, stub handlers, modern and legacy vtable layouts used by vtable-related tests.
- **Important symbols/configuration:** `struct context` fields for automatic property offsets; `test_vtable_1`, `test_vtable_2`, `test_vtable_deprecated`; legacy `struct sd_bus_vtable_221` + `vtable_format_221`.
- **Dependencies:** `sd-bus-vtable` macros/types, standard fixed-width types.
- **Integration role:** Centralizes vtable schema coverage (methods/signals/properties/flags/offset variants) for both C and C++ tests.
- **Risks:** Offset-based property wiring can silently break if struct layout changes; legacy struct must stay aligned with compatibility expectations.
- **Study notes:** Good catalog of vtable macro variants, including named parameters, explicit properties, deprecation, and legacy format emulation.

