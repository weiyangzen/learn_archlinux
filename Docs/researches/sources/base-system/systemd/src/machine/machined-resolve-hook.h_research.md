# Research: sources/base-system/systemd/src/machine/machined-resolve-hook.h

Source group: `group-008727-26bda394cbbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/machine/machinectl.c`
- **Purpose:** CLI frontend for machine/image management (`machinectl`), covering lifecycle, shell/login, file copy/bind, image ops, limits, and status output.
- **Important symbols/configuration:** global CLI flags (`arg_transport`, `arg_runner`, `arg_output`, `arg_force`, `arg_now`, `arg_setenv`, etc.); verb handlers via `VERB(...)`; runner mapping (`MachineRunner`, unit prefixes); `parse_argv()` special handling for `shell` argument ordering.
- **Dependencies:** heavy use of `sd-bus` for `org.freedesktop.machine1`/systemd manager calls; `sd-varlink` for VM control socket methods; table/journal/cgroup helpers for output; polkit/ask-password agents.
- **Integration role:** user-facing control plane that dispatches to machined D-Bus APIs and newer varlink machine-instance control (with fallbacks to D-Bus signals/kill for non-varlink/container cases).
- **Risks:** large monolithic verb file increases regression surface; mixed fallback paths (varlink vs D-Bus) can create behavior divergence; many operations are timeout-infinite for slow tasks; remote/local transport feature asymmetry (`login/shell/bind-volume` local-only).
- **Study notes:** trace key paths: `run()` → `parse_argv()` → `dispatch_verb()`. For VM-specific behavior, inspect `machine_get_control_address()` + `verb_machine_control_one()` and fallback branches in `poweroff/reboot/terminate`.

## `sources/base-system/systemd/src/machine/machined-core.c`
- **Purpose:** core manager utilities for machine lookup, GC lifecycle, host/container metadata retrieval, and image cache management.
- **Important symbols/configuration:** `manager_get_machine_by_pidref()`, `manager_gc()/manager_enqueue_gc()`, `machine_get_addresses()`, `machine_get_os_release()`, `manager_acquire_image()`, `rename_image_and_update_cache()`.
- **Dependencies:** cgroup/unit introspection (`cg_pidref_*`), namespace entry/forking (`namespace_fork`), local address/os-release loaders, `sd-event` defer sources, image discovery APIs.
- **Integration role:** backend logic used by D-Bus/varlink handlers to resolve machines, gather metadata across namespaces, and avoid repeated image lookups via short-lived cache.
- **Risks:** namespace-fork + socketpair IPC paths are fragile under partial read/write or child failure; GC timing may race with start/stop transitions; cache invalidation is event-deferred and intentionally short-lived.
- **Study notes:** for metadata errors, inspect `-ENONET`, `-EOPNOTSUPP`, and child exit translation; UID/GID mapping helpers are central for userdb/MapTo/MapFrom methods.

## `sources/base-system/systemd/src/machine/machined-dbus.c`
- **Purpose:** exports machined’s `org.freedesktop.machine1.Manager` D-Bus interface and routes manager/machine/image operations.
- **Important symbols/configuration:** `manager_vtable[]` (authoritative D-Bus contract); create/register flows (`method_create_or_register_machine[_ex]`); redirect helpers (`redirect_method_to_machine/image`); async operation reply path (`method_clean_pool` + `clean_pool_done`).
- **Dependencies:** `sd-bus`, polkit async verification (`bus_verify_polkit_async`), machine/image method implementations in other modules, operation framework for long-running jobs.
- **Integration role:** primary compatibility API for `machinectl` and other D-Bus clients; bridges to systemd unit/job state via match handlers (`match_job_removed`, `match_unit_removed`, `match_properties_changed`, `match_reloading`).
- **Risks:** complex argument parsing across legacy and `*Ex` methods; privilege checks differ by runtime scope; async polkit callback model requires careful reentry correctness.
- **Study notes:** start with `manager_vtable[]` signatures, then follow each handler into `machine.c`/`image*.c`; especially compare `Create/Register` legacy vs `Ex` PIDFD-aware paths.

## `sources/base-system/systemd/src/machine/machined-dbus.h`
- **Purpose:** header exposing the manager bus object implementation.
- **Important symbols/configuration:** `extern const BusObjectImplementation manager_object;`.
- **Dependencies:** `machine-forward.h` types.
- **Integration role:** lets daemon startup register D-Bus object tree in `machined.c`.
- **Risks:** minimal; mainly interface coupling point.
- **Study notes:** treat as API boundary declaration, implementation lives in `machined-dbus.c`.

## `sources/base-system/systemd/src/machine/machined-resolve-hook.c`
- **Purpose:** varlink resolve-hook implementation for machine-name DNS integration and filter subscriptions.
- **Important symbols/configuration:** `vl_method_query_filter()`, `vl_method_resolve_record()`, `manager_notify_hook_filters()`, internal `manager_make_machine_array()`.
- **Dependencies:** DNS model helpers (`dns-question/answer/rr`), local address retrieval from machine objects, varlink subscription/notification helpers.
- **Integration role:** provides `io.systemd.Resolve.Hook` responses so machine names can map to A/AAAA data and inform resolver-side domain filtering.
- **Risks:** correctness-sensitive DNS behavior (NXDOMAIN vs empty response fallback); address lookup failures propagate unless graceful handling added by caller path.
- **Study notes:** key logic is exact-name hit vs parent-domain ownership (`nxdomain`), and only started non-host machines are advertised in filters.

## `sources/base-system/systemd/src/machine/machined-resolve-hook.h`
- **Purpose:** public prototypes for resolve-hook varlink handlers and filter notifications.
- **Important symbols/configuration:** `vl_method_query_filter`, `vl_method_resolve_record`, `manager_notify_hook_filters`.
- **Dependencies:** forward manager type.
- **Integration role:** links resolve-hook methods into varlink server setup.
- **Risks:** minimal; signature drift risk if implementation changes.
- **Study notes:** check callers in `machined-varlink.c` and machine lifecycle paths triggering `manager_notify_hook_filters`.

## `sources/base-system/systemd/src/machine/machined-varlink.c`
- **Purpose:** varlink API surface for machine/image management, container userdb virtualization, and resolve hook servers.
- **Important symbols/configuration:** server init trio (`manager_varlink_init_userdb/machine/resolve_hook`), `vl_method_list`, `vl_method_list_images`, user/group record synthesis (`vu-*`, `vg-*`), metadata acquisition mode (`AcquireMetadata`), disconnect cleanup for subscriptions.
- **Dependencies:** `sd-varlink`, JSON dispatch/build helpers, polkit verification for metadata inspection, machine/image core APIs, generated varlink interface headers.
- **Integration role:** modern API path parallel to D-Bus; also exposes `io.systemd.UserDatabase` records for mapped container IDs and resolve hook endpoints.
- **Risks:** multiple protocols/interfaces in one file raise complexity; metadata acquisition may trigger privileged/expensive namespace reads; naming synthesis validity checks can silently suppress results (`-ESRCH`).
- **Study notes:** follow `manager_varlink_init()` registration map first, then inspect per-method dispatch tables and error mapping (`VARLINK_ERROR_*`).

## `sources/base-system/systemd/src/machine/machined-varlink.h`
- **Purpose:** varlink lifecycle API for manager.
- **Important symbols/configuration:** `manager_varlink_init(Manager*)`, `manager_varlink_done(Manager*)`.
- **Dependencies:** `machine-forward.h`.
- **Integration role:** called by daemon startup/shutdown in `machined.c`.
- **Risks:** minimal.
- **Study notes:** implementation details live in `machined-varlink.c`.

## `sources/base-system/systemd/src/machine/machined.c`
- **Purpose:** `systemd-machined` daemon entrypoint: manager allocation, bus wiring, varlink setup, state restore, main event loop.
- **Important symbols/configuration:** `Manager` lifecycle (`manager_new`, `manager_unref`), startup sequence (`manager_startup`), host pseudo-machine creation (`manager_add_host_machine`), idle exit check (`check_idle`), bus signal subscriptions.
- **Dependencies:** `sd-event`, `sd-bus`, varlink init, machine persistence/loading, service argv parsing, systemd bus helpers.
- **Integration role:** process orchestrator tying D-Bus object tree, varlink servers, machine state enumeration, and GC/start flows into one daemon.
- **Risks:** startup ordering is critical (bus/varlink/state/gc/start); idle-exit criteria may interact with long-lived clients/polkit ops; cleanup must preserve list/hashmap invariants.
- **Study notes:** read `manager_startup()` and `run()` as the canonical lifecycle; watch runtime-scope branching (`system` vs `user`) for bus and feature availability.

## `sources/base-system/systemd/src/machine/machined.h`
- **Purpose:** central manager struct and cross-module function declarations.
- **Important symbols/configuration:** `Manager` fields (machine indexes, image cache, polkit registry, varlink servers, operation list, runtime scope); public manager/machine helper prototypes.
- **Dependencies:** list primitives, forward machine types, runtime scope enums.
- **Integration role:** shared contract between core, dbus, varlink, operation, and daemon bootstrap modules.
- **Risks:** tight coupling through large struct; field semantics must stay consistent across modules.
- **Study notes:** use as map of daemon state ownership and where each subsystem stores references.

## `sources/base-system/systemd/src/machine/meson.build`
- **Purpose:** build/install wiring for machined subsystem and `machinectl`.
- **Important symbols/configuration:** `ENABLE_MACHINED` gate; split `systemd-machined` sources + extracted objects; `machinectl` dependencies (`lz4/xz/zstd`); installation of D-Bus policy/service and polkit policy files.
- **Dependencies:** Meson templates (`libexec_template`, `executable_template`, `test_template`) from wider systemd build.
- **Integration role:** defines compilation units, linkage model, and runtime policy/service deployment for machine management.
- **Risks:** mis-grouped extracted sources can break symbol visibility/build behavior; policy/service install paths are security/runtime critical.
- **Study notes:** verify feature toggles and packaging artifacts when debugging missing `machinectl`/`machined` functionality.

## `sources/base-system/systemd/src/machine/operation.c`
- **Purpose:** async child-operation tracker for long-running machine/image tasks, with deferred D-Bus/varlink reply handling.
- **Important symbols/configuration:** `Operation` lifecycle (`operation_new`, `operation_free`), SIGCHLD callback (`operation_done`), errno channel reader (`read_operation_errno`), response attachment helpers.
- **Dependencies:** `sd-event` child watchers, `PidRef` management, bus/varlink reply APIs, manager/machine operation lists.
- **Integration role:** common execution primitive used by methods like pool cleaning and other forked operations.
- **Risks:** correctness depends on errno pipe protocol and child exit status; reply-path split (`message` vs `link`) requires invariants (only one set); cleanup sends SIGKILL+wait for lingering child.
- **Study notes:** inspect `operation_done` branching to understand who owns success/error reply emission when `o->done` is set.

## `sources/base-system/systemd/src/machine/operation.h`
- **Purpose:** defines `Operation` struct, limits, and constructor helpers.
- **Important symbols/configuration:** `OPERATIONS_MAX 64`; `Operation` fields (`message`/`link` mutual exclusivity, `done` callback, fd/event resources); inline wrappers for bus/varlink-attached creation.
- **Dependencies:** list macros, forward types, pidref.
- **Integration role:** shared async-operation contract across machined modules.
- **Risks:** hitting `OPERATIONS_MAX` blocks new async jobs; misuse of dual reply fields can violate assumptions.
- **Study notes:** pair with `operation.c` for lifecycle invariants and with D-Bus/varlink methods that enqueue operations.

