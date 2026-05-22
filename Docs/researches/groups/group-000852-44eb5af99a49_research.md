# Group Research Trace: group-000852-44eb5af99a49

## Scope Summary
Manifest coverage includes six files under `sources/base-system/btrfs-progs/check`:
- shared record contracts (`common.h`)
- shared mode API/implementation (`mode-common.h`, `mode-common.c`)
- lowmem mode API/implementation (`mode-lowmem.h`, `mode-lowmem.c`)
- original mode data model header (`mode-original.h`)

Primary group themes:
- cross-tree consistency between chunk, extent, device, inode, and dir metadata
- shared repair mechanisms reused by checker modes
- low-memory traversal strategy with transactional repair and path recovery
- accounting integrity checks for block groups, devices, and superblock summaries

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/check/common.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/check/mode-common.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/check/mode-common.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/check/mode-lowmem.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/check/mode-lowmem.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/check/mode-original.h_research.md`

## Binary/Unreadable Handling
All manifest files were readable text source files; no binary/unreadable provenance reports were required.
