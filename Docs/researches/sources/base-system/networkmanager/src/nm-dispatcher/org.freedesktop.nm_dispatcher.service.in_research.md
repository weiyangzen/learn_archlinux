# Research: sources/base-system/networkmanager/src/nm-dispatcher/org.freedesktop.nm_dispatcher.service.in

Source group: `group-004091-b20e46805a5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nm-dispatcher/README.md`
- **Purpose**: High-level description of `nm-dispatcher` as a D-Bus-activated, exit-on-idle helper that runs user-provided dispatcher scripts on NM events.
- **Important config/symbols**: Names service unit `NetworkManager-dispatcher.service`; points to `man 8 NetworkManager-dispatcher`.
- **Dependencies**: Controlled by NetworkManager rather than direct end-user daemon config.
- **Integration role**: Documents contract: users/apps drop scripts into expected directories; NM triggers execution via dispatcher service.
- **Risks**: README is minimal; operational/security behavior details are elsewhere (code/man page), so readers can miss constraints.
- **Study notes**: Use this as orientation, then read `nm-dispatcher.c`, `nm-dispatcher-utils.c`, and D-Bus XML for real behavior.

## FILE: `sources/base-system/networkmanager/src/nm-dispatcher/meson.build`
- **Purpose**: Build/install wiring for dispatcher D-Bus service, policy config, generated D-Bus bindings, utility static lib, and main executable.
- **Important symbols/configuration**:
  - Installs `org.freedesktop.nm_dispatcher.service` into system bus services.
  - Installs `nm-dispatcher.conf` into D-Bus config dir.
  - `gnome.gdbus_codegen('nmdbus-dispatcher', 'nm-dispatcher.xml', ...)`.
  - Builds static `libnm-dispatcher-core` from `nm-dispatcher-utils.c`.
  - Builds `nm-dispatcher` binary in `nm_libexecdir`.
- **Dependencies**: `libnm_dep`, `glib_dep`, plus internal link targets (`libnm_core_aux_extern`, logging/aux libs, `libc_siphash`).
- **Integration role**: Connects source to system-level activation (D-Bus service + policy + binary install path).
- **Risks**: Tight coupling to internal libnm auxiliary libraries and linker scripts; packaging/path mismatches would break activation.
- **Study notes**: Validate distro install paths (`dbus_*_dir`, `nm_libexecdir`) during integration testing.

## FILE: `sources/base-system/networkmanager/src/nm-dispatcher/nm-dispatcher-utils.c`
- **Purpose**: Constructs sanitized environment variables for scripts based on action, connection/device/VPN/DHCP/proxy/IP D-Bus payloads.
- **Important symbols/configuration**:
  - Validation/sanitization: `_is_valid_key`, `_is_valid_line`, `_sanitize_var_name`.
  - Env builders: `_items_add_*`, `construct_proxy_items`, `construct_ip_items`, `construct_device_dhcp_items`.
  - Public API: `nm_dispatcher_utils_construct_envp(...)`.
  - Always sets `NM_DISPATCHER_ACTION`; conditionally sets `CONNECTIVITY_STATE`; carries `PATH`.
- **Dependencies**: GLib/GVariant; libnm utils and API macros (`NMD_*`, `NM_SETTING_*`, IP conversion helpers).
- **Integration role**: Core translation layer from NM internal D-Bus structures to script-facing env contract (`IP4_*`, `IP6_*`, `DHCP*`, `VPN_*`, `CONNECTION_*`).
- **Risks**:
  - Input schema drift in D-Bus payloads can cause missing env vars or request rejection.
  - Env var compatibility hacks (e.g., DHCP option 245 aliasing) reflect fragile ecosystem expectations.
  - Some historical asymmetries (e.g., always setting `IP4_NUM_ROUTES`, not analogous for all IPv6/address cases).
- **Study notes**: Cross-check against script-facing documentation and downstream hooks (cloud-init/dhclient compatibility paths).

## FILE: `sources/base-system/networkmanager/src/nm-dispatcher/nm-dispatcher-utils.h`
- **Purpose**: Declares the dispatcher env-construction entrypoint used by main dispatcher runtime.
- **Important symbols/configuration**: `nm_dispatcher_utils_construct_envp(...)` full signature defines required payload pieces and out-params (`out_iface`, `out_error_message`).
- **Dependencies**: Relies on GLib `GVariant` types and caller memory ownership discipline.
- **Integration role**: Boundary between request handling (`nm-dispatcher.c`) and env assembly logic.
- **Risks**: Large parameter surface increases call-site mismatch risk if method payload evolves.
- **Study notes**: Track this signature when modifying D-Bus method arguments or adding new env exports.

## FILE: `sources/base-system/networkmanager/src/nm-dispatcher/nm-dispatcher.c`
- **Purpose**: Main daemon implementing D-Bus interface, request queueing, script discovery/permission checks, process supervision, timeout handling, and idle shutdown.
- **Important symbols/configuration**:
  - Global runtime state in `GlobalData gl`.
  - Work units: `Request`, per-script `ScriptInfo`.
  - D-Bus methods: `Ping`, `Action`, `Action2` (`_bus_method_call`, `_handle_action`).
  - Script execution control: `script_dispatch`, `dispatch_one_script`, `complete_script`, `complete_request`.
  - Security filters: `check_permissions`, `check_filename`, `check_file`.
  - Wait policy: symlink path ending in `/no-wait.d` -> non-blocking (`script_must_wait`).
  - Timeout: `SCRIPT_TIMEOUT` = 600s; stdout capture capped at 8KiB for device-handler mode.
  - Shutdown/activation flow: `_idle_timeout_restart`, `_bus_release_name` dance for race-safe exit-on-idle.
- **Dependencies**: GLib/GIO main loop + GDBus; POSIX process/signal/syslog APIs; internal NM DBus helpers and utility libs.
- **Integration role**:
  - Receives NM-triggered action payloads over system bus.
  - Builds env (`nm_dispatcher_utils_construct_envp`), finds scripts under NM config/lib dispatcher dirs, executes, returns structured results.
  - Handles old/new method variants (`Action` vs `Action2`) and optional output dict for device handlers.
- **Risks**:
  - Concurrency/ordering complexity (`wait` vs `no-wait`, shared global queue) can hide edge-case races.
  - Script trust boundary is filesystem-based; misconfigured permissions/naming can silently skip expected scripts.
  - Output parsing (`KEY=VALUE`, max 64 lines) for device-handler options may truncate or drop malformed data.
  - Exit-on-idle and name-release logic is subtle; regressions can cause request rejection during shutdown.
- **Study notes**:
  - Trace request lifecycle: `_handle_action` -> find scripts -> dispatch -> watch/timeout -> D-Bus reply.
  - Compare `Action2` output options usage with callers to ensure schema expectations.
  - Review logging behavior in debug vs syslog paths; note potential oddity around shutdown logging branch.

## FILE: `sources/base-system/networkmanager/src/nm-dispatcher/nm-dispatcher.conf`
- **Purpose**: System bus policy restricting ownership and message sending for `org.freedesktop.nm_dispatcher`.
- **Important symbols/configuration**:
  - Root policy allows `own` and `send_destination` for dispatcher bus name.
  - Default policy denies both.
- **Dependencies**: D-Bus daemon policy loading.
- **Integration role**: Enforces privileged control plane so only root can own/call dispatcher service.
- **Risks**: Overly strict by design; if service/user model changes, policy must be updated or service becomes inaccessible.
- **Study notes**: Verify policy install location and effective policy merging on target distro.

## FILE: `sources/base-system/networkmanager/src/nm-dispatcher/nm-dispatcher.xml`
- **Purpose**: D-Bus introspection spec for dispatcher interface (shown here for `Action` method; internal API note).
- **Important symbols/configuration**:
  - Interface `org.freedesktop.nm_dispatcher`.
  - Method `Action` input payload includes action + connection/device/proxy/IP/DHCP/VPN data + debug flag.
  - Output `results` type `a(sus)` (script path, result enum, message).
- **Dependencies**: Used for GDBus codegen and interface registration consistency.
- **Integration role**: Defines method signature contract between NetworkManager core and dispatcher process.
- **Risks**: Marked internal; external consumers should not depend on stability.
- **Study notes**: Source XML shows `Action`; runtime also implements `Action2` (extended output), so inspect generated/related interface definitions for full current contract.

## FILE: `sources/base-system/networkmanager/src/nm-dispatcher/org.freedesktop.nm_dispatcher.service.in`
- **Purpose**: D-Bus activation descriptor for dispatcher service.
- **Important symbols/configuration**:
  - `Name=org.freedesktop.nm_dispatcher`
  - `Exec=@libexecdir@/nm-dispatcher`
  - `User=root`
  - `SystemdService=dbus-org.freedesktop.nm-dispatcher.service`
- **Dependencies**: D-Bus/systemd activation integration; Meson substitution for `@libexecdir@`.
- **Integration role**: Entry point tying bus name requests to root-run dispatcher binary and systemd unit alias.
- **Risks**: Wrong `libexecdir` or unit alias mapping breaks autostart.
- **Study notes**: Confirm generated installed file values in packaged build artifacts.

