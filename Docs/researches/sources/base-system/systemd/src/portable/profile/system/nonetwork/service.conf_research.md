# Research: sources/base-system/systemd/src/portable/profile/system/nonetwork/service.conf

Source group: `group-008770-447571602d35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/portable/profile/system/nonetwork/service.conf`

### Purpose
Defines a hardened systemd **portable service profile** named `nonetwork`: baseline service hardening plus explicit network isolation.

### Important symbols / configuration
- Core identity/runtime isolation:
  - `DynamicUser=yes`, `PrivateUsers=yes`, `RemoveIPC=yes`
  - `PrivateDevices=yes`, `MountAPIVFS=yes`
- Filesystem and host protection:
  - `ProtectSystem=strict`, `ProtectHome=yes`
  - `ProtectKernelTunables=yes`, `ProtectKernelModules=yes`, `ProtectControlGroups=yes`
  - Read-only binds for required host identity/IPC endpoints:
    - `/etc/machine-id`
    - `/run/dbus/system_bus_socket`
  - `BindLogSockets=yes` for journald/logging access
- Capability and syscall restrictions:
  - Explicit `CapabilityBoundingSet=...` (large but bounded list)
  - `SystemCallFilter=@system-service`
  - `SystemCallErrorNumber=EPERM`
  - `SystemCallArchitectures=native`
  - `LockPersonality=yes`, `MemoryDenyWriteExecute=yes`, `RestrictRealtime=yes`
  - `RestrictNamespaces=yes`, `DelegateNamespaces=no`
- Network restrictions:
  - `PrivateNetwork=yes`
  - `IPAddressDeny=any`
  - `RestrictAddressFamilies=AF_UNIX AF_NETLINK` (only local Unix and netlink families)

### Dependencies
- systemd service manager features for sandboxing/security directives.
- Runtime availability of bound paths/sockets (`/etc/machine-id`, system bus socket, log sockets).
- Works in contexts where portable profile snippets are merged into service unit execution settings.

### Integration role
Acts as a reusable profile layer for services that should run with strong containment and **no external networking**, while still permitting local IPC/logging behavior needed for many system services.

### Risks / caveats
- `CapabilityBoundingSet` still includes powerful capabilities (notably `CAP_SYS_ADMIN`), so isolation is not minimal-privilege by default.
- Allowing `AF_NETLINK` may still permit kernel-interface communication patterns.
- `PrivateNetwork=yes` + `IPAddressDeny=any` can break services that implicitly need network access.
- Strict filesystem protections can break software expecting writable system/home paths.

### Study notes
- Compare against the corresponding `default` profile to isolate what `nonetwork` changes.
- Review why each listed capability is retained; this is likely the biggest hardening tradeoff.
- Validate effective behavior with `systemd-analyze security <unit>` and runtime tests for DBus/logging access.

