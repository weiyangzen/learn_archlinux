# Research: sources/base-system/btrfs-progs/tests/fsck-tests/002-bad-transid/default_case.img

## Purpose
Binary corruption fixture for fsck case `002-bad-transid`. It is an image-only input used by the generic fsck harness to validate that `btrfs check` detects corruption first and can then repair/re-verify the restored image.

## Important Symbols / Config
- File name convention: `default_case.img`; auto-discovered by `check_all_images()` in image-only fsck test directories.
- Test case selector: directory name `002-bad-transid` encodes scenario intent (bad transaction/generation metadata path).
- Generic fsck flow from `common`:
  - `check_image()` runs `btrfs check` expecting failure,
  - then `btrfs check --repair --force`,
  - then a final clean `btrfs check` pass.

## Dependencies
- `sources/base-system/btrfs-progs/tests/fsck-tests.sh` (walks each case directory; chooses generic image mode when no `test.sh` exists).
- `sources/base-system/btrfs-progs/tests/common` (`extract_image`, `check_all_images`, `check_image` orchestration).
- Runtime binaries required by harness: `btrfs`, `btrfs-image`, `btrfs-corrupt-block`, `btrfstune`.

## Integration Role
This file is the only payload in its case directory, so it is the single artifact driving `002-bad-transid` behavior during `fsck-tests.sh` runs. Because it is `.img`, the harness restores it via `btrfs-image -r` to `default_case.img.restored` before check/repair steps.

## Risks
- Opaque fixture: semantic intent is mostly in directory naming; there is no local `test.sh` or prose description in the case folder.
- Byte-level drift will silently alter expected fsck outcomes and may cause fragile regressions.
- Non-deterministic toolchain differences (btrfs-progs version/features) can change diagnostics around the same fixture.

## Study Notes
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/002-bad-transid/default_case.img`.
- File metadata: regular file, size `4096` bytes (`4 KiB`), mode `-rw-r--r--`.
- Type probe: `file` identifies it as generic `data` (no direct format label).
- Full-byte inspection completed (`xxd` over offsets `0x0000`-`0x0FFF`).
- Structural observations from full dump:
  - Non-zero structured header-like region near `0x0000`.
  - Large zero-filled ranges.
  - Several compressed-looking blocks beginning at `0x0400` with repeated `78 DA` signatures.
  - Final region mostly sparse/zero padded with isolated non-zero bytes.
- `strings` extraction yields mostly short noise fragments; no reliable human-readable provenance text embedded.
