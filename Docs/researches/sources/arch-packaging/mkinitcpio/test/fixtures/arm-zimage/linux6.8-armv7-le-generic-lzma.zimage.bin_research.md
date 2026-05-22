# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv7-le-generic-lzma.zimage.bin

## Purpose
Binary ARM32 Linux `zImage` fixture used by mkinitcpio tests to validate `decompress_cat` handling of `ARM zImage` format for a modern kernel line (`6.8`), little-endian ARMv7 generic target, and LZMA-compressed payload.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv7-le-generic-lzma.zimage.bin`
- Size: `162664` bytes
- File type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `0e36a3a1ed6d6636fa5f1144bf8aaf9e1bd52772bb76a4c61cc9848b93f14027`
- Mtime: `May 22 12:12:29 2026` (local workspace stat)
- Readability: non-text binary; analyzed via metadata, header bytes, strings scan, and nearby source/tests.

## Important Binary Signals
- Header bytes at `0x24`: `18 28 6f 01` (ARM zImage little-endian indicator used by `detect_compression`).
- Header bytes at `0x30`: `01 02 03 04` (CPU little-endian indicator handled by `_arm_zimage_cat`).
- Header bytes at `0x34`: `45 45 45 45` (`have_table_indicator`, expected for >= v4.15 in current parser).
- Prefix contains repeated `DE AD BE EF` words, consistent with fixture generation notes that code bytes were replaced to avoid shipping meaningful machine code.

## Dependencies / Parsing Path
- Consumed by `decompress_cat()` in `sources/arch-packaging/mkinitcpio/functions`.
- Detection path: `detect_compression()` recognizes `ARM zImage` by magic at offset `0x24`.
- Extraction path: `_arm_zimage_cat()` computes `input_data_addr` heuristically from GOT values (< `0x20000`), derives compressed slice size from `piggy_size_addr`, then recursively calls `decompress_cat` on that slice.
- Test harness integration: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` iterates all `*.zimage.bin` fixtures, decompresses each, and `cmp`s output against `test/fixtures/arm-zimage/image.bin`.
- Fixture family documentation: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` (subset rationale across kernel versions/compression/endianness/config variants).

## Integration Role
This file is one point in the ARM zImage fixture matrix and specifically exercises:
- Kernel line `6.8` (documented as “most recent at fixture authoring time”).
- LZMA payload handling through ARM-zImage-specific extraction logic.
- Little-endian ARMv7 generic layout assumptions in parser heuristics.

In practice it guards against regressions where mkinitcpio can detect a zImage wrapper but fails to locate/decompress embedded `input_data` correctly.

## Risks
- Heuristic coupling: `_arm_zimage_cat()` assumes max relevant GOT value under `0x20000`; future kernel/linker layout drift could break extraction despite valid images.
- Fixture representativeness: static binary fixtures may lag emerging kernel format changes; this sample validates a known shape, not all shapes.
- Binary opacity: correctness relies on external provenance and test behavior rather than source-level auditability of contents.

## Study Notes
- For debugging failures, compare this fixture against sibling ARMv7 LE fixtures (`gzip/lz4/lzo/xz`) to isolate compression-specific vs header-layout issues.
- If parser logic changes, re-run the `decompress_cat ARM zImage` BATS case and verify byte-identical output to `image.bin`.
- `README.adoc` indicates fixtures were generated from public-domain payload and transformed with custom `objcopy`; this is relevant for license and supply-chain review.
