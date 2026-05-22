# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-gzip.zimage.bin`

## Purpose
Binary ARM zImage fixture used by mkinitcpio tests that validate `decompress_cat` behavior on ARM-wrapped kernels. This variant represents `linux4.17` + `armv5` + `BE-32` + `ixp4xx` + `gzip` in the fixture matrix.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-gzip.zimage.bin`
- Size: `187000` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- Mode: `-rw-r--r--`
- MTime (local): `May 22 12:12:29 2026`
- SHA-256: `08075800f8805f827f8e965031f19864b868eb0b8b0b42c4939d481f8849a298`
- SHA-1: `12d7bedc9a057b8d1c6d4f1682fb5c096d52f0bb`

Surrounding fixture context from sibling `test/fixtures/arm-zimage/README.adoc`:
- zImage artifacts were generated from Linux build-system runs over many version/config/compression combinations.
- Executable machine code was intentionally replaced with repeated `0xDEADBEEF` to avoid licensing/security issues while preserving structural shape needed for tests.
- Repository keeps a representative subset of a much larger generated corpus.

## Important Symbols / Config Signals
This is binary, so there are no source symbols; important signals are encoded by filename and header bytes:
- Filename dimensions: `linux4.17`, `armv5`, `be32`, `ixp4xx`, `gzip`.
- Initial bytes include repeated `DE AD BE EF`, matching documented fixture sanitization strategy.
- Extension `.zimage.bin` indicates ARM zImage wrapper format, not a raw gzip stream.

## Dependencies
- Primary consumer: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` test `"decompress_cat ARM zImage"`.
- Baseline comparison payload: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`.
- Matrix rationale and generation details: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
During test execution, `functions.bats` iterates over `test/fixtures/arm-zimage/*.zimage.bin`, runs `decompress_cat` on each fixture, and requires output bytes to match `image.bin` exactly with empty stderr. This file specifically contributes coverage for the `BE-32` + `ixp4xx` + `gzip` branch of the ARM compatibility matrix.

## Risks
- Binary opacity: content cannot be semantically reviewed like source; integrity checks should rely on hash + size + expected test behavior.
- Coverage erosion risk if replaced/renamed without coordinated matrix intent.
- Comment drift risk: test comment references `README.md`, while fixture documentation file is `README.adoc`.

## Study Notes
- If this fixture fails while others pass, prioritize parser/offset logic tied to big-endian ARM variants before compressor-specific paths.
- Compare behavior with sibling files sharing `linux4.17-armv5-be32-ixp4xx-*` but different compression suffixes (`lz4/lzma/lzo/xz`) to isolate compression vs wrapper parsing faults.
