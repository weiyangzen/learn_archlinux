# Group Research: group-001041-20604551e5af

## Scope summary
This group contains one btrfs-progs misc test script focused on a send/receive regression scenario where incremental clone references must resolve correctly when receiving into a mounted subvolume (`subvol=/dest`). The test builds a small snapshot/clone graph, emits full and incremental streams (`-p` and `-c`), receives them into the remounted target, and verifies content fidelity with `fssum`.

## Files processed
1. `sources/base-system/btrfs-progs/tests/misc-tests/019-receive-clones-on-mounted-subvol/test.sh` (text, 4679 bytes)

## Per-file research docs written
1. `Docs/researches/sources/base-system/btrfs-progs/tests/misc-tests/019-receive-clones-on-mounted-subvol/test.sh_research.md`

## Notes
- No binary/unreadable files were present in this group.
- Output paths preserve source tree shape as required.
