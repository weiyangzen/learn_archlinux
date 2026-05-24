# Research: sources/multimedia/pipewire/src/daemon/systemd/user/pipewire-pulse.service.in

Source group: `group-025616-447978ba789d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/daemon/systemd/user/filter-chain.service.in`

**Purpose**
Runs a dedicated PipeWire daemon instance with `-c filter-chain.conf`, likely for filter-graph use cases separate from the main daemon process mode.

**Important symbols/config**
- `ExecStart=@PW_BINARY@ -c filter-chain.conf`: binary path is injected at build time.
- Ordering/lifecycle:
  - `After=pipewire.service pipewire-session-manager.service`
  - `BindsTo=pipewire.service` (stops with main PipeWire service).
- Hardening:
  - `LockPersonality`, `MemoryDenyWriteExecute`, `NoNewPrivileges`, `RestrictNamespaces`
  - `SystemCallArchitectures=native`
  - `SystemCallFilter=@system-service`
- `Restart=on-failure`, `Slice=session.slice`.

**Dependencies**
- Depends operationally on `pipewire.service`; also ordered after session manager unit.
- Installed with `Also=pipewire.socket`, `WantedBy=default.target`.

**Integration role**
Acts as an auxiliary user service in the PipeWire systemd user-unit set, sharing binary path templating with other units.

**Risks**
- Tight coupling via `BindsTo` can cause cascading stop behavior.
- Security profile may block unusual plugin behavior if extra namespaces/syscalls are needed.
- Assumes `filter-chain.conf` is discoverable in runtime config paths.

**Study notes**
- Confirm where `filter-chain.conf` is expected to come from in packaging/runtime config.
- Compare with main service hardening deltas when debugging failures.

---

## `sources/multimedia/pipewire/src/daemon/systemd/user/meson.build`

**Purpose**
Build/install logic for PipeWire user-level systemd units and sockets.

**Important symbols/config**
- `dependency('systemd', required : get_option('systemd-user-service'))`
  - If missing and not required, `subdir_done()` skips all unit installation.
- Unit install dir resolution:
  - default from `systemduserunitdir`
  - override via `-Dsystemd-user-unit-dir=...`.
- Installs socket units directly:
  - `pipewire.socket`, `pipewire-pulse.socket`.
- Template substitutions via `configuration_data()`:
  - `PW_BINARY`, `PW_PULSE_BINARY` from `pipewire_bindir`.
  - `PW_SERVICE_REQS` includes `dbus.service ` only if `-Ddbus=enabled`.
- Generates/install service units from `.in` templates:
  - `pipewire.service`, `pipewire-pulse.service`, `filter-chain.service`.

**Dependencies**
- Meson + systemd pkg-config variables.
- Build options: `systemd-user-service`, `systemd-user-unit-dir`, `dbus`.

**Integration role**
Central glue between compile-time options and runtime unit definitions.

**Risks**
- Wrong unit dir override can install units where user systemd won’t load them.
- Conditional `dbus.service` requirement changes service startup semantics across builds.
- Placeholder expansion errors would break unit startup.

**Study notes**
- Track distro defaults for Meson options; behavior differs if `dbus` is auto/disabled.
- Verify generated unit files in build artifacts when troubleshooting startup dependencies.

---

## `sources/multimedia/pipewire/src/daemon/systemd/user/pipewire-pulse.service.in`

**Purpose**
Runs PipeWire’s PulseAudio-compatible server process in user session.

**Important symbols/config**
- `Requires=pipewire-pulse.socket`: enforces socket presence before service start.
- `ConditionUser=!root`: prevents root-user activation.
- `Wants/After=pipewire.service pipewire-session-manager.service`.
- `BindsTo=pipewire.service`: tied to core daemon lifecycle.
- `Conflicts=pulseaudio.service`: avoids competing PulseAudio server.
- `ExecStart=@PW_PULSE_BINARY@`.
- Hardening same profile as `filter-chain` (`RestrictNamespaces` included).
- `Restart=on-failure`, `Slice=session.slice`.

**Dependencies**
- Socket unit: `pipewire-pulse.socket`.
- Core PipeWire service + session manager unit.
- Generated binary path from Meson config.

**Integration role**
Provides PulseAudio protocol endpoint backed by PipeWire, coordinated with socket activation and conflict handling.

**Risks**
- Conflict rules can disrupt systems still expecting classic PulseAudio units.
- If socket unit is disabled/misconfigured, manual service starts fail by design (`Requires`).

**Study notes**
- Comments document intentional UX behavior for `systemctl --user start` flows; keep when modifying semantics.
- Check interaction with distro session manager naming.

---

## `sources/multimedia/pipewire/src/daemon/systemd/user/pipewire-pulse.socket`

**Purpose**
Socket-activation endpoint for PipeWire PulseAudio compatibility server.

**Important symbols/config**
- `ListenStream=%t/pulse/native`: per-user runtime socket path.
- `Priority=6`.
- `ConditionUser=!root`.
- `Conflicts=pulseaudio.socket`.

**Dependencies**
- Activated by user systemd socket target (`WantedBy=sockets.target`).
- Paired service: `pipewire-pulse.service` (via service `Requires` and socket-service relation).

**Integration role**
Ensures clients can connect via PulseAudio-native socket and trigger/route to PipeWire pulse server.

**Risks**
- Socket path conflict with other PulseAudio providers.
- Root-disabled condition may surprise admin-run test scenarios.

**Study notes**
- `%t` expands to user runtime dir; verify runtime dir permissions when diagnosing connection failures.

---

## `sources/multimedia/pipewire/src/daemon/systemd/user/pipewire.service.in`

**Purpose**
Primary PipeWire user daemon service unit template.

**Important symbols/config**
- `Requires=pipewire.socket @PW_SERVICE_REQS@`:
  - always requires `pipewire.socket`
  - may additionally require `dbus.service` (Meson-injected).
- `ConditionUser=!root`.
- `ExecStart=@PW_BINARY@`.
- Hardening:
  - `LockPersonality`, `MemoryDenyWriteExecute`, `NoNewPrivileges`
  - `SystemCallArchitectures=native`
  - `SystemCallFilter=@system-service mincore` (explicit extra syscall allowance).
- `Restart=on-failure`, `Slice=session.slice`.

**Dependencies**
- Socket unit `pipewire.socket`.
- Optional DBus dependency from build-time option.

**Integration role**
Core service around which `pipewire-pulse` and `filter-chain` units are ordered/bound.

**Risks**
- Build-time DBus toggle changes runtime unit dependency graph.
- Missing `RestrictNamespaces` (present in other units) reflects differing security/runtime needs; inconsistency may matter for audits.
- `mincore` exception suggests syscall policy sensitivity.

**Study notes**
- Compare generated unit across builds with/without DBus enabled.
- Investigate why `mincore` is explicitly whitelisted only here.

---

## `sources/multimedia/pipewire/src/daemon/systemd/user/pipewire.socket`

**Purpose**
Defines PipeWire core user sockets for client and manager connections.

**Important symbols/config**
- `ListenStream=%t/pipewire-0`
- `ListenStream=%t/pipewire-0-manager`
- `Priority=6`
- `ConditionUser=!root`
- `WantedBy=sockets.target`

**Dependencies**
- Consumed by `pipewire.service` (`Requires=pipewire.socket`).

**Integration role**
Enables socket activation and stable per-user endpoints for PipeWire IPC.

**Risks**
- Endpoint naming/path assumptions (`pipewire-0*`) can clash with nonstandard setups.
- Root-disabled behavior may affect service validation outside normal user sessions.

**Study notes**
- When debugging startup, verify both socket nodes are created in `%t`.
- Service comments indicate socket-first startup is an intentional design choice.

