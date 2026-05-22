# Group Research Trace: group-000873-74105b1d9e4e

## Scope Summary
This group covers the `btrfs-image` implementation subtree under `sources/base-system/btrfs-progs/image/`, including build wrapper, CLI front-end, shared format/types, sanitization logic, dump creation, and restore/fixup pipeline.

## Key Technical Themes
- Metadump format contract is centered on 1KiB cluster headers/items (`metadump.h`) with versioned magic and pending-size policy.
- Create path (`image-create.c`) collects extents, sanitizes metadata, optionally includes data extents, and asynchronously compresses cluster payloads.
- Restore path (`image-restore.c`) reconstructs chunk mapping, rewrites super/chunk metadata for single-device compatibility, and performs transactional device/chunk fixups.
- Shared utilities (`common.c/.h`) provide format detection, checksums, backup super writes, and multi-device superblock patch helpers.
- CLI (`main.c`) enforces option compatibility and orchestrates create/restore plus multi-device extra passes.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/image/Makefile_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/image/common.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/image/common.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/image/image-create.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/image/image-restore.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/image/main.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/image/metadump.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/image/sanitize.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/image/sanitize.h_research.md`

## Notes
- All manifest files were readable text files; no binary/unreadable provenance-only reports were required.
- Outputs were restricted to `Docs/researches` paths for this group.
