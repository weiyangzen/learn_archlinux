# Research: sources/base-system/systemd/src/portable/portabled.c

Source group: `group-008768-c3da1ba8f2a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/portable/portabled.c`

**Purpose**
Entry-point and lifecycle wiring for `systemd-portabled`: initializes daemon state (`Manager`), connects to D-Bus, registers API objects, and runs the event loop with idle-exit behavior.

**Important symbols / configuration**
- `manager_new(RuntimeScope, Manager**)`: allocates and initializes manager fields, state dir (`runtime_directory_generic(scope, "portables", ...)`), event loop, signal handlers, watchdog, memory-pressure source.
- `manager_connect_bus(Manager*)`: selects system/user bus by `runtime_scope`, attaches bus to event loop, registers `manager_object` and log control API, requests bus name `org.freedesktop.portable1`.
- `manager_startup(Manager*)`: currently just bus connect wrapper.
- `check_idle(void*)`: daemon considered idle when no active `operations` and empty `polkit_registry`.
- `run(...)`: parses service args (`service_parse_argv`), sets `umask(0022)`, starts manager, sends `sd_notify(...READY...)`, runs `bus_event_loop_with_idle(... DEFAULT_EXIT_USEC ...)`.
- `DEFINE_MAIN_FUNCTION(run)`: binds daemon main.

**Dependencies**
- `sd-event` / `sd-bus` for main loop, signals, D-Bus transport.
- systemd internal helpers: `bus-object`, `bus-log-control-api`, `service-util`, `daemon-util`, `runtime-scope/path-lookup`, signal handlers (`sigrtmin18_handler`), and logging.
- `manager_object` (declared in header, implemented elsewhere) is core API surface.

**Integration role**
This file is orchestration glue between:
- process/service startup semantics,
- D-Bus object exposure (`org.freedesktop.portable1`),
- runtime scope selection (system vs user),
- and shutdown policy via idle detection.

**Risks / edge behavior**
- Memory pressure source setup failure is logged then ignored; behavior degrades silently.
- `sd_notify` readiness failure is non-fatal; service manager may see delayed/absent readiness signal.
- Idle exit relies on correct `operations`/`polkit_registry` bookkeeping in other modules; leaks/stale entries can prevent exit.
- Async `sd_bus_request_name_async` failure is handled immediately, but later name-loss/disconnect behavior depends on bus policy and `sd_bus_set_exit_on_disconnect(true)`.

**Study notes**
- Trace `manager_object` method handlers to understand how `operations`, `polkit_registry`, and `image_cache` are mutated.
- Follow `sigrtmin18_handler` usage across portable code path.
- Confirm where `state_dir` is consumed and cleanup semantics for cached image metadata.

---

## `sources/base-system/systemd/src/portable/portabled.h`

**Purpose**
Defines the central daemon state container (`Manager`) shared across `systemd-portabled` components.

**Important symbols / configuration**
- `struct Manager` fields:
- `sd_event *event`, `sd_bus *bus`: core async runtime.
- `Hashmap *polkit_registry`: tracks authorization-related state.
- `Hashmap *image_cache`, `sd_event_source *image_cache_defer_event`: image metadata cache + deferred cache event hook.
- `LIST_HEAD(Operation, operations)`, `unsigned n_operations`: active operation tracking.
- `RuntimeScope runtime_scope`: system/user mode.
- `char *state_dir`: runtime state directory path.
- `extern const BusObjectImplementation manager_object`: exported D-Bus implementation descriptor.

**Dependencies**
- Internal types/macros from `list.h`, `portabled-forward.h`, `runtime-scope.h`.
- External pointer members rely on `sd-bus`, `sd-event`, hashmap/list infrastructure.

**Integration role**
Acts as the shared contract between daemon bootstrap (`portabled.c`) and implementation files that execute portable image operations, authorization, and caching.

**Risks / design considerations**
- Multiple mutable subsystems in one struct increase coupling; lifecycle ordering is critical.
- `n_operations` and `operations` must stay consistent with idle logic in `portabled.c`.
- Cache/polkit/event-source ownership must be strictly managed to avoid stale state or missed idle exit.

**Study notes**
- Inspect `portabled-forward.h` for `Operation` shape and lifecycle.
- Find all writers of `polkit_registry`, `image_cache`, and `n_operations` to validate invariants used by `check_idle()`.

