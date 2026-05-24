# Research: sources/base-system/systemd/src/portable/profile/user/nonetwork/service.conf

Source group: `group-008774-54eeb74cfa3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/portable/profile/user/nonetwork/service.conf`

### Purpose
Defines a **systemd portable service security profile** named “nonetwork”, described as “default but without networking”. It hardens service execution and explicitly blocks network access.

### Important symbols/configuration
- `[Service]` section: meant to be merged into unit service settings.
- Filesystem/socket bindings:
  - `MountAPIVFS=yes`
  - `BindLogSockets=yes`
  - `BindReadOnlyPaths=/etc/machine-id`
  - `BindReadOnlyPaths=/run/dbus/system_bus_socket`
- Isolation/hardening:
  - `PrivateDevices=yes`, `PrivateUsers=yes`, `RemoveIPC=yes`
  - `ProtectSystem=strict`
  - `ProtectKernelTunables=yes`, `ProtectKernelModules=yes`, `ProtectControlGroups=yes`
  - `LockPersonality=yes`
  - `MemoryDenyWriteExecute=yes`
  - `RestrictRealtime=yes`
  - `RestrictNamespaces=yes`, `DelegateNamespaces=no`
- Capability control:
  - `CapabilityBoundingSet=...` with a curated allowlist (includes powerful caps like `CAP_SYS_ADMIN`)
- Syscall policy:
  - `SystemCallFilter=@system-service`
  - `SystemCallErrorNumber=EPERM`
  - `SystemCallArchitectures=native`
- Network blocking:
  - `PrivateNetwork=yes`
  - `IPAddressDeny=any`
  - `RestrictAddressFamilies=AF_UNIX AF_NETLINK` (no AF_INET/AF_INET6)

### Dependencies
- Requires systemd features that support these service sandbox directives.
- Assumes availability of bound paths/sockets (`/etc/machine-id`, `/run/dbus/system_bus_socket`, log sockets).
- Depends on kernel support for namespace/capability/seccomp-related restrictions.

### Integration role
Used as a reusable portable profile for user services in systemd portable environments. It provides a prepackaged “no-network” sandbox baseline that can be applied consistently across services.

### Risks / caveats
- `CapabilityBoundingSet` still contains strong privileges (`CAP_SYS_ADMIN`, others), so “nonetwork” is not minimal-privilege by default.
- `BindReadOnlyPaths=/run/dbus/system_bus_socket` + `AF_UNIX` allows local IPC; services may still interact with system bus even without IP networking.
- `SystemCallFilter=@system-service` can break workloads needing syscalls outside that group.
- `PrivateNetwork=yes` may impact services expecting loopback/network namespace behavior.

### Study notes
- Compare against the related “default” profile to isolate exact deltas.
- Verify precedence/merge behavior when service units override any of these keys.
- Test effective sandbox with `systemd-analyze security` and runtime behavior under DBus-heavy workloads.

