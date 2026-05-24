# Research: sources/desktop/flatpak/system-helper/org.freedesktop.Flatpak.SystemHelper.service.in

Source group: `group-009718-d3dc660d1489`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/flatpak/system-helper/flatpak-system-helper.c`
- **Purpose:** Main privileged D-Bus helper daemon for system-wide Flatpak operations (deploy/install/uninstall/configure/update/prune/summary/triggers), including pull lifecycle and revokefs handoff.
- **Important symbols/configuration:**
  - Globals: `authority`, `helper`, `main_loop`, `name_owner_id`, `cache_dirs_in_use`, `on_session_bus`, `disable_revokefs`, `no_idle_exit`.
  - Pull state: `OngoingPull` (tracks caller UID, source cache dir, revokefs subprocess, sockets, cancellable, caller bus name watch).
  - Idle behavior: `IDLE_TIMEOUT_SECS` + `schedule_idle_callback()` auto-unowns D-Bus name when idle.
  - Authorization: `flatpak_authorize_method_handler()` maps each D-Bus method to a polkit action ID and checks `no-interaction` flags.
  - Startup flags: `--replace`, `-v`, `--ostree-verbose`, `--session`, `--no-idle-exit`, `--version`; `umask(022)` and optional `FLATPAK_DISABLE_REVOKEFS`.
- **Dependencies:** GLib/GIO/GDBus, Polkit, libostree, Flatpak internal dir/repo/image/progress utilities, Linux syscalls (`socketpair`, `pipe2`, `chown`, `setuid/setgid`, etc.), external `revokefs-fuse` helper binary.
- **Integration role:** Runtime bridge between unprivileged Flatpak clients and privileged system repo mutation; exported as `org.freedesktop.Flatpak.SystemHelper` skeleton and method handlers.
- **Risks/edge cases:**
  - Concurrency complexity around `cache_dirs_in_use` with mixed `NULL`/`OngoingPull*` values; callback paths must tolerate transient states.
  - Security-critical flow depends on strict UID matching (`get_connection_uid`) and digest checks for OCI local child registries.
  - revokefs subprocess/socket lifecycle is fragile under abrupt exits; code force-kills on shutdown failure.
  - `on_session_bus` mode bypasses polkit (test-only); misuse outside test context would be dangerous.
- **Study notes:** Follow call chains in `flatpak_dir_*` APIs for actual repo mutation semantics; inspect generated D-Bus interface (`flatpak-dbus-generated.h`) and `revokefs-fuse` implementation for full trust boundary understanding.

### FILE: `sources/desktop/flatpak/system-helper/flatpak-system-helper.h`
- **Purpose:** Defines stable D-Bus identity constants for the helper.
- **Important symbols/configuration:** `FLATPAK_SYSTEM_HELPER_BUS_NAME`, `FLATPAK_SYSTEM_HELPER_PATH`, `FLATPAK_SYSTEM_HELPER_INTERFACE`.
- **Dependencies:** Consumed by helper daemon and likely clients/generated stubs.
- **Integration role:** Single source of truth for bus name/path/interface strings.
- **Risks:** Constant mismatch with service or D-Bus config would break activation.
- **Study notes:** Verify these constants match `.service`, `.conf`, and generated D-Bus XML/stubs.

### FILE: `sources/desktop/flatpak/system-helper/flatpak-system-helper.service.in`
- **Purpose:** systemd unit template for D-Bus-activated system helper.
- **Important symbols/configuration:** `BusName=org.freedesktop.Flatpak.SystemHelper`, `ExecStart=@libexecdir@/flatpak-system-helper`, `Type=dbus`, idle I/O scheduling class.
- **Dependencies:** systemd + substituted Meson paths (`@libexecdir@`, `@localstatedir@`).
- **Integration role:** Provides process lifecycle under systemd when bus name is requested.
- **Risks:** Incorrect environment (`XDG_DATA_DIRS`) can affect metadata/export discovery behavior.
- **Study notes:** Compare with D-Bus service file for activation path and ownership expectations.

### FILE: `sources/desktop/flatpak/system-helper/flatpak.conf.in`
- **Purpose:** sysusers template to provision dedicated helper account.
- **Important symbols/configuration:** `u @SYSTEM_HELPER_USER@ - "Flatpak system helper" -`.
- **Dependencies:** systemd-sysusers at install/boot time.
- **Integration role:** Ensures revokefs/backend file ownership can run under constrained service user model.
- **Risks:** Missing user creation breaks code paths that require `SYSTEM_HELPER_USER` lookup/chown.
- **Study notes:** Cross-check Meson option `system_helper_user` and runtime `check_for_system_helper_user()`.

### FILE: `sources/desktop/flatpak/system-helper/meson.build`
- **Purpose:** Build/install orchestration for helper binary plus D-Bus/systemd/polkit/sysusers artifacts.
- **Important symbols/configuration:**
  - Builds `flatpak-system-helper` with deps: appstream/json-glib/libflatpak/libostree/polkit/libglnx.
  - Installs generated files: systemd unit, D-Bus system service, polkit rules/policy, sysusers config.
  - Uses substitutions: `service_conf_data`, `privileged_group`, `system_helper_user`.
- **Dependencies:** Meson options (`libexecdir`, `systemdsystemunitdir`, `dbus_config_dir`, `sysusersdir`, etc.) and i18n merge for policy.
- **Integration role:** Ties code + policy/runtime config into deployable system package.
- **Risks:** Packaging-time option mismatches can weaken policy intent (wrong privileged group/user/paths).
- **Study notes:** Inspect top-level Meson options/defaults to understand distro behavior variance.

### FILE: `sources/desktop/flatpak/system-helper/org.freedesktop.Flatpak.SystemHelper.conf`
- **Purpose:** D-Bus daemon policy for system helper service.
- **Important symbols/configuration:**
  - Only `root` may own `org.freedesktop.Flatpak.SystemHelper`.
  - Default policy allows any sender to call helper + Introspectable + Peer interfaces.
- **Dependencies:** D-Bus daemon policy engine.
- **Integration role:** Enforces bus-name ownership while delegating caller authorization to polkit in-process.
- **Risks:** Broad send permissions are intentional; security relies on correct helper-side authorization checks.
- **Study notes:** Review with `flatpak_authorize_method_handler()` to validate complete method coverage.

### FILE: `sources/desktop/flatpak/system-helper/org.freedesktop.Flatpak.SystemHelper.service.in`
- **Purpose:** D-Bus service activation template for the helper.
- **Important symbols/configuration:** `Name=org.freedesktop.Flatpak.SystemHelper`, `Exec=@libexecdir@/flatpak-system-helper@extraargs@`, `SystemdService=flatpak-system-helper.service`, `User=root`.
- **Dependencies:** D-Bus service activation + systemd bridging.
- **Integration role:** Connects bus activation request to systemd-managed root service.
- **Risks:** `@extraargs@` misuse could alter runtime behavior; must be packaging-controlled.
- **Study notes:** Confirm consistency with systemd unit and compile-time substitutions.

### FILE: `sources/desktop/flatpak/system-helper/org.freedesktop.Flatpak.policy.in`
- **Purpose:** Polkit action catalog and defaults for Flatpak system operations.
- **Important symbols/configuration:**
  - Action IDs include install/update/uninstall/configure/modify-repo/appstream/metadata and parental-control overrides.
  - Uses `allow_active=yes` for unattended-safe update paths (`app-update`, `runtime-update`, metadata/appstream updates).
  - Uses implication chains (`org.freedesktop.policykit.imply`) to collapse repeated prompts.
- **Dependencies:** polkitd action database; optional localization via Meson `i18n.merge_file`.
- **Integration role:** Policy contract consumed by helper authorization mapping.
- **Risks:** Changing defaults can break unattended updates or over-broaden privilege; implication graph affects effective access.
- **Study notes:** Validate one-to-one mapping with `flatpak_authorize_method_handler()` action selection logic and `no-interaction` behavior.

### FILE: `sources/desktop/flatpak/system-helper/org.freedesktop.Flatpak.rules.in`
- **Purpose:** JavaScript polkit rules for dynamic authorization shortcuts.
- **Important symbols/configuration:**
  - Grants unconditional `YES` for selected actions when subject is active+local and in `@privileged_group@`.
  - Forces `AUTH_ADMIN` for `org.freedesktop.Flatpak.override-parental-controls`.
- **Dependencies:** polkit JS rule engine and substituted `@privileged_group@`.
- **Integration role:** Refines default `.policy` behavior for local admin-like users.
- **Risks:** Group membership becomes high-impact security boundary; incorrect group configuration can silently overgrant.
- **Study notes:** Check distro defaults for `privileged_group` and interaction with wheel/sudo/admin conventions.

