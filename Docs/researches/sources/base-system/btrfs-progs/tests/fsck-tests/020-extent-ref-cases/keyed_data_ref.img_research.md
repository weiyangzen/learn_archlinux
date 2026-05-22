# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref.img

## Purpose
Metadata fixture for keyed data-reference handling (`keyed_data_ref`) in Btrfs extent-ref consistency checks.

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref.img`
- Size: 4,096 bytes
- Type: `data`
- SHA-256: `183b103c0674af5b974f4d0121b4aff6d9de8340bfd2b682f05c8129582c827f`
- Signature bytes: `head16=8b669572e2255cbd0000000000000000`, `tail16=00000000000000000000000000000000`

## Important Symbols/Config
- Consumed by `check_all_images` and checked through custom `check_image` wrapper in local `test.sh`.
- Uses `btrfs-image -r` restore path from `tests/common`.
- Name indicates keyed data reference case distinct from keyed block reference.

## Dependencies
- `btrfs-image`, `btrfs check`, shell helpers in `tests/common`.

## Integration Role
Baseline keyed-data case within the extent-ref family; expected to pass fsck without repair path invocation in this test.

## Risks
- Compact single-page image may not cover multi-leaf cross-reference behavior.
- Opaque fixture generation process can reduce maintainability.

## Study Notes
- No printable strings extracted at `-n 8`, consistent with dense binary metadata.
