# Research: sources/base-system/btrfs-progs/tests/fsck-tests/012-leaf-corruption/good.img.xz

## Purpose
`good.img.xz` is the baseline Btrfs filesystem image fixture used by the paired `test.sh` fsck test. The script extracts it, mutates specific leaf-checksum bytes to induce controlled corruption, then validates `btrfs check` recovery behavior.

## File Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/012-leaf-corruption/good.img.xz`
- Size: `186392` bytes
- Type: `XZ compressed data, checksum CRC64`
- Readability: binary compressed image (not human-readable text)

## Important Embedded Role (Inferred from Test Harness)
- Consumed via `extract_image ./good.img.xz` in local `test.sh`.
- Serves as a known-good starting state before targeted corruption at byte offsets `4206592` and `20905984` in the extracted image.
- Expected to contain inode/lost+found recovery cases referenced by the test’s inode expectation table.

## Dependencies
- Test helper path and decompression flow provided by `tests/fsck-tests/common` (via `extract_image`).
- Runtime tools in the script path: `btrfs-image`, `dd`, mount/umount, `find`, `stat` (some through `$SUDO_HELPER`).

## Integration Role
- Fixture for regression coverage of leaf-corruption recovery specifically for metadata leaves without regular/preallocated data extents.
- Works as immutable input data for deterministic corruption/recovery assertions in `012-leaf-corruption/test.sh`.

## Risks
- Any fixture drift (replacing image content while keeping filename) can invalidate hard-coded offsets/inode expectations and create false failures.
- Binary artifact cannot be reviewed semantically without decompression and Btrfs tooling, so provenance control matters.
- Compression/container integrity issues would fail early at extract stage and mask intended fsck logic checks.

## Study Notes
- Keep this file version-locked with its companion script; offsets and inode expectations are tightly coupled.
- If regenerating fixture, re-derive corruption offsets and `lost+found` assertions together.
