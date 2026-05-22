# Research: sources/base-system/btrfs-progs/common/open-utils.h

- Purpose: Public API for mount checks and path/device opening helpers.
- Important symbols/config: prototypes for mounted-state lookup and btrfs-aware open wrappers.
- Dependencies: basic std headers and forward declaration of `btrfs_fs_devices`.
- Integration role: Shared contract for safe filesystem target resolution across commands.
- Risks: `check_mounted_where` exposes multiple behavior knobs (`sbflags`, `noscan`) that callers must choose correctly.
- Study notes: Keeps signature-level access to “where mounted” path output for UX messaging.
