# Research: sources/base-system/btrfs-progs/tests/convert-tests/025-ext4-uninit-written/test.sh

## Purpose
This test validates `btrfs-convert` behavior for ext4 unwritten (preallocated) extents. It ensures that after conversion, reads from previously unwritten regions do not expose stale on-disk bytes from the original block device.

## Important Symbols / Config
- `source "$TEST_TOP/common"`, `source "$TEST_TOP/common.convert"`: imports shared test harness functions and conversion helpers.
- `prepare_test_dev 1G`: allocates a 1 GiB test device.
- `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`: initializes ext4 with 4 KiB block size.
- `fallocate -l 32K "$TEST_MNT/file"`: creates a preallocated file extent expected to be unwritten.
- `physical=$(... filefrag -v ... | grep unwritten | awk '{print $4}' ...)`: extracts physical block location for the unwritten extent.
- `dd if=/dev/urandom of="$TEST_DEV" bs=4096 seek="$physical" ... count=8`: injects random bytes directly into underlying device blocks.
- Two targeted `dd if=/dev/zero of="$TEST_MNT/file" ... conv=notrunc` writes (offset 0 and block 3): partially initializes file regions.
- `md5_before` / `md5_after`: checksum comparison before and after `convert_test_do_convert`.
- Final guard: `if [ "$md5_before" != "$md5_after" ]; then _fail "contents mismatch"; fi`.

## Dependencies
Runtime tools explicitly required by prereq checks:
- Global: `mkfs.ext4`, `fallocate`, `filefrag`, `awk`, `md5sum`
- Test-local: `btrfs-convert`, `btrfs`
- Also uses `dd`, `grep`, `cut`, `sync`, shell builtins, and harness helpers (`run_check`, `run_check_stdout`, `run_check_mount_test_dev`, etc.).

## Integration Role
- Belongs to btrfs-progs convert test suite (`tests/convert-tests`).
- Exercises correctness at filesystem-conversion boundary: ext4 extent semantics -> btrfs representation.
- Acts as a regression test for data exposure/corruption risk when converting files with unwritten extents.

## Risks / Fragility
- Parsing `filefrag -v` output with `grep`/`awk` is format-sensitive and may break across tool versions/locales.
- Assumes exactly usable `unwritten` entry extraction for `seek`; parsing errors can misaddress device writes.
- Device-level random overwrite is intentionally destructive to test media; safe only inside isolated test harness.
- Timing/order relies on `sync`; environments with unusual caching layers may add flakiness.

## Study Notes
- Core safety invariant: unwritten extents must remain logically zero-filled after conversion, regardless of physical media content.
- Test design intentionally simulates stale-data leakage conditions by writing random bytes under the file, then verifying stable content hash through conversion.
- Good reference case for understanding interactions between ext4 unwritten extents and btrfs converted extent states (hole/prealloc handling).
