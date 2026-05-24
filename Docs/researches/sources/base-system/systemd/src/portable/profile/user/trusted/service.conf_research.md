# Research: sources/base-system/systemd/src/portable/profile/user/trusted/service.conf

Source group: `group-008776-52d7ac2218d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/portable/profile/user/trusted/service.conf`

### Purpose
Defines a **“trusted” portable service profile** with minimal hardening: it keeps most host access behavior intact while adding only a private `/tmp` and explicit bind mounts needed for normal runtime identity/network behavior.

### Important Symbols / Configuration
- `[Service]`: systemd service-unit section.
- `MountAPIVFS=yes`: mounts API virtual filesystems (e.g., `/proc`, `/sys`, `/dev`) in the service context.
- `PrivateTmp=yes`: gives the service an isolated `/tmp` and `/var/tmp`.
- `BindPaths=/run`: bind-mounts host `/run` into the service namespace (read-write by default).
- `BindReadOnlyPaths=/etc/machine-id`: exposes machine identity file read-only.
- `BindReadOnlyPaths=-/etc/resolv.conf`: exposes resolver config read-only; `-` means ignore if missing.

### Dependencies
- systemd service sandboxing / namespace features (bind mounts, tmp isolation).
- Host files expected at runtime: `/run`, `/etc/machine-id`, optionally `/etc/resolv.conf`.
- Portable service profile loading mechanism in systemd (`portable/profile/...` pathing indicates reusable profile application).

### Integration Role
Serves as a baseline **low-restriction profile** for portable services that are considered trusted. It is likely used where compatibility is prioritized over confinement, while still ensuring predictable temp isolation and access to runtime/system identity/network resolver data.

### Risks
- Broad trust posture: no aggressive syscall/capability/fs/network restrictions here.
- `BindPaths=/run` can expose sensitive runtime state and IPC surfaces.
- `MountAPIVFS=yes` plus minimal isolation can increase host introspection/interaction surface.
- Security depends heavily on service binary trustworthiness and any additional unit-level hardening elsewhere.

### Study Notes
- This profile is effectively “near-host” with only targeted namespace tweaks.
- Compare against stricter profiles in neighboring `portable/profile` configs to understand escalation path from trusted to confined.
- The optional `-/etc/resolv.conf` is a portability resilience pattern worth tracking across other profiles.

