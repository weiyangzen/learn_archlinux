# Research: sources/base-system/systemd/src/portable/profile/system/trusted/service.conf

Source group: `group-008772-d2e06294f904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/portable/profile/system/trusted/service.conf`

**Purpose**
Defines a minimal “trusted” portable service profile in systemd: almost no sandboxing restrictions, except isolated temporary storage via private `/tmp`.

**Important symbols / configuration**
- `[Service]`: systemd unit service section.
- `MountAPIVFS=yes`: mounts API virtual filesystems (e.g., `/proc`, `/sys`, related kernel/runtime views) for the service context.
- `PrivateTmp=yes`: gives the service a private `/tmp` and `/var/tmp` namespace.
- `BindPaths=/run`: bind-mounts host `/run` into the service namespace (read-write by default).
- `BindReadOnlyPaths=/etc/machine-id`: exposes host machine identity file read-only.
- `BindReadOnlyPaths=-/etc/resolv.conf`: exposes resolver config read-only; `-` means ignore if missing.

**Dependencies**
- systemd service manager and namespace/sandbox features (bind mounts, private tmp, API VFS mounting).
- Host files expected by bind directives (`/run`, `/etc/machine-id`, optional `/etc/resolv.conf`).

**Integration role**
- Part of systemd portable service profiles under `portable/profile/system/`.
- Acts as a permissive baseline profile (“trusted”) for workloads that should run with near-host access while still avoiding shared `/tmp` collisions/leakage.

**Risks**
- Broad host exposure due to permissive setup (`/run` writable bind is especially sensitive).
- Minimal isolation compared to hardened profiles; compromise impact can be high.
- Read-only machine identity and resolver visibility may leak host metadata/network setup.

**Study notes**
- Compare with stricter profiles in the same directory to understand hardening deltas.
- Review how `Portable=`/profile selection is wired in systemd portable service workflows.
- Verify semantics of `MountAPIVFS` and bind behavior in the matching systemd version docs/manpages.

