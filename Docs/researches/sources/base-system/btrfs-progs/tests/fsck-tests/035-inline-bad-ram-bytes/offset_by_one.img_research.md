# Research: sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes/offset_by_one.img

## Purpose
Binary fixture image used by the btrfs-progs `fsck-tests` case `035-inline-bad-ram-bytes`. It is intended to reproduce an old inline-extent metadata regression (ram_bytes offset-by-one) so `btrfs check`/fsck logic can detect and repair corruption.

## Important Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes/offset_by_one.img`
- Size: `3072` bytes
- Mode: `-rw-r--r--`
- Type (`file`): `data` (non-text binary blob)
- SHA-256: `e780b0b5dd7799e6067dd140fbd5e561d43f9405c9414463cee708dd876ac516`

## Dependencies
- Consumed by local test harness via `check_all_images` in sibling `test.sh`.
- Requires btrfs test framework utilities from `tests/common` (indirect through `test.sh`).

## Integration Role
Acts as the primary corrupted filesystem input for this test directory. The generic image-scanning helper (`check_all_images`) will run fsck/check flow against this image, making it the key artifact validating corruption detection behavior.

## Risks
- Binary fixture is opaque; accidental overwrite/regeneration can silently change expected fsck behavior.
- Very small image (`3 KiB`) suggests it is minimized for one edge case; unrelated checker changes may produce fragile pass/fail shifts.
- No inline self-describing metadata in the blob; maintainers must rely on test naming/comments for intent.

## Study Notes
- The filename `offset_by_one.img` and directory name tightly map to the historical bug class.
- Best practice for future updates: preserve checksum history in commit messages when replacing fixture images.
