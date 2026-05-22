# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_skinny_ref.img

## Purpose
Covers non-skinny reference format handling (`no_skinny_ref`) in extent-ref fsck logic.

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_skinny_ref.img`
- Size: 3,072 bytes
- Type: `data`
- SHA-256: `2c2667695b8e23e81b7517bc63164979f62396ed2acc6dccd6efeffadf982ca0`
- Signature bytes: `head16=8b669572e2255cbd0000000000000000`, `tail16=000000000000279901ebc930c6000000`

## Important Symbols/Config
- Listed in local `test.sh` comment block as a principal reference-type case.
- Uses `.img` restore path (`btrfs-image -r`), then `btrfs check` through `run_check`.
- Unique 3 KiB size differentiates it from most 4 KiB minimal fixtures.

## Dependencies
- `tests/common` functions, `btrfs-image`, `btrfs`.

## Integration Role
Regression guard for older/non-skinny reference encoding compatibility in userspace fsck.

## Risks
- Uncommon size/layout may trigger environment/tooling assumptions (alignment or block-size expectations).
- Tail bytes differ from peer fixtures, suggesting specialized packing that may be fragile.

## Study Notes
- Most `.img` fixtures end with zero tail bytes; this one does not, supporting its role as a deliberately distinct format edge case.
