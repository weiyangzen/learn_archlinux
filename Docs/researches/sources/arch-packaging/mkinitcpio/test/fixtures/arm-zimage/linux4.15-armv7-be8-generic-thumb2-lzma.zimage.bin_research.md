# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-lzma.zimage.bin

## File nature
- Type: binary fixture (not human-readable source)
- `file(1)`: Linux kernel ARM boot executable zImage (big-endian)
- Size: 149,688 bytes
- SHA-256: `7abfa772d282d27933e06222144ee10fb4ab9cbd233786f2d5bc415891908227`
- Mtime (local checkout): 2026-05-22 12:12:29

## Purpose
- Serves as a deterministic ARM32 zImage test fixture for `mkinitcpio` decompression logic.
- Specifically represents kernel `4.15`, ARMv7 `BE-8`, `thumb2`, `lzma` variant, used to validate parser behavior across architecture/endianness/compression combinations.

## Important symbols/config encoded by filename
- `linux4.15`: minimum supported kernel generation in this fixture set.
- `armv7`: ARM architecture target.
- `be8`: big-endian instruction/data model variant that exercises endian-sensitive header/GOT parsing.
- `generic-thumb2`: Thumb-2 build profile variant.
- `lzma`: compressed payload algorithm that must be detected then decompressed via toolchain path (`xzcat` in project logic).

## Dependencies and execution path
- Consumed by test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` case).
- Runtime dependency chain under test:
  - `decompress_cat()`
  - `_arm_zimage_cat()` ARM zImage parser/locator
  - `detect_compression()` for embedded payload detection
  - decompressor backend for `lzma` path
- Output is compared byte-for-byte against sibling fixture `test/fixtures/arm-zimage/image.bin`.

## Integration role in repository
- Part of a larger ARM zImage fixture matrix under `test/fixtures/arm-zimage/` spanning kernel versions, compression formats, endianness modes, and boot variants.
- Helps prevent regressions in heuristic extraction logic (`input_data_addr` search, endian interpretation, offset handling) for non-x86 kernel image handling in `mkinitcpio/functions`.

## Provenance and fixture context
- Local `README.adoc` in the same fixture directory documents that these zImages are generated artifacts used for shape/format testing rather than shipping real kernel machine code.
- The fixture family is intentionally representative (not exhaustive) across major compatibility axes.

## Risks / maintenance concerns
- Binary fixture drift or accidental regeneration can silently invalidate test assumptions; checksum pinning in research docs helps auditability.
- Heuristic parser logic in `_arm_zimage_cat()` depends on structural properties (GOT range, table markers, minimum compressed sizes); future kernel layout shifts may require fixture set refresh.
- Because this is binary-only, semantic intent is conveyed primarily by naming convention and nearby docs; renames without synchronized test/docs updates can reduce traceability.

## Study notes
- This file is best understood as one matrix point: `(v4.15, armv7, be8, thumb2, lzma)`.
- When debugging ARM zImage extraction failures, compare this fixture against adjacent variants in same directory (e.g., gzip/lz4/lzo/xz or LE variant) to isolate compression vs endianness vs instruction-set effects.
