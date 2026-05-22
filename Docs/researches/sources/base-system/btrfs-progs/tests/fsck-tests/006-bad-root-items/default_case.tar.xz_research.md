# Research: sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/default_case.tar.xz

## Purpose
Binary test fixture archive for `btrfs-progs` fsck test `006-bad-root-items`; provides a corrupted filesystem image used to validate `btrfs check` detection and repair flow.

## Provenance and metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/default_case.tar.xz`
- Size: `24,980` bytes
- Type: `XZ compressed data, checksum CRC64`
- SHA-256: `9f448a87cfb03ec2a73b900cb0d8a37fa176663e61913458a140ce0e8a00c869`
- Archive member listing: one file `test.img` (tar header reports `2147483648` bytes, mtime `2014-10-17`, owner/group `fdmanana`)

## Important contents/config
- Packed payload filename is fixed as `test.img`; `test.sh` assumes this exact name.
- Tar extraction in test uses `tar --no-same-owner -xJf` to avoid owner mapping issues.

## Dependencies
- Consumed by sibling script `test.sh` in the same directory.
- Runtime dependency chain: `tar`/`xz` for extraction, then `check_image` from `tests/common` which calls `btrfs check`, `btrfs check --repair --force`, and a final `btrfs check` pass.

## Integration role
- Represents the “default” root-item corruption case in pair with `skinny_case.tar.xz`.
- Acts as regression data ensuring corruption is detected first (must fail), then repair succeeds, then clean verification succeeds.

## Risks
- Archive expands to a very large sparse image (`2 GiB` logical size), so tooling that does not preserve sparse behavior may consume significant disk space.
- Fixture semantics are opaque in binary form; corruption details are not discoverable without filesystem-level forensic tooling.
- If `test.img` naming or tar structure changes, `test.sh` will fail without fallback.

## Study notes
- This fixture is intentionally compact on disk yet large logically, typical of sparse test images.
- Timestamp/owner metadata suggests historical upstream-crafted corpus reused for long-term fsck regression coverage.
