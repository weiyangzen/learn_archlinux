# Group Research Trace: group-000882-d7a212bd428d

## Scope Summary
This group covers core `libbtrfs` low-level protocol and metadata interface layers:
- CRC32C implementation and API.
- Central Btrfs metadata/on-disk schema header (`ctree.h`).
- Full ioctl UAPI surface (`ioctl.h`).
- Send stream protocol decode stack (`send.h`, `send-stream.*`).
- Send-related UUID/path lookup helpers (`send-utils.*`).
- Compatibility layer (`kerncompat.h`) and export/version metadata (`libbtrfs.sym`, `version.h.in`).

Primary integration pattern: `send-stream.c` parses stream commands and validates CRC using `crc32c`, while `send-utils.c` resolves subvolume identity/path through ioctl-backed metadata defined in `ctree.h` and `ioctl.h`.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/crc32c.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/crc32c.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/ctree.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/ioctl.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/kerncompat.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/libbtrfs.sym_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/send-stream.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/send-stream.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/send-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/send-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/send.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfs/version.h.in_research.md`
