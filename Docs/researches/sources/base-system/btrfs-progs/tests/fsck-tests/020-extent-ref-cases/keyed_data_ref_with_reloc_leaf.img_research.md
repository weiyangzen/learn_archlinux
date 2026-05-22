# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_reloc_leaf.img

## Purpose
Crafted metadata fixture combining keyed data references with relocation-tree leaf involvement (`with_reloc_leaf`).

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_reloc_leaf.img`
- Size: 19,456 bytes
- Type: `data`
- SHA-256: `65894ea92845425e6fa8340315d2be9249d40a422492c89ff949a57086f9ec07`
- Signature bytes: `head16=8b669572e2255cbd0000000000000000`, `tail16=00000000000000000000000000000000`

## Important Symbols/Config
- Tied to special `reloc tree` mention in local `test.sh` comments.
- Processed via `check_all_images`; checked with plain `btrfs check` (no expected-failure harness).
- `.img` restoration requires `btrfs-image -r`.

## Dependencies
- `tests/common` restore/discovery flow.
- `btrfs-image`, `btrfs check`.

## Integration Role
Covers rare backreference topology where relocation trees participate, complementing standard keyed-data fixtures.

## Risks
- Relocation-tree semantics can evolve with kernel/userspace changes, making fixture expectations brittle.
- Larger size increases chance of hidden coupling to specific parser implementation details.

## Study Notes
- Multiple printable fragments repeat in `strings`, suggesting richer multi-leaf content than 4 KiB variants.
