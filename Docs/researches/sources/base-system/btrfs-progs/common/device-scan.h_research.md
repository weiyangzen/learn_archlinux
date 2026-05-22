# Research: sources/base-system/btrfs-progs/common/device-scan.h

- Purpose: Interface for device scan/register operations and fsid de-dup tracking.
- Important symbols/config: argument-type enum (`BTRFS_ARG_*`), scan flags, `struct seen_fsid`, APIs for scan, registration, fsid hash management, and UUID uniqueness checks.
- Dependencies: `kerncompat.h`, `dirent.h`, and btrfs uapi constants.
- Integration role: Shared contract used by command handlers and open/mount utilities to initialize btrfs device context.
- Risks: Hash table helper APIs require disciplined lifecycle (`free_seen_fsid`) to avoid FD leaks.
- Study notes: Header intentionally exposes minimal scanning state; implementation retains global idempotency (`btrfs_scan_done`).
