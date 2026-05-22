# Research: sources/base-system/btrfs-progs/tests/fsck-tests/012-leaf-corruption/test.sh

## Purpose
This test validates Btrfs fsck recovery behavior after intentional leaf checksum corruption in leaves that do not include regular/preallocated data extents. It checks whether selected inodes are salvaged into `lost+found` with expected inode number, mode, size constraints, and basename.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test harness functions and env.
- `check_prereq btrfs-image`: requires `btrfs-image` tool availability.
- `leaf_no_data_ext_list=(...)`: flat tuple list of expected recovered inode records.
  - Tuple semantics documented as `INO SIZE MODE NAME`.
- `generate_leaf_corrupt_no_data_ext(dest)`:
  - Corrupts checksums by zeroing 32 bytes at offsets `4206592` and `20905984` with `dd`.
- `check_inode(path, ino, size, mode, name)`:
  - Uses `$SUDO_HELPER find -inum` and `stat` to validate existence/type/size/name.
  - Type check compares octal mode derived from `stat -c %f`.
- `check_leaf_corrupt_no_data_ext(image)`:
  - Mounts image read-only loopback at `$TEST_MNT`, checks all expected tuples under `lost+found`, then unmounts.
- Main flow:
  - `setup_root_helper`
  - `image=$(extract_image ./good.img.xz)`
  - corruption -> `check_image "$image"` -> inode validation -> cleanup.

## Dependencies
- Shared harness: `common` script functions (`_fail`, `extract_image`, `check_image`, `setup_root_helper`, env vars).
- External tools: `btrfs-image`, `dd`, `mount`, `umount`, `find`, `stat`, `basename`.
- Root/sudo mediation via `$SUDO_HELPER`.
- Fixture file: `good.img.xz` in same directory.

## Integration Role
- Part of `btrfs-progs` fsck test suite (`tests/fsck-tests/012-leaf-corruption`).
- Provides a targeted regression case for metadata-leaf corruption and salvage correctness, complementing generic fsck checks by asserting concrete recovered artifacts.

## Risks / Observations
- Loop index bug risk: while tuples are 4 fields each, loop increments with `((i+=4))` but accesses indices `i..i+4`; this causes overlap and likely malformed iteration.
- Size check special-case uses numeric mode `41700`; if mode encoding assumptions differ across environments, directory/file exemption logic may misfire.
- Name check uses `basename $exists` without quotes; paths with whitespace would break (unlikely in this fixture but fragile).
- Hard-coded byte offsets and inode expectations tightly couple script to exact fixture content.

## Study Notes
- Validate tuple stepping logic against intended schema; likely should advance by 4 values and read 4 entries, or current reads should be adjusted.
- When updating fixture, refresh both corruption offsets and expected `lost+found` inode table together.
- Read-only mount in validation is appropriate to avoid accidental mutation during assertions.
