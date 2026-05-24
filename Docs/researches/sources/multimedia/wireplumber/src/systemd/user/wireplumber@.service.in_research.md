# Research: sources/multimedia/wireplumber/src/systemd/user/wireplumber@.service.in

Source group: `group-026386-603f981c7cb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/src/systemd/user/meson.build`

- **Purpose**: Generates and installs user-level systemd unit files from templates.
- **Important symbols/config**:
  - `configure_file(...)` twice: for `wireplumber.service.in` and `wireplumber@.service.in`.
  - `configuration : systemd_config`: substitution map used for template tokens (notably `@WP_BINARY@` in unit files).
  - `install_dir : systemd_user_unit_dir`: destination for user units.
- **Dependencies**:
  - Meson build system.
  - Variables defined elsewhere: `systemd_config`, `systemd_user_unit_dir`.
  - Input templates in same directory.
- **Integration role**: Build-time bridge from source templates to deployable systemd user units, ensuring runtime paths/options are injected consistently.
- **Risks**:
  - Missing/incorrect `systemd_config` values can produce invalid `ExecStart`.
  - Wrong `systemd_user_unit_dir` causes units not to be discoverable by `systemd --user`.
- **Study notes**:
  - Trace where `systemd_config` is populated to confirm token replacements.
  - Verify install path matches distro/user-unit conventions in parent Meson files.

---

## FILE: `sources/multimedia/wireplumber/src/systemd/user/wireplumber.service.in`

- **Purpose**: Default single-instance WirePlumber user service unit.
- **Important symbols/config**:
  - Unit ordering/binding: `After=pipewire.service dbus.service`, `BindsTo=pipewire.service`.
  - Migration guard: `Conflicts=pipewire-media-session.service`.
  - Hardening: `LockPersonality`, `MemoryDenyWriteExecute`, `NoNewPrivileges`, `SystemCallArchitectures=native`, `SystemCallFilter=@system-service mincore`.
  - Runtime: `ExecStart=@WP_BINARY@`, `Restart=on-failure`, `Slice=session.slice`, `Environment=GIO_USE_VFS=local`.
  - Install hooks: `WantedBy=pipewire.service`, `Alias=pipewire-session-manager.service`.
- **Dependencies**:
  - Requires user `pipewire.service`; references `dbus.service` ordering.
  - Relies on Meson substitution of `@WP_BINARY@`.
  - Depends on systemd user manager features for hardening directives.
- **Integration role**: Standard session manager startup path coupled to PipeWire lifecycle; provides compatibility alias for session-manager naming.
- **Risks**:
  - Tight coupling (`BindsTo`) means PipeWire stop/failure tears down WirePlumber.
  - Hardening/syscall filter may break on unusual platforms/configs if WirePlumber needs blocked syscalls.
  - `WantedBy=pipewire.service` is atypical versus broader targets; activation behavior depends on PipeWire unit relationships.
- **Study notes**:
  - Check how alias is used by downstream tooling/scripts.
  - Validate whether `dbus.service` is consistently meaningful in user-session systemd context on target distros.

---

## FILE: `sources/multimedia/wireplumber/src/systemd/user/wireplumber@.service.in`

- **Purpose**: Templated split-mode service for multiple WirePlumber instances with profile-specific module sets.
- **Important symbols/config**:
  - Instance naming via `%i` in `Description` and `ExecStart=@WP_BINARY@ -p %i`.
  - Unit linkage: `After=pipewire.service`, `BindsTo=pipewire.service`, `Conflicts=pipewire-media-session.service`.
  - Same hardening/restart/session slice/env pattern as non-template unit.
  - Install: `WantedBy=pipewire.service`.
- **Dependencies**:
  - Same core dependencies as single-instance unit.
  - Requires WirePlumber profile names to match `%i` values (e.g., `main`, `policy` as comments indicate).
- **Integration role**: Enables decomposition of policy/session responsibilities into separately managed instances while still lifecycle-bound to PipeWire.
- **Risks**:
  - Misnamed `%i` profile leads to startup failure or incorrect module loading.
  - Multiple instances can introduce resource/contention or policy overlap if profiles are not cleanly separated.
  - Same hardening compatibility concerns as primary service.
- **Study notes**:
  - Follow profile resolution in WirePlumber runtime config to see how `-p %i` maps to files/modules.
  - Compare operational semantics with single-instance unit to understand when split mode is intended.

