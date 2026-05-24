# Research: sources/base-system/systemd/src/portable/profile/system/default/service.conf

Source group: `group-008769-7fcb5a5bc28b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/portable/profile/system/default/service.conf`

**Purpose**
- Defines systemd portable-service **default hardening profile**: a baseline set of sandboxing, privilege, namespace, syscall, and filesystem restrictions applied to services.

**Important symbols / configuration**
- `MountAPIVFS=yes`, `BindLogSockets=yes`: provides minimal API VFS and logging sockets needed for normal service operation.
- `BindReadOnlyPaths=...`: exposes selected host identity/network/DBus files read-only (`/etc/machine-id`, optional `/etc/resolv.conf`, system bus socket).
- `DynamicUser=yes`, `RemoveIPC=yes`: ephemeral runtime user and cleanup of IPC objects on exit.
- `CapabilityBoundingSet=...`: explicit allowlist of Linux capabilities (still broad, includes powerful ones like `CAP_SYS_ADMIN` and `CAP_NET_ADMIN`).
- `PrivateDevices=yes`, `PrivateUsers=yes`: device and user namespace isolation.
- `ProtectSystem=strict`, `ProtectHome=yes`: strong filesystem write restrictions and home directory protection.
- Kernel/control hardening: `ProtectKernelTunables=yes`, `ProtectKernelModules=yes`, `ProtectControlGroups=yes`.
- Network/domain constraints: `RestrictAddressFamilies=AF_UNIX AF_NETLINK AF_INET AF_INET6`.
- Exploit-mitigation controls: `LockPersonality=yes`, `MemoryDenyWriteExecute=yes`.
- Execution/runtime limits: `RestrictRealtime=yes`, `RestrictNamespaces=yes`, `DelegateNamespaces=no`.
- Syscall policy: `SystemCallFilter=@system-service`, deny behavior via `SystemCallErrorNumber=EPERM`, and `SystemCallArchitectures=native`.

**Dependencies**
- Relies on systemd service sandboxing features and kernel support for namespaces, capability bounding, seccomp syscall filtering, and mount isolation.
- Implicit dependency on host paths/sockets bound into the service (machine-id, DNS config, DBus socket).

**Integration role**
- Acts as a reusable profile in portable service packaging, giving a secure-by-default baseline for heterogeneous services without per-unit custom hardening from scratch.

**Risks / caveats**
- Capability set is not minimal; inclusion of `CAP_SYS_ADMIN` materially weakens least-privilege posture.
- `RestrictAddressFamilies` still permits IPv4/IPv6; not suitable for strictly local/offline services unless tightened.
- `ProtectSystem=strict` and namespace restrictions can break services expecting writable system paths, custom mounts, or broader namespace operations.
- `MemoryDenyWriteExecute=yes` may break JIT/runtime code generation workloads.

**Study notes**
- Treat as a **baseline profile**, then prune capabilities/address families/syscalls per service.
- Compare against stricter profiles to identify removable privileges (`CAP_SYS_ADMIN` first candidate).
- Validate service compatibility with seccomp and filesystem protections using staged testing and unit-specific overrides where needed.

