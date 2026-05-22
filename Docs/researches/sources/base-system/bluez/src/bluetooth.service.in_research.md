# Research: sources/base-system/bluez/src/bluetooth.service.in

## Purpose
Systemd unit template for `bluetoothd` service, including capability set and sandbox hardening directives.

## Important symbols/config
- Service identity: `Type=dbus`, `BusName=org.bluez`, `ExecStart=@PKGLIBEXECDIR@/bluetoothd`.
- Privileges/caps: `CapabilityBoundingSet=CAP_NET_RAW CAP_NET_ADMIN CAP_NET_BIND_SERVICE`.
- Hardening: `ProtectSystem=strict`, `ProtectHome=true`, `PrivateTmp=true`, `NoNewPrivileges=true`, `MemoryDenyWriteExecute=true`, `RestrictRealtime=true`, plus kernel/control-group protections.
- Stateful dirs: `StateDirectory=bluetooth` (`0700`), `ConfigurationDirectory=bluetooth` (`0555`).
- Installation: `WantedBy=bluetooth.target`, alias `dbus-org.bluez.service`.

## Dependencies
- Rendered during build (`.in` substitution) and consumed by systemd.

## Integration role
- Defines operational/runtime security posture and startup model for BlueZ daemon.

## Risks
- Tight hardening can break optional plugins/features needing extra filesystem or capability access.
- `LimitNPROC=1` is strict; plugin behavior must tolerate process limit constraints.

## Study notes
- Validate hardening against deployment-specific plugin set and external helpers.
