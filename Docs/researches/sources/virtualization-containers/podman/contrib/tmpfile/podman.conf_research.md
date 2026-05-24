# Research: sources/virtualization-containers/podman/contrib/tmpfile/podman.conf

Source group: `group-034610-b9c3b6136c24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/contrib/tmpfile/podman.conf](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/contrib/tmpfile/podman.conf)

**Purpose**
- `systemd-tmpfiles` policy for Podman-related temporary/runtime paths.
- Prevents periodic tmp cleanup from deleting long-lived container runtime dirs, while still forcing cleanup on reboot.

**Important symbols / configuration**
- `x /tmp/...`: exclude matching paths from age-based tmpfiles cleanup.
- `R! /tmp/...` and `R! /var/tmp/container_images*`: recursively remove on boot (`!` = boot-time action).
- `D! /var/lib/containers/storage/tmp 0700 root root`
- `D! /run/podman 0700 root root`
  - boot-time directory creation with strict ownership/permissions for Podman runtime/storage temp dirs.
- Covered path patterns:
  - `/tmp/podman-run-*`
  - `/tmp/storage-run-*`
  - `/tmp/containers-user-*`
  - `/tmp/run-*/libpod`
  - `/var/tmp/container_images*`

**Dependencies**
- `systemd-tmpfiles` parser/executor and boot-time tmpfiles run.
- Podman/container storage behavior that creates/uses these temp/runtime paths.

**Integration role**
- Bridges Podman lifecycle with host tmp cleanup behavior:
  - preserves active/long-running container state in `/tmp` during uptime,
  - guarantees cleanup of stale temp artifacts at reboot,
  - ensures required runtime directories exist with secure permissions.

**Risks / edge considerations**
- Glob-based rules may match unexpected paths if naming overlaps.
- If boot-time tmpfiles processing is skipped/misconfigured, cleanup/creation guarantees are lost.
- Aggressive reboot cleanup (`R!`) removes all matching content, so non-Podman data in matched paths would be deleted.

**Study notes**
- This file encodes a deliberate two-phase policy: `x` (protect during uptime) + `R!` (purge on reboot).
- Good example of container runtime hygiene via tmpfiles instead of ad-hoc scripts.

