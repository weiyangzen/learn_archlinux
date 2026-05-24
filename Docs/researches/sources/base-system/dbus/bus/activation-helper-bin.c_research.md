# Research: sources/base-system/dbus/bus/activation-helper-bin.c

Source group: `group-001407-5bb65f31c7fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/dbus/bus/.gitignore`
- **Purpose:** Ignores generated bus artifacts (binaries, unit files, rendered configs, helper/test executables) from build/configure steps.
- **Important entries:** `dbus-daemon*`, `session.conf`, `system.conf`, `dbus.service/socket`, `systemd-user/*`, `sysusers.d/dbus.conf`, test bus launchers.
- **Integration role:** Keeps source tree clean while CMake emits configured files into this subtree.
- **Risks:** If new generated files are not added, contributors may accidentally commit build output.
- **Study notes:** Useful inventory of expected generated/installable runtime files.

### FILE: `sources/base-system/dbus/bus/CMakeLists.txt`
- **Purpose:** Build/install orchestration for bus daemon, helper tools, config templates, service files, and systemd units.
- **Important symbols/config:** `DBUS_BUS_ENABLE_INOTIFY/KQUEUE`, `DBUS_ENABLE_STATS`, `ENABLE_TRADITIONAL_ACTIVATION`, `DBUS_BUS_ENABLE_SYSTEMD`, `DBUS_ENABLE_USER_SESSION`, `DBUS_SERVICE`.
- **Dependencies:** Core internal libs (`DBUS_INTERNAL_LIBRARIES`), Expat (`EXPAT_LIBRARIES`), platform conditionals (`WIN32`, `MSVC`).
- **Integration role:** Defines `dbus-daemon-internal` static lib, `dbus-daemon` executable, optional `dbus-daemon-launch-helper`, install paths for service/config/unit files.
- **Risks:** Build behavior varies heavily by options/platform; missing option alignment can silently disable activation/systemd paths.
- **Study notes:** Start here to map which source files are compiled for a given feature matrix.

### FILE: `sources/base-system/dbus/bus/activation-exit-codes.h`
- **Purpose:** Internal contract of numeric exit codes used by launch helper and interpreted by daemon-side spawn handling.
- **Important symbols:** `BUS_SPAWN_EXIT_CODE_*` constants (OOM, config invalid, setup failed, service not found, exec failed, etc.).
- **Integration role:** Shared by helper binary and activation manager to preserve semantic error mapping across process boundary.
- **Risks:** Numeric drift or mismatch would misclassify failures.
- **Study notes:** Treat as ABI-like internal enum even though not public API.

### FILE: `sources/base-system/dbus/bus/activation-helper-bin.c`
- **Purpose:** Thin CLI/setuid-helper entrypoint around `run_launch_helper`.
- **Important symbols:** `convert_error_to_exit_code()`, `main()` arg check (`service.to.activate`), DBus error-name to exit-code mapping.
- **Dependencies:** `activation-helper.h`, `activation-exit-codes.h`, DBus error API.
- **Integration role:** Converts internal DBus errors into stable numeric statuses consumed by daemon spawn logic.
- **Risks:** `--help`/bad-arg path exits `0`; callers must not treat this as successful activation.
- **Study notes:** Keep mapping synchronized with `activation.c:handle_servicehelper_exit_error()`.

### FILE: `sources/base-system/dbus/bus/activation-helper.c`
- **Purpose:** Security-sensitive helper implementation for system activation under target user.
- **Important symbols/config:** `clear_environment()`, `check_permissions()`, `check_bus_name()`, `get_correct_parser()`, `launch_bus_name()`, `switch_user()`, `exec_for_correct_user()`, `run_launch_helper()`.
- **Dependencies:** Config parser, desktop-service parser, DBus validation/shell/sysdeps, POSIX user/group APIs.
- **Integration role:** Reads system config and `.service` metadata, validates invoker/setuid state, drops to service user, `execv()` target command.
- **Risks:** Privilege transition code path is high impact; depends on strict env clearing, user checks, and service file validation.
- **Study notes:** `ACTIVATION_LAUNCHER_TEST` alters security checks for tests; ensure no test-mode assumptions leak to production.

### FILE: `sources/base-system/dbus/bus/activation-helper.h`
- **Purpose:** Public-internal declaration for helper core routine.
- **Important symbols:** `dbus_bool_t run_launch_helper(const char*, DBusError*)`.
- **Integration role:** Allows helper CLI wrapper and tests to call shared implementation.
- **Risks:** Minimal; contract stability matters for helper binary behavior.
- **Study notes:** Single-entry API by design to constrain security-sensitive surface area.

### FILE: `sources/base-system/dbus/bus/activation.c`
- **Purpose:** Full activation subsystem: service cache, pending activation lifecycle, spawning/systemd handoff, timeout/failure signaling.
- **Important symbols/config:** `BusActivation`, `BusActivationEntry`, `BusPendingActivation`; `bus_activation_reload/new/activate_service`; `ENABLE_TRADITIONAL_ACTIVATION`; systemd path via `SystemdService`.
- **Dependencies:** Config/service parsing, dispatch/transactions, registry, spawn babysitter, timeout loop, AppArmor label propagation.
- **Integration role:** Bridges incoming activation requests with policy checks, process/systemd start, pending reply tracking, and error fanout.
- **Risks:** Complex state machine (hash tables + timeouts + transaction cancel hooks) can leak/stale entries on edge errors; races around file mtime and duplicate services are explicitly noted in comments.
- **Study notes:** Key behavior split: systemd activation signal path vs traditional spawn/helper path; environment sanitization for activated children is centralized here.
- **Study notes:** Embedded tests at bottom validate service-directory reload semantics (add/remove/update, OOM behavior).

### FILE: `sources/base-system/dbus/bus/activation.h`
- **Purpose:** API for activation subsystem used by bus core/dispatch/security paths.
- **Important symbols:** constructors/reload/refcount, activation trigger, pending completion hooks, service listing, systemd failure callback.
- **Integration role:** Defines daemon-facing activation contract independent from implementation details.
- **Risks:** API surface includes transaction-coupled calls; misuse can desync pending activation state.
- **Study notes:** `bus_activation_entry_get_assumed_apparmor_label()` ties activation metadata to security mediation.

### FILE: `sources/base-system/dbus/bus/apparmor.c`
- **Purpose:** AppArmor mediation for service ownership, message send/receive, and eavesdropping checks.
- **Important symbols/config:** `apparmor_enabled`, config modes (`disabled/enabled/required`), `BusAppArmorConfinement`, init/shutdown, `bus_apparmor_allows_*`.
- **Dependencies:** `libapparmor` (`aa_is_enabled`, `aa_getcon`, `aa_query_label`, `aa_getpeercon`), optional `libaudit`, bus connection/context/activation.
- **Integration role:** Security gate inside message routing and name acquisition; also emits audit/syslog records with detailed metadata.
- **Risks:** Policy query failures affect message flow; complain-mode handling intentionally allows with audit, which can surprise hard-deny expectations.
- **Study notes:** Query blob format is strict (NUL-separated fields + class bytes); changes need careful compatibility checks.

### FILE: `sources/base-system/dbus/bus/apparmor.h`
- **Purpose:** Interface for AppArmor lifecycle and authorization checks.
- **Important symbols:** `bus_apparmor_pre_init/full_init`, confinement ref/unref/init, `allows_acquire_service/send/eavesdropping`.
- **Integration role:** Consumed by bus core and connection setup for per-connection confinement context.
- **Risks:** Caller must pass consistent message metadata; incorrect inputs degrade policy decisions.
- **Study notes:** Header captures the security decision points to trace in bus message path.

### FILE: `sources/base-system/dbus/bus/audit.c`
- **Purpose:** Audit subsystem glue (mainly libaudit integration) and capability-aware daemon user switching when built with libaudit.
- **Important symbols/config:** `bus_audit_init/get_fd/shutdown`; `_dbus_change_to_daemon_user()` override under `HAVE_LIBAUDIT`.
- **Dependencies:** `libaudit`, `libcap-ng`, DBus userdb/sysdeps.
- **Integration role:** Enables SELinux/AppArmor modules to emit kernel audit records; preserves `CAP_AUDIT_WRITE` when dropping privileges.
- **Risks:** Capability/drop-user path is security critical; subtle platform/libcap behavior differences matter.
- **Study notes:** Includes workaround for old libcap-ng fd leak by forcing CLOEXEC on low-numbered fds.

### FILE: `sources/base-system/dbus/bus/audit.h`
- **Purpose:** Declares audit lifecycle functions.
- **Important symbols:** `bus_audit_init()`, `bus_audit_get_fd()`, `bus_audit_shutdown()`.
- **Integration role:** Shared by security modules (`apparmor.c`/`selinux.c`) and bus startup/shutdown.
- **Risks:** None beyond correct init ordering.
- **Study notes:** Minimal surface intentionally keeps audit coupling low.

### FILE: `sources/base-system/dbus/bus/bus.c`
- **Purpose:** Core daemon context lifecycle: config load/reload, servers/watchers, connection admission, security checks, startup/shutdown sequencing.
- **Important symbols/config:** `BusContext`; `process_config_first_time_only/every_time/postinit`; `bus_context_new/reload_config/unref`; limit getters; logging helpers; `bus_context_check_security_policy`.
- **Dependencies:** Activation, policy, dispatch, registry, containers, SELinux/AppArmor/audit, dir-watch, DBus server/mainloop internals.
- **Integration role:** Central orchestrator wiring all subsystems and applying config-derived limits/mechanisms at runtime.
- **Risks:** Initialization order is critical (daemonize, drop privileges, audit init, LSM init, policy/postinit). Reload can partially apply under OOM per comment.
- **Study notes:** Security policy path combines LSM checks + bus policy + queue limits + reply-tracking; this is the key enforcement chain.
- **Study notes:** Watch toggling guards against excessive incomplete connections (DoS control).

### FILE: `sources/base-system/dbus/bus/bus.h`
- **Purpose:** Primary internal API/type declarations for daemon context and subsystem coordination.
- **Important symbols:** forward-declared core structs; `BusLimits`; `BusContextFlags`; context APIs (init/reload/log/security checks/getters).
- **Integration role:** Shared contract across most bus modules.
- **Risks:** Broad inclusion makes it easy to create tight coupling; refcount/lifecycle assumptions must stay consistent.
- **Study notes:** `BusLimits` fields map directly to runtime throttling and are key when studying resource-exhaustion behavior.

### FILE: `sources/base-system/dbus/bus/config-loader-expat.c`
- **Purpose:** XML config file loader using Expat, bridging parser callbacks to `BusConfigParser`.
- **Important symbols:** `ExpatParseContext`; handlers `expat_StartElementHandler`, `expat_EndElementHandler`, `expat_CharacterDataHandler`; `bus_config_load()`.
- **Dependencies:** Expat API, DBus string/file helpers, config parser engine.
- **Integration role:** Entry point for loading top-level and included bus config XML files.
- **Risks:** Expat error propagation is manual (`context.failed`), so callback failure handling must remain consistent.
- **Study notes:** Explicit hash-salt behavior documents trusted-config assumption and early-boot entropy tradeoff.

### FILE: `sources/base-system/dbus/bus/config-parser-common.c`
- **Purpose:** Shared mapping between XML element names and internal enum tags.
- **Important symbols:** `bus_config_parser_element_name_to_type()`, `bus_config_parser_element_type_to_name()`.
- **Dependencies:** `config-parser-common.h`, string compare.
- **Integration role:** Normalizes token handling across parser implementations.
- **Risks:** Missing/incorrect mappings silently classify tags as `ELEMENT_NONE`, causing parse errors or ignored semantics.
- **Study notes:** Includes key tags for security and behavior (`policy`, `limit`, `selinux`, `apparmor`, service dir directives).

### FILE: `sources/base-system/dbus/bus/config-parser-common.h`
- **Purpose:** Defines `ElementType` enum and mapping function prototypes for config parsing.
- **Important symbols:** `ElementType` values for all supported XML nodes (`busconfig`, `listen`, `policy`, `servicedir`, `apparmor`, etc.).
- **Integration role:** Central parser vocabulary shared by config loaders/parsers.
- **Risks:** Enum changes require synchronized updates to string mapping and parser logic.
- **Study notes:** `ELEMENT_CONFIGTYPE` naming avoids Windows macro collision (`ELEMENT_TYPE`).

