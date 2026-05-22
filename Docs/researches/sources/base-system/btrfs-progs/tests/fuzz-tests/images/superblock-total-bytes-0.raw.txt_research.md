# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/superblock-total-bytes-0.raw.txt

## Purpose
Text provenance note for a crafted/fuzzed Btrfs raw image case where `superblock total_bytes == 0` triggers a kernel BUG during writeback/sync paths. It documents the observed crash trace and serves as the human-readable context required by the fuzz image policy.

## Important symbols/config
- Crash marker: `kernel BUG at fs/btrfs/inode.c:978!`
- Faulting function: `cow_file_range+0x3f7/0x440`
- Trigger context in trace: `btrfs_sync_file`, `run_delalloc_range`, `writepage_delalloc`
- Kernel/version in log: `4.6.0-rc5` on QEMU (`loop0` device)
- Footer includes `Fixed by patch:` placeholder with no patch ID filled.

## Dependencies
- Paired binary specimen: `superblock-total-bytes-0.raw.xz`
- Consumed by fuzz regression scripts that iterate all images under `tests/fuzz-tests/images` via `check_all_images`.
- Policy anchor: `tests/README.md` crafted/fuzzed image guidance requiring a textual description beside the image.

## Integration role
This file is not executable test logic; it is supporting forensic documentation colocated with the failing image. During maintenance, it helps map the binary test corpus entry to historical kernel failure behavior and expected protection area (invalid superblock geometry handling).

## Risks
- Missing fix reference: patch metadata is blank, reducing traceability to upstream remediation.
- Old kernel trace (`4.6.0-rc5`) may not exactly match modern call stacks, so signatures can drift.
- If binary/text pairing is renamed independently, context can be lost in corpus curation.

## Study notes
- The stack shows a hard BUG/assert path rather than a recoverable error return.
- Presence of fsync/writeback functions suggests malformed superblock size data can poison later range calculations.
- Recommended follow-up for maintainers: add explicit commit or mailing-list reference in the `Fixed by patch:` section.
