# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-array-num-stripes-0.raw.txt

## Purpose
Provenance report for a crafted image where `sys_array::num_stripes == 0`, documenting a mount-time `BUG_ON` scenario and its historical fix reference.

## Important symbols/config
- Source citation included in file: `http://article.gmane.org/gmane.comp.file-systems.btrfs/50230`
- Reporter/date noted: `Vegard Nossum, 2015-11-15`
- Failure signature: `BUG: failure at fs/btrfs/ctree.h:337/btrfs_chunk_item_size()!`
- Trigger path: `btrfs_read_sys_array -> open_ctree -> btrfs_mount`
- Fix note present: `btrfs: handle invalid num_stripes in sys_array` (kernel + btrfs-progs)

## Dependencies
- Paired binary image: `sys-array-num-stripes-0.raw.xz`
- Included in `tests/fuzz-tests/images` corpus consumed by `check_all_images` in fuzz scripts.
- Backed by tests policy in `tests/README.md` requiring descriptive text with crafted images.

## Integration role
This text ties the image to a concrete historical bug and clarifies expected behavior: reject invalid `num_stripes` safely instead of crashing. It supports long-term regression comprehension across both kernel and userspace validators.

## Risks
- External URL (`gmane`) may be unstable over time.
- Text references older kernel (`4.2.5...`), so exact stack shape may differ in modern environments.
- If users read only scripts, the cross-component fix expectation (kernel + progs) can be overlooked.

## Study notes
- This case is a canonical metadata-consistency fuzz target for sys_chunk/sys_array parsing.
- Presence of explicit fix title makes it stronger than other descriptors that leave `Fixed by patch:` blank.
- Useful seed for validating graceful error handling of zero-value cardinalities in on-disk structures.
