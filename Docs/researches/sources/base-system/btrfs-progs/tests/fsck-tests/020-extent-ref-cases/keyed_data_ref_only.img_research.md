# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_only.img

## Purpose
Targeted metadata fixture representing a keyed-data-reference-only scenario (absence of alternate ref forms).

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_only.img`
- Size: 4,096 bytes
- Type: `data`
- SHA-256: `adb9d45ef3e97bbc61f8d3e29728db23a982d151ee0c913032ee0057f205717a`
- Signature bytes: `head16=8b669572e2255cbd0000000000000000`, `tail16=00000000000000000000000000000000`

## Important Symbols/Config
- Included by glob scan in `check_all_images`.
- `.img` lifecycle: restore by `btrfs-image -r`, check via `$TOP/btrfs check`.
- Filename qualifier `only` signals intentional exclusion of mixed-reference variants.

## Dependencies
- `tests/common` extraction/check wrappers.
- `btrfs-image`, `btrfs` userland binary.

## Integration Role
Separates minimal keyed-data reference validation from combined or shared-leaf scenarios, improving diagnostic precision on regressions.

## Risks
- Behavior attribution relies on naming convention; exact tree composition is not explicit in text.
- Potential overlap with `keyed_data_ref.img` can cause ambiguous failure triage without deeper dumps.

## Study Notes
- `strings` shows short printable fragments, useful only as provenance fingerprints, not semantics.
