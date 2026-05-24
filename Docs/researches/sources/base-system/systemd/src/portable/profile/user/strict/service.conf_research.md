# Research: sources/base-system/systemd/src/portable/profile/user/strict/service.conf

Source group: `group-008775-64763ab23456`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/portable/profile/user/strict/service.conf`

**Purpose**
- Defines a hardened `systemd` service profile (`strict`) with most sandboxing/isolation knobs enabled for portable/user-scoped services.
- Implements a deny-by-default runtime posture: minimal capabilities, minimal networking, strict filesystem and syscall controls.

**Important symbols / configuration**
- `[Service]`: unit section where all hardening directives apply.
- `CapabilityBoundingSet=`: empty set, removes Linux capabilities from the service.
- `ProtectSystem=strict`: makes most of the filesystem read-only (except explicit writable paths).
- `PrivateUsers=yes`, `PrivateDevices=yes`, `PrivateNetwork=yes`: namespace isolation for users, device nodes, and networking.
- `RestrictAddressFamilies=AF_UNIX` + `IPAddressDeny=any`: network surface reduced to local Unix sockets only.
- `SystemCallFilter=@system-service`, `SystemCallErrorNumber=EPERM`, `SystemCallArchitectures=native`: syscall allowlist with explicit denial behavior and architecture restriction.
- `MemoryDenyWriteExecute=yes`, `NoNewPrivileges=yes`, `LockPersonality=yes`: exploit-mitigation settings.
- `TasksMax=4`: very tight process/thread ceiling.

**Dependencies / assumptions**
- Depends on `systemd` unit hardening features and Linux kernel namespace/seccomp support.
- Assumes service can run with no capabilities, no external IP networking, and very limited process fan-out.
- `BindReadOnlyPaths=/etc/machine-id` and `BindLogSockets=yes` imply expected access to host identity/logging channels.

**Integration role**
- Serves as a reusable portable profile fragment under `portable/profile/user/strict`.
- Likely selected by tooling or profile selection logic when a user wants maximum confinement for eligible services.

**Risks / compatibility concerns**
- High breakage risk for services needing network access, more than 4 tasks, writable system paths, extra syscalls, or capabilities.
- `PrivateUsers=yes` and strict syscall/address-family restrictions can fail unexpectedly on older kernels/configs.
- Operational debugging may be harder due to aggressive isolation and denied syscalls (`EPERM`).

**Study notes**
- This is a strong baseline for least-privilege service execution, but practical deployment requires per-service exceptions.
- Review alongside less strict profiles to understand incremental relaxations and migration path for incompatible services.

