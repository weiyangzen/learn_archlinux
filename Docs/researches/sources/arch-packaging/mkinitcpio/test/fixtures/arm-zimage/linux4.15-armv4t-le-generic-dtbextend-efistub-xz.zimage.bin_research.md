# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-xz.zimage.bin`

## Purpose
Binary ARM zImage test fixture used by mkinitcpio tests to validate ARM zImage payload extraction for the `xz` compression variant in a `linux4.15` / `armv4t` / `le` / `generic` / `dtbextend` / `efistub` build profile.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-xz.zimage.bin`
- Size: `193024` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `04dcd80c1f09131c3722373cab0dc1fb8178fa1b0871209fedfd9b4aa14b96cd`
- MD5: `ca9158abf7420e93a088cba3f02c7070`
- Header evidence:
  - Offset `0x24`: `18 28 6f 01` (little-endian ARM zImage header indicator)
  - Offset `0x30`: `01 02 03 04` (little-endian CPU-endian marker)
  - Offset `0x34`: `45 45 45 45` (new-enough table marker expected by mkinitcpio logic)
- Compression signature evidence:
  - XZ magic (`FD 37 7A 58 5A 00`) found at byte offset `49255`
- Surrounding fixture context:
  - Located in a large ARM zImage matrix (`test/fixtures/arm-zimage/*.zimage.bin`) spanning kernel versions and compression algorithms.
  - Repository README (`test/fixtures/arm-zimage/README.adoc`) states payloads were generated for representational coverage and machine code was replaced with repeating `0xDEADBEEF` patterns to avoid license issues and reduce risk.

## Important Symbols / Config Signals
- Filename-encoded profile signals:
  - `linux4.15`: earliest supported kernel baseline in fixture set.
  - `armv4t-le`: ARMv4T, little-endian profile.
  - `dtbextend-efistub`: targets code paths where boot args from bootloader and DT are merged; documented as producing large `input_data_addr` values.
  - `xz`: validates xz decompression path.
- Internal bytes observed at file start include repeated `de ad be ef`, matching fixture-generation notes.

## Dependencies
- Consumer logic: `sources/arch-packaging/mkinitcpio/functions` (`_arm_zimage_cat`, `decompress_cat`, `detect_compression`).
- Test harness: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` test `decompress_cat ARM zImage` iterates all `.zimage.bin` fixtures and compares output against `test/fixtures/arm-zimage/image.bin`.
- Tool dependencies at runtime for extraction path: `od`, `tail`, `head`, `xzcat` (via compression detection/dispatch).

## Integration Role
This fixture is one member of the ARM zImage compatibility matrix used to prevent regressions in mkinitcpio’s ARM zImage parsing heuristics. During tests, `decompress_cat` must locate and decompress the embedded payload from this file and produce byte-identical output to `image.bin` with no stderr.

## Risks
- Heuristic sensitivity: `_arm_zimage_cat` relies on GOT-scanning and `val < 0x20000` assumptions; malformed or future layout changes may break extraction.
- Fixture drift risk: if regenerated with different kernel/build tooling, offsets/magic distribution can change and silently impact coverage assumptions.
- Binary opacity: difficult to review semantically; integrity should be monitored by hash and fixture metadata.

## Study Notes
- This file is intentionally binary and not human-readable source.
- For debugging extraction failures, compare this fixture against sibling files with same profile but different compression (`gzip/lz4/lzma/lzo`) to isolate compression-specific vs parser-specific regressions.
