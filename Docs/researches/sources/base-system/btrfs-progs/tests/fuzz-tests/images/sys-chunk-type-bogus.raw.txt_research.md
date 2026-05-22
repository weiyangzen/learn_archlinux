# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-chunk-type-bogus.raw.txt

## Purpose
Crash provenance note for a crafted image with invalid system-chunk type metadata leading to a kernel BUG in RAID56 recovery path during mount-time tree reads.

## Important symbols/config
- Preceding error: `BTRFS error (device loop0): bad tree block start 0 131072`
- BUG site: `kernel BUG at fs/btrfs/raid56.c:2142!`
- Faulting function: `raid56_parity_recover+0xc4/0x160`
- Call chain includes `btrfs_map_bio`, `read_tree_block`, `open_ctree`, `btrfs_mount`
- Kernel/version in trace: `4.6.0-rc5`
- `Fixed by patch:` present but left blank.

## Dependencies
- Paired binary image: `sys-chunk-type-bogus.raw.xz`
- Participates in the global fuzz image sweep under `tests/fuzz-tests/images`.
- Documentation convention enforced by `tests/README.md` crafted/fuzzed images section.

## Integration role
Anchors the purpose of this binary corpus case: ensuring invalid chunk type data does not reach assert-heavy RAID56 recovery assumptions. It links image naming to a specific failure mode.

## Risks
- Missing fix reference impairs rapid verification against historical commits.
- RAID56 paths are configuration-sensitive; reproduction behavior can vary by build/runtime feature set.
- Stack traces from old kernels may not map cleanly to modern source lines.

## Study notes
- Notable because malformed metadata propagates into RAID parity recovery logic, indicating cross-subsystem validation coupling.
- The prior `bad tree block start` line is a useful early signature for log triage.
- Strong candidate for adding commit IDs in future corpus curation passes.
