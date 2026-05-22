# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-gzip.zimage.bin`

## Purpose
Binary fixture used by mkinitcpio test coverage for ARM zImage parsing/extraction paths. This file is part of the `linux-*.zimage.bin` matrix intended to validate shape/metadata handling across kernel versions, architecture variants, endianness, and compression methods.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-gzip.zimage.bin`
- Size: `186800` bytes
- Mode: `-rw-r--r--`
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `fb5f6fdb119d915f3d6b073484a023056d2482b1bbe18c129545dbdb677b17f2`
- Magic/early bytes observation: starts with repeated `DE AD BE EF` pattern; consistent with fixture README statement that code bytes were replaced to avoid shipping executable kernel code.

## Important Symbols / Configuration Signals
- Encoded variant signal from filename: `linux4.17` + `armv7` + `be8` + `generic` + `gzip`.
- README provenance indicates this set was generated via Linux build system matrix + custom `objcopy` replacement.
- `v4.17` was intentionally included because it exposes parsing-relevant GOT/address-shape behavior not identical to v4.15/v6.8.

## Dependencies and Integration Role
- Fixture family documentation: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.
- Consumed by test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`for zimage in test/fixtures/arm-zimage/*.zimage.bin`).
- Integration behavior: tests extract payload/image from each zImage and compare against canonical `test/fixtures/arm-zimage/image.bin` to assert parser correctness independent of real kernel machine code.

## Risks / Maintenance Concerns
- High coupling to parser heuristics: parser changes may break this fixture subset even when behavior is correct for other real-world kernels; matrix drift risk.
- Binary opacity: difficult to reason about failures without reproducing generation pipeline.
- Naming is semantic contract; renames or accidental replacements can silently reduce coverage for the `v4.17 armv7 be8 gzip` case.

## Study Notes
- Treat as deterministic test artifact, not executable deliverable.
- For troubleshooting, compare outputs against sibling fixtures (`v4.15`, `v6.8`, thumb2/non-thumb2, LE/BE variants) to isolate branch-specific parser regressions.
- README indicates fixture design goals are legal safety (no kernel code) and structure realism (zImage layout preserved), which explains the prominent `DEADBEEF` byte regions.
