# Research: sources/base-system/btrfs-progs/tests/fsck-tests/068-orphan-dev-extent/default.img.xz

## Purpose
Binary fsck fixture for case `068-orphan-dev-extent`; provides crafted filesystem state consumed by the generic fsck image workflow.

## Important Symbols / Config
- Filename pattern: `*.img.xz` (picked up by `check_all_images()` in `tests/common`).
- Extraction/usage path:
  - `extract_image()` decompresses `.img.xz` and restores via `btrfs-image -r`.
  - `check_image()` runs failing `btrfs check`, then `btrfs check --repair --force`, then verification `btrfs check`.
- Neighbor marker `.lowmem_repairable` enables lowmem repair-mode override for this case.

## Dependencies
- Tools: `xz`, `btrfs-image`, `btrfs`.
- Harness scripts: `tests/fsck-tests.sh`, `tests/common`, `tests/common.local`.

## Integration Role
This file is the only corruption payload in `068-orphan-dev-extent/` (no local `test.sh`), so `fsck-tests.sh` treats the directory as a type-1 image case and drives it entirely through shared helper logic.

## Risks
- Opaque binary fixture: intent is not self-describing without harness + historical bug context.
- Any byte-level change can invalidate the corruption scenario or alter expected diagnostics.
- Compression/container corruption fails setup before fsck logic is exercised.

## Study Notes
- Local metadata/provenance:
  - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/068-orphan-dev-extent/default.img.xz`
  - Size: `1784` bytes
  - Type: `XZ compressed data, checksum CRC64`
  - XZ layout: `1` stream, `1` block, uncompressed size `3072` bytes
  - SHA-256: `8c28ed64cc62d8c81b4cd5ed0c251d63755e1d6411014c556a7a1bafb2dbb586`
- Decompressed byte sample is structured binary data (`file` on stream reports generic `data`), consistent with a compact crafted filesystem artifact.
