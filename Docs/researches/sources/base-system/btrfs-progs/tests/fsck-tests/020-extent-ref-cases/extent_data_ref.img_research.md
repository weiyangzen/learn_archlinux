# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/extent_data_ref.img

## Purpose
Metadata-dump image targeting extent data backreference handling (`extent_data_ref`) in `btrfs check`.

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/extent_data_ref.img`
- Size: 6,144 bytes
- Type: `data` (binary metadata dump)
- SHA-256: `db7ca34f453350d164d0ee2ad3dcf63c8deb6896c1156179473adb1a4d16b6a5`
- Signature bytes: `head16=8b669572e2255cbd0000000000000000`, `tail16=00000000000000000000000000000000`

## Important Symbols/Config
- Executed via directory `test.sh` override: `check_image() { run_check "$TOP/btrfs" check "$1"; }`.
- `tests/common::extract_image` restores `.img` fixtures through `btrfs-image -r` into `.img.restored`.
- Case label implies focus on `EXTENT_DATA_REF` relationship validation.

## Dependencies
- `btrfs-image` (restore from `.img`), `btrfs check`.
- Shell harness functions from `tests/common`.

## Integration Role
Provides a compact crafted state to verify that extent-data-reference structures are accepted and interpreted correctly by fsck.

## Risks
- No embedded textual schema; intent is inferred from filename conventions.
- Small fixture size may miss interactions present in larger multi-tree states.

## Study Notes
- Shares the same leading 16-byte signature as most `.img` files in this case set, indicating common fixture generation pipeline.
