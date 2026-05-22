# Research: sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/bad_inode_geneartion.img.xz

## Purpose
Prebuilt compressed fsck fixture image for test case `043-bad-inode-generation`, likely representing inode-generation corruption for generic `btrfs check`/`--repair` validation.

## Important Symbols / Config
- Path/name: `bad_inode_geneartion.img.xz` (note upstream typo: `geneartion`).
- Type: `XZ compressed data, checksum CRC64`.
- Compressed size: `2012` bytes.
- Uncompressed size: `3072` bytes (single stream, single block).
- SHA-256: `2f93c78e11e20eff0876ddd72f4f27494f082543ad6f50684a1d2f6ef2a5c696`.

## Dependencies
- `xz` decompression in test helper `extract_image()` (`tests/common`).
- Restored via `btrfs-image -r` flow for `.img` format handling.
- Executed by fsck harness (`tests/fsck-tests.sh`) through `check_all_images()` and `check_image()` using `btrfs check` and `btrfs check --repair --force`.

## Integration Role
- Serves as Type-1 image input in a directory without `test.sh`.
- Included in default and lowmem fsck matrix; lowmem repair execution for this directory is enabled by adjacent `.lowmem_repairable`.

## Risks
- Binary fixture is opaque; semantic drift is hard to detect without hash locking and expected-output validation.
- Very small payload (3 KiB uncompressed) suggests highly crafted state; rewriting/compressing can invalidate intended corruption pattern.
- Filename typo is likely intentional compatibility debt; “fixing” spelling could break historical references or automation assumptions.

## Study Notes
- Decompressed stream is raw binary (`file` reports generic `data`), not human-readable.
- First bytes of decompressed payload were inspected and are non-text binary.
- Provenance should be tracked by path + hash because source-generation steps are not present in this directory.
