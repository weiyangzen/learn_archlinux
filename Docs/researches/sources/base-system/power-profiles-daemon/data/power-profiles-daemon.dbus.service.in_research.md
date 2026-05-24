# Research: sources/base-system/power-profiles-daemon/data/power-profiles-daemon.dbus.service.in

Source group: `group-004360-47d300fd3683`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/power-profiles-daemon/data/codespell.cfg`

- **Purpose**: Project-local `codespell` configuration for typo linting.
- **Important symbols/config**:
  - `builtin = clear,informal,en-GB_to_en-US`: enables selected built-in dictionaries/transforms.
  - `skip = ... ,data/codespell.cfg`: excludes generated/binary/localization/vendor paths and this config itself.
  - `ignore-words-list = optin`: explicitly allows `optin` (avoids false positive).
- **Dependencies**: `codespell` tool in developer/CI workflows.
- **Integration role**: Keeps spelling checks useful by reducing noise from irrelevant files and accepted terms.
- **Risks**: Over-broad `skip` patterns (`build*`, `subprojects`) can hide real typos; ignored words can mask genuine mistakes if reused incorrectly.
- **Study notes**: Good example of balancing strict linting with practical exclusions.

---

## `sources/base-system/power-profiles-daemon/data/meson.build`

- **Purpose**: Build/install recipe for runtime service metadata (systemd unit, D-Bus config/service files, polkit policy).
- **Important symbols/config**:
  - `configure_file(...)` generates `power-profiles-daemon.service` from template with `libexecdir`.
  - `foreach name, _: bus_names` generates per-bus-name:
    - D-Bus bus policy conf (`name + '.conf'`)
    - D-Bus service activation file (`name + '.service'`)
  - `xmllint` conditional test validates `power-profiles-daemon.policy`.
  - `install_data(polkit_policy, install_dir: polkit_policy_directory)` installs policy.
- **Dependencies**:
  - Meson variables defined elsewhere: `bus_names`, `libexecdir`, `systemd_system_unit_dir`, `dbusconfdir`, `dbusservicedir`, `polkit_policy_directory`, `xmllint`.
  - External runtime stacks: systemd, D-Bus, polkit.
- **Integration role**: Central wiring point that turns `.in` templates into installable system integration artifacts.
- **Risks**: Mis-set install dirs or `bus_names` mismatch can break activation/permissions; `xmllint` check is optional (only if found), so malformed XML could slip through in some environments.
- **Study notes**: The `bus_names` loop suggests multi-name D-Bus compatibility/aliasing controlled at higher-level Meson config.

---

## `sources/base-system/power-profiles-daemon/data/power-profiles-daemon.dbus.conf.in`

- **Purpose**: D-Bus daemon policy template controlling ownership and message access for the service name/interface.
- **Important symbols/config**:
  - `<allow own="@dbus_name@"/>` under `user="root"`: only root may own the bus name.
  - Default policy allows anyone to send to:
    - `@dbus_iface@`
    - standard interfaces: `Introspectable`, `Properties`, `Peer`.
- **Dependencies**:
  - Templated vars `@dbus_name@`, `@dbus_iface@` provided by Meson.
  - D-Bus system bus policy loading.
- **Integration role**: Enforces ownership boundary while keeping client-side API reachable.
- **Risks**: Broad default send permissions mean authorization must be enforced at daemon/polkit level; template substitution errors could mis-scope access.
- **Study notes**: Common split pattern: permissive D-Bus transport policy + privileged operation checks in polkit.

---

## `sources/base-system/power-profiles-daemon/data/power-profiles-daemon.dbus.service.in`

- **Purpose**: D-Bus service activation descriptor template.
- **Important symbols/config**:
  - `Name=@dbus_name@`
  - `Exec=/bin/false`
  - `User=root`
  - `SystemdService=power-profiles-daemon.service`
- **Dependencies**:
  - D-Bus daemon activation behavior.
  - systemd unit named `power-profiles-daemon.service`.
- **Integration role**: Redirects D-Bus activation to systemd-managed service rather than direct process launch.
- **Risks**: If systemd unit name/path diverges, activation fails; `Exec=/bin/false` intentionally blocks non-systemd launch path, so systemd dependency is strict.
- **Study notes**: This is a systemd-activation bridge pattern; D-Bus file exists primarily for name mapping and delegation.

---

## `sources/base-system/power-profiles-daemon/data/power-profiles-daemon.policy`

- **Purpose**: Polkit policy declarations for privileged power profile operations.
- **Important symbols/config**:
  - Actions:
    - `...switch-profile`
    - `...hold-profile`
    - `...configure-action`
    - `...configure-battery-aware`
  - Defaults for all actions:
    - `allow_any = no`
    - `allow_inactive = no`
    - `allow_active = yes`
- **Dependencies**: polkit daemon/rules engine; daemon must request these action IDs.
- **Integration role**: Authorization layer for operations exposed over D-Bus.
- **Risks**: `allow_active=yes` for all listed actions may be broader than some deployments want; description text for `configure-battery-aware` is generic (“Configure action”), hinting minor metadata inconsistency.
- **Study notes**: Policy is session-oriented: active local users are allowed by default without extra admin prompt in baseline config.

---

## `sources/base-system/power-profiles-daemon/data/power-profiles-daemon.service.in`

- **Purpose**: systemd unit template defining daemon startup, conflicts, restart behavior, state dir, and hardening.
- **Important symbols/config**:
  - `Type=dbus`, `BusName=org.freedesktop.UPower.PowerProfiles`
  - `ExecStart=@libexecdir@/power-profiles-daemon`
  - Service conflicts with alternative power managers (`tuned`, `tlp`, `auto-cpufreq`, `system76-power`).
  - Extensive sandboxing/hardening: capability bounding, private namespaces/devices/tmp/network/users, syscall filters, strict filesystem protections, etc.
  - `StateDirectory=power-profiles-daemon` for persistent state.
- **Dependencies**:
  - systemd features for hardening directives.
  - Correct `@libexecdir@` substitution by Meson.
  - D-Bus name availability.
- **Integration role**: Primary runtime contract for daemon lifecycle and security posture on host systems.
- **Risks**:
  - Duplicate directives appear (`MemoryDenyWriteExecute` and `RestrictRealtime` set twice with different boolean styles); systemd uses last assignment semantics, which can confuse maintainers.
  - Aggressive lockdown (`ProtectSystem=strict`, syscall filters, `PrivateUsers`) can break functionality if daemon later needs broader access.
  - `After=multi-user.target display-manager.target` is unusual for many services and may affect startup ordering expectations.
- **Study notes**: Strong hardening profile indicates security-first deployment; any functional expansion likely requires coordinated unit permission updates.

