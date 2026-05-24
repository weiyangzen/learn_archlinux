# Research: sources/base-system/dbus/bus/example-system-hardening-without-traditional-activation.conf

Source group: `group-001410-a79a12e16c82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/bus/driver.c`
- **Purpose:** Implements the bus daemon’s built-in `org.freedesktop.DBus`/Peer/Properties/Introspectable method handling, signal emission, and driver-side routing/activation helpers.
- **Important symbols/config:** `bus_driver_handle_message()`, `MessageHandler`/`InterfaceHandler` tables, `MethodFlags` (`ANY_PATH`, `PRIVILEGED`, `NO_CONTAINERS`), `bus_driver_generate_introspect_string()`, `bus_driver_fill_connection_credentials()`. Feature gating via `DBUS_ENABLE_CONTAINERS`, `DBUS_ENABLE_STATS`, `DBUS_ENABLE_VERBOSE_MODE`, `HAVE_UNIX_FD_PASSING`.
- **Dependencies:** Strong coupling to `connection.c`, `services.c`, `activation.c`, `dispatch.c`, `containers.c`, `stats.c`, `selinux.c`, `apparmor.c`, plus low-level libdbus message/iterator/asv APIs.
- **Integration role:** Central dispatch point for bus API calls like `Hello`, name ownership APIs, match rules, credentials queries, config reload, monitor mode, and property/introspection plumbing; also emits `NameOwnerChanged`/`NameLost`/`NameAcquired`.
- **Risks:** Large security-sensitive surface; mistakes in method flags or signature checks can expose privileged operations. Several partial-failure/OOM paths (notably activation environment update) can leave partial state. Back-compat “any path” behavior increases complexity and policy edge cases.
- **Study notes:** Track flow as `bus_driver_handle_message()` → interface/method lookup → flag enforcement → signature check → handler. Cross-check privileged methods against policy files and LSM checks. Review transaction usage to understand rollback guarantees.

## `sources/base-system/dbus/bus/driver.h`
- **Purpose:** Public header for bus-driver entry points used by other daemon modules.
- **Important symbols/config:** `BusDriverFound` enum, APIs for handling messages, sending name-owner signals, generating introspection XML, filling credentials map, helper lookup and ack reply.
- **Dependencies:** Includes `dbus/dbus.h` and internal `connection.h`; consumed by `services.c`, `main.c`, and related bus modules.
- **Integration role:** Defines the stable intra-daemon contract for driver logic.
- **Risks:** Contract drift if implementations/signatures change without synchronized callers.
- **Study notes:** Use as index for high-value functions in `driver.c`.

## `sources/base-system/dbus/bus/example-session-disable-stats.conf.in`
- **Purpose:** Example session-bus policy drop-in to deny access to Stats debug interface.
- **Important symbols/config:** `<deny send_destination="org.freedesktop.DBus" send_interface="org.freedesktop.DBus.Debug.Stats"/>`.
- **Dependencies:** Effective only when Stats interface is compiled in.
- **Integration role:** Documentation/sample hardening config for deployers.
- **Risks:** If copied blindly, may block legitimate diagnostics.
- **Study notes:** Compare with runtime handler availability (`DBUS_ENABLE_STATS`) and default session policy.

## `sources/base-system/dbus/bus/example-system-enable-stats.conf.in`
- **Purpose:** Example system-bus policy enabling Stats interface for a specified non-root user.
- **Important symbols/config:** `<policy user="USERNAME">` with `<allow ... send_interface="org.freedesktop.DBus.Debug.Stats"/>`.
- **Dependencies:** Requires Stats compiled in and replacement of `USERNAME`.
- **Integration role:** Counterpart to default root-only posture for system bus stats.
- **Risks:** Overbroad user assignment exposes bus metadata/debug info.
- **Study notes:** Validate with existing mandatory/default policy ordering in `policy.c`.

## `sources/base-system/dbus/bus/example-system-hardening-without-traditional-activation.conf`
- **Purpose:** Example `systemd` service override for aggressive daemon sandboxing when traditional activation is disabled.
- **Important symbols/config:** Hardening directives (`CapabilityBoundingSet`, `ProtectSystem=strict`, `RestrictAddressFamilies=AF_UNIX`, syscall filters, `NoNewPrivileges`, etc.).
- **Dependencies:** Depends on systemd unit override mechanism and deployment mode (`--disable-traditional-activation` use-case).
- **Integration role:** Operational hardening guidance, not compiled code.
- **Risks:** Can break setups needing capabilities/devices/syscalls that are denied.
- **Study notes:** Treat as baseline profile to adapt per distro/service activation model.

## `sources/base-system/dbus/bus/expirelist.c`
- **Purpose:** Implements timed-expiration list utility used by bus internals.
- **Important symbols/config:** `BusExpireList`, `bus_expire_list_new/free/add/remove`, `bus_expirelist_expire()`, `do_expiration_with_monotonic_time()`, timeout scheduler `bus_expire_timeout_set_interval()`.
- **Dependencies:** `DBusLoop`, `DBusTimeout`, dbus list/time helpers; embedded tests behind `DBUS_ENABLE_EMBEDDED_TESTS`.
- **Integration role:** Shared utility for deferred cleanup/expiry behavior with mainloop-driven timers.
- **Risks:** Expire callback failure leads to retry with OOM wait; callback must manage item lifetime carefully. Uses mutable list traversal with next-link caching, so callback side effects must stay compatible.
- **Study notes:** Understand sentinel behavior: `added_tv_sec/usec == 0` means immediate expiration path; timeout disabled when list empty.

## `sources/base-system/dbus/bus/expirelist.h`
- **Purpose:** API and lightweight data model for expiration-list utility.
- **Important symbols/config:** `BusExpireItem` timestamp fields, `BusExpireFunc` callback signature, elapsed-time macro `ELAPSED_MILLISECONDS_SINCE`.
- **Dependencies:** dbus core types/list/mainloop headers.
- **Integration role:** Shared header for modules embedding `BusExpireItem` in their own structs.
- **Risks:** Callers must set timestamps correctly and maintain link/item ownership discipline.
- **Study notes:** Macro is floating-point based; callers should avoid precision assumptions for very large intervals.

## `sources/base-system/dbus/bus/main.c`
- **Purpose:** `dbus-daemon` process entrypoint: CLI parsing, context creation, event loop startup/shutdown, signal-driven reload/quit.
- **Important symbols/config:** `main()`, `usage()/version()/introspect()`, UNIX signal pipe machinery (`reload_pipe`, `signal_handler`, `handle_reload_watch`), startup flags (`BUS_CONTEXT_FLAG_*`), options like `--system`, `--session`, `--address`, `--print-address`, `--print-pid`, `--systemd-activation`.
- **Dependencies:** `bus_context_new` lifecycle, SELinux/AppArmor/audit init-shutdown, dbus loop/watch/socket helpers.
- **Integration role:** Bootstraps daemon and bridges OS process semantics (signals/fds/service manager integration) to bus runtime.
- **Risks:** Signal-path robustness is critical; relies on pipe buffering and async-signal-safe behavior. CLI combinations can produce subtle startup behavior differences.
- **Study notes:** Follow startup order: fd sanitization → option parsing → LSM pre-init → context create → signal/watch setup → loop run → orderly shutdown.

## `sources/base-system/dbus/bus/meson.build`
- **Purpose:** Build/install manifest for daemon sources, configs, examples, units, helper binaries.
- **Important symbols/config:** `libdbus_daemon_internal_sources`, conditional source selection (`dir-watch-*`), feature-conditional blocks (`use_systemd`, `use_launchd`, `use_traditional_activation`, `enable_user_session`), static libs and executables (`dbus-daemon`, optional `dbus-daemon-launch-helper`).
- **Dependencies:** Meson options and external deps (`expat`, `threads`, `selinux`, `apparmor`, network libs, adt libs).
- **Integration role:** Determines which runtime features/interfaces exist (by compile options) and where config/examples are installed.
- **Risks:** Build-option mismatches change runtime API surface (e.g., stats/containers/systemd integration), affecting policy expectations and docs.
- **Study notes:** Correlate compile-time options here with `#ifdef` branches in `driver.c`, `selinux.c`, and activation paths.

## `sources/base-system/dbus/bus/org.freedesktop.dbus-session.plist.in`
- **Purpose:** launchd plist template for per-user session bus on macOS.
- **Important symbols/config:** label `org.freedesktop.dbus-session`, socket key `DBUS_LAUNCHD_SESSION_BUS_SOCKET`, program args (`dbus-daemon --nofork --session`).
- **Dependencies:** `@DBUS_DAEMONDIR@` substitution at configure-time; launchd socket activation.
- **Integration role:** Platform-specific service-manager integration for session daemon startup.
- **Risks:** Legacy comments (10.4 OnDemand) indicate historical quirks; misconfigured socket keys break client discovery.
- **Study notes:** Compare with systemd unit templates for analogous activation responsibilities.

## `sources/base-system/dbus/bus/policy.c`
- **Purpose:** Implements policy rule storage, merging, client-policy materialization, and send/receive/own authorization evaluation.
- **Important symbols/config:** `BusPolicyRule`, `BusPolicy`, `BusClientPolicy`, constructors/refcount ops, `bus_policy_create_client_policy()`, `bus_client_policy_check_can_send()/receive()/own()`, optimization pass `bus_client_policy_optimize()`.
- **Dependencies:** Connection credentials/groups, registry/service lookup, dbus hash/list internals, message metadata APIs.
- **Integration role:** Core config-policy enforcement layer used during message routing and name ownership decisions.
- **Risks:** Rule-order semantics (“last matching wins”) are security-critical; wildcard/default handling and requested-reply/eavesdrop interactions are subtle. Non-atomic merge behavior is documented.
- **Study notes:** Trace one authorization path end-to-end with toggles/log outputs to understand why a message is accepted/denied. Pay attention to prefix destination/origin matching and fd-count constraints.

## `sources/base-system/dbus/bus/policy.h`
- **Purpose:** Public internal header for policy model and authorization APIs.
- **Important symbols/config:** rule types (`SEND/RECEIVE/OWN/USER/GROUP`), tristate, `BusPolicyRule` union layout, helper macro `BUS_POLICY_RULE_IS_PER_CLIENT`.
- **Dependencies:** dbus core types and `bus.h`.
- **Integration role:** Defines policy AST and checker interfaces consumed by parser/config and dispatch layers.
- **Risks:** Bitfield-heavy struct; ABI/layout assumptions matter inside the daemon.
- **Study notes:** Use alongside parser code to map XML attributes to concrete rule fields.

## `sources/base-system/dbus/bus/selinux.c`
- **Purpose:** SELinux integration: initialization, SID/context mapping, per-message/per-name checks, AVC/audit/netlink handling.
- **Important symbols/config:** `bus_selinux_pre_init()`, `bus_selinux_full_init()`, `bus_selinux_shutdown()`, `bus_selinux_allows_send()`, `bus_selinux_allows_acquire_service()`, SID table helpers, `bus_selinux_init_connection_id()`. Feature-gated by `HAVE_SELINUX` (and partially `HAVE_LIBAUDIT`).
- **Dependencies:** libselinux AVC APIs, audit subsystem, dbus loop/watch APIs, connection/service/policy utilities.
- **Integration role:** LSM enforcement layer complementing static bus policy and AppArmor.
- **Risks:** Global state (`bus_sid`, AVC netlink watch/fd) requires careful lifecycle handling; failures may degrade policy enforcement if not surfaced correctly. Activation path currently not SELinux-mediated (`activation_entry` shortcut).
- **Study notes:** Distinguish pre-init (kernel enabled check) from full init (AVC setup and bus SID capture). Audit auxdata formatting is important for diagnostics.

## `sources/base-system/dbus/bus/selinux.h`
- **Purpose:** SELinux API declarations for bus modules.
- **Important symbols/config:** lifecycle, capability checks (`allows_send`, `allows_acquire_service`), context append/init, SID table APIs.
- **Dependencies:** dbus hash/connection types and `services.h` types.
- **Integration role:** Boundary between security module and rest of daemon.
- **Risks:** Callers must handle “feature disabled” behavior consistently (many functions no-op/allow).
- **Study notes:** Good checklist for where SELinux decisions are expected in call paths.

## `sources/base-system/dbus/bus/services.c`
- **Purpose:** Implements name registry and ownership queue semantics for well-known bus names.
- **Important symbols/config:** `BusRegistry`, `BusService`, `BusOwner`; key APIs `bus_registry_acquire_service()`, `bus_registry_release_service()`, `bus_registry_ensure()`, `bus_service_add_owner/remove_owner/swap_owner`, lookup/list helpers.
- **Dependencies:** Driver signal emission (`NameOwnerChanged/Acquired/Lost`), activation queue flushing, connection policy, SELinux/AppArmor checks, transaction cancel hooks/rollback.
- **Integration role:** Core of DBus name ownership protocol (`RequestName`, `ReleaseName`) and ownership transitions, including queueing/replacement flags.
- **Risks:** Transactional rollback complexity (cancel/restore hooks, preallocated hash entries) is correctness-critical; ordering errors can desync ownership state and emitted signals. Memory-pool objects and borrowed connection refs require lifetime discipline.
- **Study notes:** Focus on ownership state machine branches in `bus_registry_acquire_service()` and how `DBUS_NAME_FLAG_*` changes behavior; then inspect rollback hooks to understand failure atomicity.

