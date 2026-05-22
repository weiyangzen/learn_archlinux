# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/069-unknown-fs-tree-key/unknown_key_empty.img.xz`

## Purpose
Binary fixture used by fsck test `069-unknown-fs-tree-key` to trigger `btrfs check` failure on unknown key types in subvolume trees.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/069-unknown-fs-tree-key/unknown_key_empty.img.xz`
- File size: `2084` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ stream info: `1` stream, `1` block
- Uncompressed size: `4096` bytes
- Compression ratio: `0.509`
- Directory context: colocated with `test.sh` only, indicating a single-purpose fixture for this case.

## Dependencies
- Consumed by harness flow in `test.sh` via `check_all_images`.
- Requires `xz` support in test tooling path when fixture extraction is needed by the framework.
- Interpreted by `btrfs check` as filesystem image input.

## Integration Role
- Serves as deterministic corruption sample for regression testing in `btrfs-progs/tests/fsck-tests`.
- Encapsulates edge-case on-disk metadata without constructing it at runtime, keeping test execution fast and reproducible.

## Risks
- Binary fixture is opaque in code review; accidental corruption/replacement is hard to detect by inspection.
- Small size suggests crafted minimal image; any harness change that alters decompression/loading path may invalidate test intent.
- If `btrfs check` behavior evolves to more granular statuses, this fixture may require expectation updates in companion script.

## Study Notes
- The uncompressed 4 KiB footprint implies a minimal filesystem image crafted specifically for this negative-path assertion.
- For deeper validation, pair fixture with expected stderr snapshots in future if suite policy permits stronger assertions.
