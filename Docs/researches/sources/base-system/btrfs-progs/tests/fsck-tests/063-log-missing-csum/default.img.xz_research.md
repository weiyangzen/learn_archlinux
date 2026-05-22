# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/063-log-missing-csum/default.img.xz`

## Purpose
Compressed test fixture used by fsck test case `063-log-missing-csum`. It provides a prebuilt corrupted Btrfs image that should make `btrfs check` fail, validating detection of missing log checksum items.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/063-log-missing-csum/default.img.xz`
- File size: 1288 bytes
- File type: `XZ compressed data, checksum CRC64`
- XZ stream info: 1 stream, 1 block, compressed 1288 B, uncompressed 185344 B (181.0 KiB), ratio 0.007
- SHA-256: `20d1212599d6eeab9ec4f3b4f7e3f70c1ff8f9497c0a3651536f7f49800a25e3`

## Dependencies
- Consumed by test harness function `check_all_images` from `tests/common`.
- `extract_image` in `tests/common` decompresses `.img.xz` and restores `*.img.restored` via `btrfs-image -r` when needed.
- Runtime checker is `"$TOP/btrfs" check` invoked by local `test.sh`.

## Integration Role
Located beside `test.sh` and automatically discovered by `check_all_images` (current directory default). This fixture is the data input that drives the expected-failure assertion in test 063.

## Risks
- Opaque binary fixture: intent cannot be audited without specialized Btrfs inspection.
- If fixture corruption pattern drifts from checker logic, test may flip unexpectedly (false pass/fail).
- Small compressed artifact expands to ~181 KiB; accidental manual edits/recompression can silently alter semantics.

## Study Notes
- This file is intentionally non-text and should be treated as immutable test data.
- When debugging regressions, verify hash and decompression metadata first to rule out fixture drift.
