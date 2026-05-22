# Research: sources/base-system/bluez/tools/bluetooth-logger.service.in

## Purpose
Template for systemd unit running BlueZ monitor logger (`btmon-logger`) to persist HCI logs.

## Important Symbols and Config
- `ExecStart=@PKGLIBEXECDIR@/btmon-logger -p -b /var/log/bluetooth/hci.log`
- Unit gate: `ConditionPathIsDirectory=/sys/class/bluetooth`
- Hardening: `ProtectHome=true`, `ProtectSystem=full`, `PrivateTmp=true`, `PrivateDevices=true`, `CapabilityBoundingSet=CAP_NET_RAW`.

## Dependencies
- systemd unit substitution (`@PKGLIBEXECDIR@`).
- Runtime tool `btmon-logger` and writable log destination.

## Integration Role
- Service-layer integration for continuous Bluetooth trace capture in deployed systems.

## Risks
- Log path permissions/rotation are external; missing management can fill storage.
- Restrictive sandbox settings may need adjustment in unusual environments.

## Study Notes
- Installed target: `bluetooth.target`.
- `Type=simple`, `NotifyAccess=main`, and `LimitNPROC=1` keep process model minimal.
