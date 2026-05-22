# Research: sources/base-system/btrfs-progs/convert/source-fs.c

## Purpose
Implements generic helpers shared by all converters: reserved-range logic, context lifecycle, block-iteration barriering, directory insertion helper, and extent remapping lookup in convert image root.

## Important Symbols / Flow
- `btrfs_reserved_ranges`: `[0,1M)`, and two backup superblock windows.
- `decode_dev()`, `ext2_acl_count()`: utility decoders used by backends.
- `init_convert_context()` / `clean_convert_context()`: cache tree lifecycle.
- `block_iterate_proc(...)`:
  - Coalesces sequential file blocks.
  - Forces extent flush across reserved ranges or block-group boundaries.
  - Emits holes for gaps.
- `init_blk_iterate_data(...)`: binds transaction/root/inode and fetches convert-image root.
- `convert_insert_dirent(...)`: inserts dir item + inode item (dummy if needed) + inode ref, updating directory inode size.
- `record_file_blocks(...)`:
  - Converts source offsets to real disk bytenrs through lookup in `convert_root` image inode extents.
  - Handles hole extents (`disk_bytenr==0`).

## Dependencies
- Btrfs tree/transaction/volume internals and extent-cache helpers.
- Relies on `btrfs_convert_file_extent()` from `common.c` for final insertion semantics.

## Integration Role
Serves as common execution substrate for source-specific iterators in `source-ext2.c` and `source-reiserfs.c`.

## Risks
- Heavy use of `BUG_ON` and assumptions about convert-image root presence; malformed state can terminate hard.
- Block-boundary/barrier logic is subtle and error-prone for edge-alignment bugs.

## Study Notes
- `record_file_blocks` is central to reserved-range relocation correctness: source logical bytes may not match physical after image construction.
