# Group Research Trace: group-000866-490a15f3da7d

Worker slot: 18
Scope: btrfs-progs command modules for quota/qgroup/receive/replace/rescue flows.

## Group Summary
- Quota/qgroup side is split between a small operational control layer (`quota.c`) and a richer quota-tree graph/query/formatting layer (`qgroup.c`).
- Receive side includes both mutating stream application (`receive.c`) and non-mutating stream introspection (`receive-dump.c`).
- Rescue modules span extremely invasive metadata rebuild (`rescue-chunk-recover.c`), focused superblock restore (`rescue-super-recover.c`), and checksum mismatch triage/repair (`rescue-fix-data-checksum.c`) under common CLI wiring (`rescue.c`).
- `reflink.c` is presently scaffold-level with a non-implemented data path.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/cmds/qgroup.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/qgroup.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/quota.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/receive-dump.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/receive-dump.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/receive.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/reflink.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/replace.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/rescue-chunk-recover.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/rescue-fix-data-checksum.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/rescue-super-recover.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/rescue.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/rescue.h_research.md`

## Notes
- All manifest-listed files were read from local workspace.
- No binary/unreadable file handling was needed; all listed files were plain text C/C headers.
