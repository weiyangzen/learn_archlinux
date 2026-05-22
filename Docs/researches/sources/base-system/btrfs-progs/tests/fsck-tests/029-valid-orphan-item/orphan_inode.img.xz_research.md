# Research: sources/base-system/btrfs-progs/tests/fsck-tests/029-valid-orphan-item/orphan_inode.img.xz

## Purpose
Compressed filesystem test image fixture used by btrfs-progs fsck test `029-valid-orphan-item` to validate `btrfs check` behavior on a known orphan-item scenario.

## Type and Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/029-valid-orphan-item/orphan_inode.img.xz`
- Size: `1620` bytes (compressed)
- Detected type: `XZ compressed data, checksum CRC64`
- Container metadata (`xz -lv`):
- Streams: 1
- Blocks: 1
- Uncompressed size: 3072 B
- Compression ratio: ~0.527

## Important Content Characteristics
- Binary test artifact; content is not directly human-readable in repository form.
- Small uncompressed footprint (3 KiB) indicates a minimal crafted image, likely purpose-built to exercise a narrow fsck edge case.

## Dependencies
- Consumed by `test.sh` through the shared test harness function `check_all_images`, which typically discovers `*.img*` fixtures in the test directory.
- Requires `xz` support in the surrounding test infrastructure/tooling when extraction is needed by harness flows.

## Integration Role
- Serves as the canonical input that should contain a valid orphan item state.
- Enables regression coverage for behavior where orphan markers exist legitimately and must not be reported as corruption.

## Risks
- Binary fixture is opaque in code review; accidental replacement can silently alter expected semantics.
- Tight coupling to harness discovery conventions; renaming may make the test inert if discovery relies on file patterns.
- If future `btrfs check` output changes, this fixture may need expectation/harness updates even if underlying behavior is correct.

## Study Notes
- If deeper validation is needed, unpack to a temporary location and inspect with btrfs utilities (`btrfs inspect-internal`) in an isolated workflow.
- Keep checksum/size history in mind during fixture updates to detect unintended drift.
