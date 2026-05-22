# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/inline_regular_coexist.img

## Purpose
Metadata-dump fixture for a coexistence edge case between inline extents and regular extent records.

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/inline_regular_coexist.img`
- Size: 4,096 bytes
- Type: `data`
- SHA-256: `b2329b4f50f4dddd1dfe48547ee64dffa100e5d11ecaac9fb30e21646ecffd9a`
- Signature bytes: `head16=8b669572e2255cbd0000000000000000`, `tail16=00000000000000000000000000000000`

## Important Symbols/Config
- Participates through `check_all_images` traversal in `020-extent-ref-cases/test.sh`.
- `.img` restoration path relies on `btrfs-image -r` in `tests/common`.
- Case name indicates intended coverage of mixed inline/regular extent accounting.

## Dependencies
- `btrfs-image`, `btrfs check`, `tests/common` helpers.

## Integration Role
Regression guard against incorrect fsck assumptions that inline and regular forms are mutually exclusive in all metadata states.

## Risks
- Semantics are filename-driven; internal tree content is not human-readable directly.
- Future parser strictness changes can surface brittle expectations.

## Study Notes
- One 8-char printable token appears in `strings`, but not enough for structural interpretation.
