# Chunk Research: `sources/base-system/e2fsprogs/tests/f_ea_inode_disconnected/image` (bytes `0-262143`)

## Scope
- Worker slot: `12`
- Chunk id: `chunk-3db35c808d35-00001-of-00004`
- Source byte range analyzed: `0..262143` only
- File type observed: raw filesystem image (ext4-family)

## High-level identification
- The chunk begins with mostly zeroed bytes and no MBR signature at `0x1FE` (`0x0000`), indicating this is a filesystem image rather than a partitioned disk image.
- Ext superblock is present at byte offset `1024` with magic `0xEF53`.
- Filesystem layout in this chunk matches `1 KiB` block ext4 metadata plus early data blocks.

## Visible config/data structures

### 1) Superblock (`offset 0x400`, 1024-byte structure)
Decoded fields from this chunk:

- `s_inodes_count`: `128`
- `s_blocks_count_lo`: `1024`
- `s_free_blocks_count_lo`: `961`
- `s_free_inodes_count`: `116`
- `s_first_data_block`: `1`
- `s_log_block_size`: `0` -> block size `1024`
- `s_blocks_per_group`: `8192`
- `s_inodes_per_group`: `128`
- `s_inode_size`: `256`
- `s_desc_size`: `64`
- `s_uuid`: `25e3dc55f2264e068538e6709862d92c`
- `s_last_mounted`: `/mnt`
- `s_checksum_type`: `1`
- `s_checksum`: `1513434072` (`0x5a352bd8`)

Observed timestamps (UTC decode):
- `s_mtime`: `1715005782` -> `2024-05-06T14:29:42Z`
- `s_wtime`: `1715011956` -> `2024-05-06T16:12:36Z`
- `s_lastcheck`: `1715011956` -> `2024-05-06T16:12:36Z`
- `s_mkfs_time`: `105785074` -> `1973-05-09T08:44:34Z` (likely synthetic/fuzz-crafted, see risks)

Feature flags decoded from this chunk:
- `s_feature_compat = 56 (0x38)`:
  - `EXT_ATTR`
  - `RESIZE_INODE`
  - `DIR_INDEX`
- `s_feature_incompat = 1730 (0x6c2)`:
  - `FILETYPE`
  - `EXTENTS`
  - `64BIT`
  - `FLEX_BG`
  - `EA_INODE`  <- particularly relevant to testcase name
- `s_feature_ro_compat = 1131 (0x46b)`:
  - `SPARSE_SUPER`
  - `LARGE_FILE`
  - `HUGE_FILE`
  - `DIR_NLINK`
  - `EXTRA_ISIZE`
  - `METADATA_CSUM`

### 2) Group Descriptor Table (primary GDT)
For 1 KiB block size, GDT starts at block 2 (`offset 2048`). Descriptor size is `64`.

Group descriptor #0 decoded:
- `bg_block_bitmap_lo`: `10`
- `bg_inode_bitmap_lo`: `26`
- `bg_inode_table_lo`: `42` (inode table starts at byte `42 * 1024 = 43008`)
- `bg_free_blocks_count_lo`: `961`
- `bg_free_inodes_count_lo`: `116`
- `bg_used_dirs_count_lo`: `2`
- `bg_flags`: `4`
- `bg_itable_unused_lo`: `115`
- hi fields are zero in this chunk (`*_hi = 0`)

### 3) Inode table entries visible in this chunk
Inode table block (`42`) is inside this chunk. Notable inode records:

- **inode 2** (`offset 0xA900`): root directory
  - mode `0x41ed` (directory, `0755`)
  - size `1024`
  - links `3`
  - flags `0x00080000` (`EXTENTS`)
  - extent header in `i_block`: one leaf extent mapping logical block `0` -> physical block `11`

- **inode 11** (`offset 0xB200`): `lost+found` directory
  - mode `0x41c0` (directory, `0700`)
  - size `12288` (12 blocks)
  - links `2`
  - flags `0x00080000` (`EXTENTS`)
  - one leaf extent mapping logical blocks `0..11` -> physical blocks `12..23`

- **inode 13** (`offset 0xB400`): regular file, likely payload file (`#13` entry in `lost+found`)
  - mode `0x8180` (regular, `0600`)
  - size `4804`
  - links `1`
  - flags `0x00080000` (`EXTENTS`)
  - one leaf extent mapping logical blocks `0..4` -> physical blocks `27..31`
  - those blocks contain large repeating text-like payload patterns (`foo`, many `c`, many `d`)

- **inode 12** (`offset 0xB300`): nominal inode fields zeroed, but tail region contains non-zero bytes including ASCII `myattr`
  - classic inode core fields are zero (`mode=0`, `size=0`, `links=0`, etc.)
  - non-zero data appears from around `0xB380` onward
  - likely intentionally crafted stale/disconnected EA inode or related artifact (consistent with testcase theme)

### 4) Directory entries decoded from extent-mapped blocks

From root directory block (physical block `11`):
- `.` -> inode `2`
- `..` -> inode `2`
- `lost+found` -> inode `11`

From `lost+found` block `12`:
- `.` -> inode `11`
- `..` -> inode `2`
- `#13` -> inode `13`

Blocks `13..23` in `lost+found` extent are mostly empty placeholders with trailing 12-byte tail records.

### 5) Notable raw strings in chunk
- `/mnt` (superblock last-mounted path)
- `lost+found`
- `xfile`
- long repeated payload beginning with `foo...ccc...ddd...`
- `myattr` near inode-12-adjacent bytes

## Visible “APIs” / formats / contracts in this chunk
This is a binary test image, so “API” means on-disk format contracts consumed by e2fsprogs/fsck:

- Ext superblock contract (`s_feature_*`, geometry, checksums)
- Ext4 extent tree header/record contract (`0xF30A` magic in `i_block`)
- Directory entry record contract (`inode`, `rec_len`, `name_len`, `file_type`, `name`)
- Inode record layout contract (`mode`, `size`, times, flags, xattr-related fields)

These contracts are what test tooling depends on when validating/repairing EA inode linkage behavior.

## Control-flow implications (inferred for consumers of this image)
The image data suggests this likely execution path in ext4 checker/parser logic:

1. Mount/check tool reads superblock, enables ext4 code paths due to `EXTENTS`, `64BIT`, `EA_INODE`, `METADATA_CSUM`.
2. It reads group descriptor #0 and inode table location.
3. It walks root inode 2 extent -> directory block 11 -> discovers `lost+found` inode 11.
4. It walks inode 11 extent -> directory entry `#13` -> inode 13.
5. It inspects inode/xattr state; malformed/disconnected EA-related metadata around inode 12 likely triggers testcase-specific detection/repair flow.

Note: exact repair branch behavior cannot be confirmed from this chunk alone (needs test harness + later image bytes).

## Dependencies observed/required
- Consumer dependency on ext4 on-disk format parser support for:
  - extent-based files/dirs
  - metadata checksum fields
  - EA inode incompat feature bit handling
- Test semantic dependency on fsck/e2fsprogs behavior when encountering disconnected or inconsistent xattr inode state.

## Risks and anomalies in this chunk
- **Potentially crafted inconsistency:** inode 12 has zero primary inode fields but contains non-zero tail data and string `myattr`; strongly suggests intentional corruption/staleness pattern for negative testing.
- **Timestamp anomaly:** `s_mkfs_time` decodes to year 1973 while write/check times are 2024, indicating non-natural metadata history (likely deliberate).
- **Parser hazard:** simplistic tooling that assumes only fully-zero unused inode bytes may misclassify inode 12-like artifacts.
- **Cross-tool interpretation risk:** depending on strictness, different ext parsers may handle this quasi-unused inode tail content differently.

## Unresolved cross-chunk references
These cannot be resolved within bytes `0..262143` and should be checked in later chunks:

- Whether additional inode/xattr blocks outside this range are referenced by EA metadata chains.
- Whether inode 13 or any EA inode has external xattr block references whose bodies lie beyond this chunk.
- Presence of journal or backup metadata regions needed to fully explain the disconnected-EA scenario.
- Any test harness-side expectations (expected fsck output/fix sequence) not visible in this binary chunk.

## Chunk-local conclusion
This chunk establishes the core ext4 metadata scaffold and early directory/file content for the testcase, and already contains clear EA-related signals (`EA_INODE` feature flag + `myattr` near a suspicious inode-12 region). The actual full disconnected-EA narrative likely spans subsequent chunks, but the foundational corruption/test trigger appears to begin within this range.
