# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/066-missing-root-orphan-item/default.img.xz`

## Purpose
Compressed fixture image for fsck test `066-missing-root-orphan-item`, representing a prepared Btrfs on-disk state used to validate check/repair behavior around a missing root orphan item scenario.

## Important Symbols / Config
- Path: `.../066-missing-root-orphan-item/default.img.xz`.
- Size: 13,468 bytes (compressed).
- Type: `XZ compressed data, checksum CRC64`.
- `xz -l` metadata:
  - Streams: 1
  - Blocks: 1
  - Compressed: 13.2 KiB
  - Uncompressed: 16.0 KiB
  - Ratio: 0.822
  - Check: CRC64
- SHA-256: `9a8bb8a9716907a37d9162a040aba773f61ae085bf9fa10c53235ccb93d5cc96`.

## Dependencies
- Consumed by btrfs-progs fsck test scripts/harness in this case directory.
- Requires xz-capable tooling during test preparation/extraction.
- Semantically coupled with the case’s marker file `.lowmem_repairable` for lowmem repair-path execution.

## Integration Role
- Serves as deterministic binary provenance input for regression testing, instead of building the problematic state from scratch each run.
- Fits the documented test-image workflow in `tests/README.md` for `.img.xz` fixtures.
- Anchors behavior verification for test case 066 among sibling fsck regression directories.

## Risks
- Binary fixture is opaque; intent can drift if image regenerated without matching documentation updates.
- Any unnoticed byte-level change can alter expected fsck outcomes; hash pinning is useful for auditability.
- Small fixture may encode version-sensitive filesystem layout assumptions across btrfs-progs/kernel evolutions.

## Study Notes
- For deep debugging, inspect decompressed image with Btrfs metadata tooling and compare against expected fsck diagnostics/repair deltas.
- Keep provenance trace (hash + size + location) in review notes when updating this artifact.
