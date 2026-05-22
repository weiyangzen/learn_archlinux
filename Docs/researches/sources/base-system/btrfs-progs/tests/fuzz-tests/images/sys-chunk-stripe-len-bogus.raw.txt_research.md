# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-chunk-stripe-len-bogus.raw.txt

## Purpose
Textual crash record for a crafted image with bogus system-chunk stripe length values causing divide-by-zero style failure during block mapping.

## Important symbols/config
- Failure class: `divide error: 0000`
- Faulting function: `__btrfs_map_block+0xc0/0x11b0`
- Trace shows mount/read path through `btrfs_map_bio`, `read_tree_block`, `open_ctree`, `btrfs_mount`
- Kernel/version in log: `4.6.0-rc5`
- Ends with `Fixed by patch:` placeholder (no patch identifier provided).

## Dependencies
- Paired binary corpus image: `sys-chunk-stripe-len-bogus.raw.xz`
- Indirectly consumed by all fuzz image sweep scripts under `tests/fuzz-tests/00*-*/test.sh` via `check_all_images`.
- Policy context from `tests/README.md` crafted/fuzzed image documentation requirement.

## Integration role
Provides forensic context for an arithmetic-safety regression target in chunk mapping. Maintainers use it to understand why this image exists and which low-level path should fail safely.

## Risks
- Missing patch reference weakens historical fix traceability.
- Arithmetic faults can reappear under refactoring if validation ordering changes.
- Old kernel backtrace addresses are non-portable and may mislead exact source-location mapping.

## Study notes
- The divide error strongly suggests invalid divisor derived from on-disk stripe metadata.
- Early mount-time trigger makes this useful for fast regression detection in parsers/map logic.
- Candidate for future enrichment with commit hashes or CVE/bug IDs.
