# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/block_group_item_false_alert.raw.xz

## Purpose
Compressed raw Btrfs filesystem image used in fsck test case `020-extent-ref-cases` to guard against a historical low-memory false alert around block-group/first-extent placement.

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/block_group_item_false_alert.raw.xz`
- Size: 47,792 bytes
- Type: `XZ compressed data, checksum CRC64`
- SHA-256: `2278e9b6ed23b7e8b9d9721d0c2f33a6b96bfbd44464c6c04bdf4f28ab21b8ac`
- Signature bytes: `head16=fd377a585a000004e6d6b44602002101`, `tail16=f573df0414173b30030000000004595a`

## Important Symbols/Config
- Covered by local `test.sh` in same directory via `check_all_images` and overridden `check_image()`.
- Name aligns with comment in `test.sh`: `block_group_item_false_alert` lowmem regression scenario.
- Extraction path in `tests/common::extract_image`: `*.raw.xz` is decompressed with `xz` and renamed to `*.raw.restored` (no `btrfs-image -r` step for raw dumps).

## Dependencies
- Test harness: `tests/common`, `run_check`, `check_all_images`, `extract_image`.
- Runtime tools: `xz`, `btrfs check` (from `$TOP/btrfs`).

## Integration Role
Acts as a direct filesystem payload for read-only integrity validation in this case suite; expected to pass `btrfs check` without raising the known false-positive condition.

## Risks
- Binary fixture is opaque; semantic intent is encoded mostly in filename and test comments.
- Toolchain behavior changes (`xz`, `btrfs check` parsing of crafted layouts) can alter outcomes without file changes.

## Study Notes
- This is the only manifest entry in this subset that is raw-compressed (`.raw.xz`), so its decode/restore path differs from `.img` metadata-dump fixtures.
- For deep analysis, inflate and inspect with Btrfs internal dump tooling in an isolated environment.
