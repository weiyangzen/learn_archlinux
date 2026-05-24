# Research: sources/base-system/systemd/src/portable/profile/system/strict/service.conf

Source group: `group-008771-31932dfbab9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/portable/profile/system/strict/service.conf`

**Purpose**
- Defines a highly restrictive systemd service security profile (`strict`) intended to minimize service privileges and host access.
- Comment indicates this is an “all options turned on” hardening preset.

**Important symbols / configuration**
- Identity/isolation: `DynamicUser=yes`, `PrivateUsers=yes`, `PrivateDevices=yes`, `RemoveIPC=yes`.
- Filesystem hardening: `ProtectSystem=strict`, `ProtectHome=yes`, `BindReadOnlyPaths=/etc/machine-id`, `MountAPIVFS=yes`.
- Kernel/control-plane protection: `ProtectKernelTunables=yes`, `ProtectKernelModules=yes`, `ProtectControlGroups=yes`.
- Capability & privilege drop: `CapabilityBoundingSet=` (empty), `NoNewPrivileges=yes`, `LockPersonality=yes`.
- Syscall constraints: `SystemCallFilter=@system-service`, `SystemCallErrorNumber=EPERM`, `SystemCallArchitectures=native`.
- Exec/runtime constraints: `MemoryDenyWriteExecute=yes`, `RestrictRealtime=yes`, `RestrictNamespaces=yes`, `DelegateNamespaces=no`.
- Network isolation: `PrivateNetwork=yes`, `IPAddressDeny=any`, `RestrictAddressFamilies=AF_UNIX`.
- Resource limit: `TasksMax=4`.
- Logging integration: `BindLogSockets=yes`.

**Dependencies / prerequisites**
- Relies on systemd service sandboxing features and Linux kernel support for namespaces/capability controls/seccomp-like syscall filtering.
- Uses cgroup/task accounting behavior for `TasksMax`.
- Assumes service can function with no network and very limited process/thread count.

**Integration role**
- Acts as a reusable portable profile fragment for services in the `portable/profile/system/strict` path.
- Intended to be applied where maximal confinement is preferred over compatibility.

**Risks / compatibility concerns**
- High breakage risk for services needing:
  - network access (fully denied),
  - non-`AF_UNIX` sockets,
  - writable system paths/home access,
  - >4 tasks/threads,
  - extra syscalls or non-native architectures.
- Empty `CapabilityBoundingSet` can break daemons expecting any Linux capability.
- `MemoryDenyWriteExecute` may fail JIT/runtime code generation workloads.

**Study notes**
- Compare against less strict profiles to identify minimum viable hardening deltas per service type.
- Validate interaction of `PrivateNetwork=yes` + `IPAddressDeny=any` (defense in depth, potentially redundant).
- Test service startup with `systemd-analyze security` and runtime logs to identify required exceptions.

