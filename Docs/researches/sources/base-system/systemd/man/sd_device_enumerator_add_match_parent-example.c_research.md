# Research: sources/base-system/systemd/man/sd_device_enumerator_add_match_parent-example.c

Source group: `group-008442-199348b91071`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/man/sd_bus_set_address.xml`
- Purpose: documents configuring/querying connection endpoints for an `sd_bus` (`sd_bus_set_address`, `sd_bus_get_address`, `sd_bus_set_exec`).
- Important symbols/configuration: address list is `;`-separated; supported transports are `unix:`, `tcp:`, `unixexec:`, `x-machine-unix:`; optional `guid=` peer verification.
- Dependencies: `sd_bus_start`, `sd_bus_open*`, `sd_id128_from_string`, machine integration via `machinectl`/`systemd-machined`.
- Integration role: core pre-start bus setup API used before `sd_bus_start` for custom transport selection.
- Risks: TCP mode is explicitly unencrypted; address validation may be deferred until later calls; API is one-shot per new bus object.
- Study notes: added in v246; error surface emphasizes state/process correctness (`-EPERM`, `-ECHILD`, `-ENODATA`).

### `sources/base-system/systemd/man/sd_bus_set_close_on_exit.xml`
- Purpose: controls automatic flush+close of a bus during event-loop shutdown.
- Important symbols/configuration: `sd_bus_set_close_on_exit(bus, b)` and `sd_bus_get_close_on_exit`; default is enabled.
- Dependencies: only applies when attached to `sd-event` (`sd_bus_attach_event`), and uses `sd_bus_flush`/`sd_bus_close` semantics.
- Integration role: lifecycle policy knob for services that keep bus usable past loop exit.
- Risks: disabling may leave pending writes unsent at shutdown; cross-process misuse returns `-ECHILD`.
- Study notes: added in v240; returns bool-like positive/zero for getter.

### `sources/base-system/systemd/man/sd_bus_set_connected_signal.xml`
- Purpose: toggles synthetic local `Connected()` signal emission once connection is ready.
- Important symbols/configuration: source is `org.freedesktop.DBus.Local` on `/org/freedesktop/DBus/Local`; default disabled.
- Dependencies: tied to readiness (`sd_bus_is_ready`), slow-bind mode (`sd_bus_set_watch_bind`), and signal matching APIs.
- Integration role: gives explicit “connected” edge for async startup flows.
- Risks: consumers may wrongly assume signal always exists; only emitted if enabled before readiness transition.
- Study notes: added in v237; `Disconnected()` is always synthesized, unlike `Connected()`.

### `sources/base-system/systemd/man/sd_bus_set_description.xml`
- Purpose: bundles multiple bus-object metadata/auth/trust/identity getters/setters.
- Important symbols/configuration: includes description, anonymous auth, trusted mode, interactive auth flag, scope, thread id, unique name.
- Dependencies: D-Bus auth semantics, `sd_bus_default*`/`sd_bus_open*`, event-loop attachment, and D-Bus naming rules.
- Integration role: central policy/introspection layer for bus object behavior and diagnostics.
- Risks: several setters are pre-start only (`-EPERM` if started); trust/anonymous toggles can weaken security if misused.
- Study notes: mostly v240 APIs; scope/tid/unique/is_* additions in v246; `sd_bus_get_description()` may return default labels or `-ENXIO`.

### `sources/base-system/systemd/man/sd_bus_set_exit_on_disconnect.xml`
- Purpose: configures whether disconnection forces process/event-loop exit.
- Important symbols/configuration: if enabled, calls `sd_event_exit(EXIT_FAILURE)` when attached to event loop, else `exit(EXIT_FAILURE)`.
- Dependencies: `sd_bus_attach_event`, `sd_event_exit`.
- Integration role: fail-fast policy for daemons tightly coupled to bus availability.
- Risks: can terminate process immediately if enabling after disconnect; aggressive default exit code path.
- Study notes: added in v246; default disabled.

### `sources/base-system/systemd/man/sd_bus_set_fd.xml`
- Purpose: injects caller-provided stream FDs as bus transport.
- Important symbols/configuration: `input_fd` readable, `output_fd` writable, may be same FD; must be set pre-`sd_bus_start`.
- Dependencies: `sd_bus_start`, close behavior interaction with `sd_bus_set_close_on_exit`.
- Integration role: enables custom plumbing (socketpairs/pipes/TTY/FIFO) instead of address parsing.
- Risks: invalid FDs (`-EBADF`), post-start mutation forbidden (`-EPERM`), process-bound object rules (`-ECHILD`).
- Study notes: added in v248; ownership transfers to bus object by default.

### `sources/base-system/systemd/man/sd_bus_set_method_call_timeout.xml`
- Purpose: sets/gets default timeout for D-Bus method calls on a bus object.
- Important symbols/configuration: timeout in microseconds; fallback chain is explicit setting → `$SYSTEMD_BUS_TIMEOUT` (cached once) → 25s.
- Dependencies: affects calls like `sd_bus_call`.
- Integration role: global latency budget control for synchronous/async call defaults.
- Risks: runtime env var changes won’t apply after cache; unset timeouts can hide long stalls.
- Study notes: added in v246; simple `-EINVAL`/`-ENOPKG` error model.

### `sources/base-system/systemd/man/sd_bus_set_property.xml`
- Purpose: high-level property set/get wrappers over `org.freedesktop.DBus.Properties`.
- Important symbols/configuration: varargs and `va_list` setters; typed getters (`trivial`, `string`, `strv`) and generic message reply getter.
- Dependencies: `sd_bus_call_method` semantics, `sd_bus_message_append` type system, `sd_bus_error`.
- Integration role: convenience API for common D-Bus property workflows.
- Risks: signature/type mismatches at runtime; string/strv ownership must be freed by caller.
- Study notes: added in v246; errors delegated largely to underlying method-call error surface.

### `sources/base-system/systemd/man/sd_bus_set_sender.xml`
- Purpose: sets default sender name on outgoing messages for direct connections.
- Important symbols/configuration: applies only when message has no sender yet; accepts unique or well-known name; `NULL` clears.
- Dependencies: `sd_bus_message_set_sender`; direct peer mode vs brokered mode.
- Integration role: metadata control for peer-to-peer D-Bus usage.
- Risks: not supported on broker connections (`-EPERM`); invalid sender naming can break interoperability.
- Study notes: added in v237; default is no sender field preset.

### `sources/base-system/systemd/man/sd_bus_set_server.xml`
- Purpose: configures bus mode flags: direct server, bus-client, monitor, and bus-id retrieval.
- Important symbols/configuration: `sd_bus_set_server(b,id)`, `sd_bus_set_bus_client`, `sd_bus_set_monitor`; server `id`/GUID handshake relevance.
- Dependencies: `sd_bus_open*`/`sd_bus_default*` defaults, `sd_bus_set_address` + `sd_bus_start`, D-Bus monitoring spec.
- Integration role: mode-switch layer deciding whether object speaks to daemon, acts as direct server, or monitor-only endpoint.
- Risks: pre-start only for setters; monitor mode forbids sending/exposing objects; mis-set GUID causes auth failures.
- Study notes: added in v246; includes connection-state-dependent errors (`-ENOTCONN` for bus-id query).

### `sources/base-system/systemd/man/sd_bus_set_watch_bind.xml`
- Purpose: enables waiting for missing AF_UNIX socket path to appear before connecting.
- Important symbols/configuration: inotify-backed bind watching; default disabled; no timeout while waiting.
- Dependencies: `inotify(7)`, synchronous vs async bus operations, `sd_bus_is_ready`, optional `Connected()` signal.
- Integration role: early-boot/reconnect robustness when bus socket may appear late.
- Risks: synchronous APIs may block forever if socket never appears; requires async design or external timeout strategy.
- Study notes: added in v237; includes reconnection-oriented example linkage.

### `sources/base-system/systemd/man/sd_bus_slot_get_bus.xml`
- Purpose: introspection helpers for slot context and currently executing callback state.
- Important symbols/configuration: fetch bus, current handler, current message, current userdata.
- Dependencies: slot-based registrations (matches/handlers).
- Integration role: debugging and callback-context plumbing without global state.
- Risks: “current_*” accessors return `NULL` outside active callback execution.
- Study notes: added in v246; lightweight query API.

### `sources/base-system/systemd/man/sd_bus_slot_ref.xml`
- Purpose: reference management for `sd_bus_slot`.
- Important symbols/configuration: `ref`, `unref`, and cleanup helper `unrefp`.
- Dependencies: GCC/LLVM cleanup attribute pattern.
- Integration role: lifetime safety for registrations and async callbacks.
- Risks: use-after-free if over-unref; `unrefp` requires non-`NULL` pointer-to-pointer.
- Study notes: added in v240; `ref(NULL)`/`unref(NULL)` are no-ops.

### `sources/base-system/systemd/man/sd_bus_slot_set_description.xml`
- Purpose: sets/gets slot description string used in logging.
- Important symbols/configuration: explicit description or fallback to match string for match-callback slots.
- Dependencies: slot types (especially match callbacks).
- Integration role: improves observability/diagnostics of registered handlers.
- Risks: getter may fail with `-ENXIO` when no description context exists.
- Study notes: added in v240; memory-owned copy behavior.

### `sources/base-system/systemd/man/sd_bus_slot_set_destroy_callback.xml`
- Purpose: registers teardown callback for slot/track userdata cleanup.
- Important symbols/configuration: `sd_bus_destroy_t(void *userdata)`; set/get for both `sd_bus_slot` and `sd_bus_track`.
- Dependencies: userdata setters and constructors (`sd_bus_add_match`, `sd_bus_track_new`, etc.).
- Integration role: deterministic cleanup hook at object deallocation boundary.
- Risks: callback runs when slot is already invalidated; callback must not operate on freed slot.
- Study notes: added in v239; getter returns presence status.

### `sources/base-system/systemd/man/sd_bus_slot_set_floating.xml`
- Purpose: toggles slot lifetime ownership direction between bus and slot.
- Important symbols/configuration: floating means bus owns slot lifetime; non-floating means slot keeps bus alive.
- Dependencies: slot creation APIs (`sd_bus_add_match` etc.), refcount behavior.
- Integration role: fine-grained lifecycle control to avoid leaks/cycles and support fire-and-forget slots.
- Risks: `-ESTALE` if associated bus is already gone; cross-process protections (`-ECHILD`).
- Study notes: added in v239; creation convention depends on whether caller requested `slot*` output.

### `sources/base-system/systemd/man/sd_bus_slot_set_userdata.xml`
- Purpose: mutable userdata pointer storage on slots for callback context.
- Important symbols/configuration: setter returns previous pointer; getter returns current pointer.
- Dependencies: callback-based APIs (`sd_bus_add_filter`, `sd_bus_call_async`, etc.).
- Integration role: per-slot state threading without globals.
- Risks: `NULL` is both valid value and error sentinel for null slot, so caller cannot distinguish directly.
- Study notes: added in v240; doc has likely typo in last paragraph naming setter instead of getter.

### `sources/base-system/systemd/man/sd_bus_start.xml`
- Purpose: starts a configured bus object connection and initiates async `Hello()`.
- Important symbols/configuration: must preconfigure via `sd_bus_set_address`, `sd_bus_set_fd`, or `sd_bus_set_exec`.
- Dependencies: broker (`dbus-daemon`/`dbus-broker`), `sd_bus_process`, `sd_bus_close`, high-level `sd_bus_default*`.
- Integration role: low-level bridge from configured object to live connection state machine.
- Risks: one-shot state (`-EPERM` on wrong state); connection errors propagate from transport/send path.
- Study notes: added in v246; docs recommend higher-level open/default APIs for common cases.

### `sources/base-system/systemd/man/sd_bus_track_add_name.xml`
- Purpose: manages tracked peer-name membership and enumeration for `sd_bus_track`.
- Important symbols/configuration: add/remove by name or sender; recursive vs non-recursive counters; first/next iteration.
- Dependencies: `sd_bus_track_new`, `sd_bus_track_set_recursive`, sender extraction from `sd_bus_message`.
- Integration role: tracks client liveness dependencies for object lifecycle management.
- Risks: recursive mode requires balanced remove calls (`-EUNATCH` on underflow); enumeration invalidated by concurrent mutation.
- Study notes: introduced in v232; well-known names are tracked as-is, not auto-resolved.

### `sources/base-system/systemd/man/sd_bus_track_new.xml`
- Purpose: creates and configures peer-tracking objects plus their refcount/userdata/recursive mode.
- Important symbols/configuration: constructor with optional “last reference dropped” handler; recursive mode switch and query.
- Dependencies: add/remove APIs and bus association.
- Integration role: foundational object for “keep resources while peers exist” patterns.
- Risks: switching recursive→non-recursive after peers added is rejected (`-EBUSY`); lifecycle misuse after unref-to-zero.
- Study notes: introduced in v232; supports cleanup-attribute style teardown.

### `sources/base-system/systemd/man/sd_bus_wait.xml`
- Purpose: blocking wait helper for bus I/O, typically paired with `sd_bus_process`.
- Important symbols/configuration: waits via `ppoll`; timeout in usec or `UINT64_MAX` for infinite wait.
- Dependencies: `sd_bus_process`; alternatives are raw fd integration or `sd-event`.
- Integration role: simple single-source event loop for minimal programs.
- Risks: unsuitable when multiplexing other I/O; fails on disconnected bus (`-ENOTCONN`) or fork reuse (`-ECHILD`).
- Study notes: added in v240; standard loop pattern is `process` until 0 then `wait`.

### `sources/base-system/systemd/man/sd_device_enumerator_add_match_parent-example.c`
- Purpose: demonstrates building a filtered device enumeration (USB + non-removable exclusion) and iterating matches.
- Important symbols/configuration: uses cleanup attribute for `sd_device_enumerator_unrefp`; matches via subsystem and sysattr filters.
- Dependencies: `sd-device` enumerator APIs and `sd_device_get_syspath`.
- Integration role: practical companion for enumerator filter docs.
- Risks: sample omits `<string.h>` though it calls `strerror`; may rely on permissive includes.
- Study notes: good template for first/next iteration and negative-errno reporting.

### `sources/base-system/systemd/man/sd_device_enumerator_add_match_parent.xml`
- Purpose: documents all major filter-building operations for `sd_device_enumerator`.
- Important symbols/configuration: explicit OR/AND semantics differ per filter type; newest APIs include required-property, no-match-sysname, add-all-parents.
- Dependencies: `sd_device_enumerator_new`, first/next enumeration APIs, `sd_device` parent objects.
- Integration role: central query-construction layer for device discovery.
- Risks: mixing filter semantics incorrectly can over/under-select devices; parent filter is last-call-wins.
- Study notes: version-gated evolution (v240 base, v251/v255/v258 additions) is important for compatibility checks.

### `sources/base-system/systemd/man/sd_device_enumerator_get_device_first.xml`
- Purpose: documents iteration entrypoints for device and subsystem enumeration streams.
- Important symbols/configuration: `get_device_first/next` vs `get_subsystem_first/next` are distinct domains.
- Dependencies: enumerator filters and sysfs layout paths.
- Integration role: execution phase of enumerator pipeline after filter setup.
- Risks: returned objects are enumerator-owned; misuse after enumerator free is unsafe.
- Study notes: clarifies that subsystem enumeration excludes normal device nodes (often misunderstood).

### `sources/base-system/systemd/man/sd_device_enumerator_new-example.c`
- Purpose: minimal lifecycle example for enumerator create/ref/unref.
- Important symbols/configuration: shows balanced ref/unref and final destruction.
- Dependencies: `sd_device_enumerator_new/ref/unref`.
- Integration role: sanity-check sample for ownership rules.
- Risks: sample also uses `strerror` without visible `<string.h>` include.
- Study notes: useful to verify that double `unref` is intentional only with prior `ref`.

### `sources/base-system/systemd/man/sd_device_enumerator_new.xml`
- Purpose: constructor/refcount APIs for `sd_device_enumerator`.
- Important symbols/configuration: cleanup helper `sd_device_enumerator_unrefp`; null-safe `ref/unref`.
- Dependencies: udev-backed device model (`systemd-udevd`) and subsequent add-match/get-first APIs.
- Integration role: root object allocation for all enumerator operations.
- Risks: illegal reuse after refcount reaches zero; output pointer validity required.
- Study notes: introduced in v240; includes practical cleanup-attribute idiom.

### `sources/base-system/systemd/man/sd_device_get_syspath.xml`
- Purpose: unified getters for device identity/path/subsystem/driver/devnode/network/block metadata.
- Important symbols/configuration: broad accessor set (`syspath`, `devpath`, `sysname`, `devnum`, `ifindex`, `diskseq`, `device_id`, etc.).
- Dependencies: sysfs/udev data model and companion constructors like `sd_device_new_from_device_id`.
- Integration role: primary read API for converting opaque `sd_device` into usable attributes.
- Risks: many fields are conditional and may return `-ENOENT`; callers must handle per-device capability variance.
- Study notes: base accessors in v251; `driver_subsystem`/`device_id` added v257.

### `sources/base-system/systemd/man/sd_device_ref.xml`
- Purpose: reference management for `sd_device` objects.
- Important symbols/configuration: `ref`, `unref`, cleanup helper `unrefp`.
- Dependencies: device constructors (e.g., from syspath) and cleanup attribute.
- Integration role: standard ownership primitive across sd-device API usage.
- Risks: use-after-free if ref/unref unbalanced; `unrefp` requires non-null pointer-to-pointer.
- Study notes: added in v251; null arguments to `ref/unref` are no-ops.

### `sources/base-system/systemd/man/sd_event_add_child.xml`
- Purpose: child-process state-change sources for `sd-event`, including pidfd-based variant and ownership controls.
- Important symbols/configuration: options mask (`WEXITED/WSTOPPED/WCONTINUED/WNOWAIT`), child handler signature, pidfd/process ownership toggles, signal-send helper.
- Dependencies: `waitid`, `SIGCHLD` handling, `pidfd_open`/`pidfd_send_signal`, event-source enable/priority APIs.
- Integration role: process supervision and shutdown orchestration in event-driven daemons.
- Risks: requires direct child; `SIGCHLD` block requirement for stop/continue tracking; conflicts with other reapers/signal handlers.
- Study notes: core API since v217; pidfd extensions added v245.

### `sources/base-system/systemd/man/sd_event_add_defer.xml`
- Purpose: static event sources for immediate-defer, post-dispatch, and loop-exit phases.
- Important symbols/configuration: `sd_event_add_defer`, `sd_event_add_post`, `sd_event_add_exit`; default enabled modes differ by source type.
- Dependencies: `sd_event_exit` and generic event-source control APIs.
- Integration role: scheduling hooks for “run soon”, “run after work”, and shutdown cleanup in one loop.
- Risks: defer source in `SD_EVENT_ON` can keep loop perpetually busy; handler errors may disable source or exit loop.
- Study notes: added in v217; supports floating sources when caller omits returned reference.

### `sources/base-system/systemd/man/sd_event_add_inotify.xml`
- Purpose: inotify-backed filesystem watch sources in `sd-event`.
- Important symbols/configuration: path-based and fd-based registration; mask restrictions (`IN_MASK_ADD` forbidden); getters for mask/path.
- Dependencies: Linux inotify API, `/proc` availability for some operations, event-source control APIs.
- Integration role: file/inode-triggered automation within the same event loop as timers/io/signals.
- Risks: `get_inotify_path` can fail when source inactive; priority changes only allowed before next loop iteration; `/proc` absence can break fd-path features.
- Study notes: base in v239, fd variant v250, path getter v256.

### `sources/base-system/systemd/man/sd_event_add_io.xml`
- Purpose: epoll-based I/O source registration and runtime reconfiguration.
- Important symbols/configuration: watch mask over `EPOLL*`; getter/setter for events, current revents, fd replacement, and fd ownership flag.
- Dependencies: epoll-compatible FDs, nonblocking I/O best practice, generic event-source APIs.
- Integration role: central integration point for sockets/pipes/char devices into `sd-event`.
- Risks: regular files/dirs fail with `-EPERM`; zero mask still allows `HUP/ERR`; blocking FDs can starve event loop.
- Study notes: base API in v229; fd ownership toggles added v239.

