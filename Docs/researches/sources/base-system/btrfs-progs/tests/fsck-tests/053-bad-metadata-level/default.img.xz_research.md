# Research: sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level/default.img.xz

## Purpose
Binary corruption fixture for fsck test `053-bad-metadata-level`. It is the input image that should make `btrfs check` fail due to invalid metadata backref level.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level/default.img.xz`
- Size: `2084` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ container info: `1 stream`, `1 block`, uncompressed size `4096` bytes, ratio `0.509`
- Decompressed probe: identified as generic `data` (not self-describing text or ELF/object format)
- Directory context: colocated with `test.sh` in fsck test case `053`; no other fixtures in this directory.

## Important Symbols / Config
- Filename convention `.img.xz` is significant: harness `check_all_images` discovers it and `extract_image` decompresses it before restore/check.

## Dependencies
- Consumed by test harness functions from `tests/common`:
- `check_all_images` (find/load fixture)
- `extract_image` (decompress `.img.xz`, then restore image)
- Tooling dependency at runtime: `xz`, `btrfs-image`, `btrfs check`.

## Integration Role
Acts as the sole corruption specimen for this test directory. The script-defined `check_image()` runs `btrfs check` against the extracted/restored image and expects command failure.

## Risks
- Opaque binary fixture: intent is only inferable from test naming/comments, not from embedded readable metadata.
- Narrow coverage: single 4 KiB payload likely targets one corruption signature; may miss adjacent metadata-level corruption variants.
- Fragility risk: if fixture no longer triggers the expected failure mode, script can still pass/fail for unrelated reasons without inspecting specific diagnostics.

## Study Notes
- This file is a harness-driven artifact, not standalone executable content.
- Best way to understand semantic corruption is to pair with `test.sh` and upstream `btrfs check` behavior/logs during execution.
