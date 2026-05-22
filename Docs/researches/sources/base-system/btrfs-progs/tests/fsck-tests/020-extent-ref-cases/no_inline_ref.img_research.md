# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_inline_ref.img

## Purpose
Fixture for an extent item intentionally lacking inline references (`no_inline_ref`), a case explicitly called out in test comments.

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_inline_ref.img`
- Size: 4,096 bytes
- Type: `data`
- SHA-256: `f4bdfa0c4d6c9cc6351bdb4f5f6b1341db98231648c083f23b411bbdf06efbf8`
- Signature bytes: `head16=8b669572e2255cbd0000000000000000`, `tail16=00000000000000000000000000000000`

## Important Symbols/Config
- Mentioned directly in `020-extent-ref-cases/test.sh` case list.
- Restored via `btrfs-image -r` and checked by `$TOP/btrfs check`.
- Included through generic `check_all_images` traversal.

## Dependencies
- `tests/common` harness, `btrfs-image`, `btrfs`.

## Integration Role
Ensures fsck accepts valid extent metadata variants that omit inline refs, preventing over-strict validation regressions.

## Risks
- If checker assumptions harden unintentionally, this case is prone to false positives.
- 4 KiB footprint may miss interactions with neighboring-tree state.

## Study Notes
- No printable strings recovered, consistent with compact opaque metadata payload.
