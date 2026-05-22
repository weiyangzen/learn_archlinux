# Research: sources/arch-packaging/packages/sudo/sudo_logsrvd.service

## Purpose
Systemd unit for running sudo central log server daemon (`sudo_logsrvd`).

## Important symbols/config
- Unit metadata:
  - `Description=Sudo central log server`
  - Documentation links to manpages and upstream docs
  - `After=network.target auditd.service`
- Service settings:
  - `ExecStart=/usr/bin/sudo_logsrvd -n`
  - `KillMode=process`
  - `Type=exec`
- Install target: `WantedBy=multi-user.target`

## Dependencies
- Requires systemd, network readiness, and installed `sudo_logsrvd` binary.
- Shipped via `PKGBUILD` local source install step.

## Integration role
Provides optional centralized sudo I/O/event logging capability in environments aggregating audit data.

## Risks
- Starts after network target, but remote log destination readiness is still operationally external.
- Service hardening directives are minimal; security posture depends on daemon defaults/system policy.

## Study notes
- Comment in `PKGBUILD` notes service file provenance from an EL8 RPM, indicating downstream adaptation.
