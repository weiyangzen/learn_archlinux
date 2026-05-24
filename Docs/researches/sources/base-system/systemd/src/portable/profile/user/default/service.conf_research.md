# Research: sources/base-system/systemd/src/portable/profile/user/default/service.conf

Source group: `group-008773-8c6acae82407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/portable/profile/user/default/service.conf`

**Purpose**
- Defines a **default hardening profile** for systemd portable services (`[Service]` drop-in style), aiming to run services with reduced host access and constrained kernel surface.

**Important Symbols / Configuration**
- Filesystem and host bindings:
  - `MountAPIVFS=yes`, `BindLogSockets=yes`
  - `BindReadOnlyPaths=` for machine identity, resolver config (optional with `-`), and system D-Bus socket
  - `ProtectSystem=strict` makes most of the host FS read-only
- Identity / IPC isolation:
  - `PrivateUsers=yes`, `RemoveIPC=yes`, `PrivateDevices=yes`
- Privilege and kernel attack-surface controls:
  - `CapabilityBoundingSet=...` keeps a broad but explicit capability allowlist (notably still includes powerful caps like `CAP_SYS_ADMIN`, `CAP_NET_ADMIN`)
  - `ProtectKernelTunables=yes`, `ProtectKernelModules=yes`, `ProtectControlGroups=yes`
- Syscall / namespace / ABI restrictions:
  - `SystemCallFilter=@system-service`, `SystemCallErrorNumber=EPERM`
  - `SystemCallArchitectures=native`
  - `RestrictNamespaces=yes`, `DelegateNamespaces=no`
  - `LockPersonality=yes`, `MemoryDenyWriteExecute=yes`, `RestrictRealtime=yes`
- Network families limited to:
  - `RestrictAddressFamilies=AF_UNIX AF_NETLINK AF_INET AF_INET6`

**Dependencies**
- Requires systemd features that support these service sandbox directives.
- Assumes availability of bound paths/sockets on host (`/etc/machine-id`, optional `/etc/resolv.conf`, `/run/dbus/system_bus_socket`, logging sockets).
- Effective behavior depends on kernel support for namespaces, seccomp, and related hardening primitives.

**Integration Role**
- Serves as a reusable baseline profile under portable service profiles (`user/default`), likely consumed as a standard security posture for many service units unless overridden by stricter/custom profiles.

**Risks / Limitations**
- Capability set includes high-privilege capabilities (`CAP_SYS_ADMIN`, `CAP_NET_ADMIN`), which may weaken strict least-privilege goals.
- `RestrictAddressFamilies` still permits IPv4/IPv6 egress/ingress; not network-isolated.
- Binding host D-Bus socket can expose host IPC surface if service is compromised.
- `ProtectSystem=strict` may break services expecting writable system paths unless explicit writable exceptions are added.

**Study Notes**
- Compare this “default” profile against stricter profiles in adjacent portable profile directories to see intended security tiers.
- Track how units using this profile add `ReadWritePaths=`, capability drops, or tighter syscall/address-family restrictions.
- Validate optional-path semantics (`-` prefix) and runtime behavior when resolver or bus sockets are absent.

