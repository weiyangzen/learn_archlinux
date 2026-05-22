# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin

## Purpose
Binary ARM `zImage` fixture used by mkinitcpio test coverage for `decompress_cat` handling of ARM kernels. This specific sample represents a Linux 4.15, ARMv4t little-endian, `dtbextend` + `efistub` build compressed with `lzma`.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`
- Size: `188928` bytes
- Mode: `-rw-r--r--`
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `9156de24dceeff7ae2ca37243df1251f02fc245ad206c7e255247285710081b2`
- Magic/shape hint: initial bytes include repeated `DE AD BE EF`, matching fixture-generation notes that executable machine code was replaced with deterministic garbage patterns.

## Important Symbols / Config Signals
- Encoded in filename and fixture matrix dimensions:
- `linux4.15`: oldest supported kernel line in this fixture set.
- `armv4t-le`: ARMv4t little-endian target.
- `generic-dtbextend-efistub`: configuration variant selected because these builds expose large `input_data_addr` behavior in generated images.
- `lzma`: compression mode expected to be detected and decompressed by test logic.

## Dependencies and Integration Role
- Consumed by `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` in test `decompress_cat ARM zImage`.
- Test loop iterates all `test/fixtures/arm-zimage/*.zimage.bin`, runs `decompress_cat`, and validates output equality against `test/fixtures/arm-zimage/image.bin`.
- The fixture set is documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`, including generation method and rationale.

## Risks / Maintenance Notes
- Binary fixture is opaque for line-level review; confidence depends on checksum pinning and fixture provenance docs.
- Renaming this file or changing naming schema can silently reduce matrix coverage semantics (arch/version/compression/config dimensions are encoded in filename).
- Replacing fixture bytes without regenerating the whole representative set may skew decompression behavior coverage.

## Study Notes
- This artifact is intentionally synthetic: README states real code was replaced to avoid licensing issues and to keep focus on file structure rather than executable behavior.
- Best validation strategy is regression-style: keep checksum stable, and ensure `decompress_cat` output remains byte-identical to shared payload `image.bin`.
