# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin

## Purpose
Binary ARM zImage fixture used by mkinitcpio test coverage for `decompress_cat` behavior on ARM kernel image formats. This specific fixture represents a Linux 6.8, ARMv4t, little-endian, generic, DTB-extended, EFI-stub build variant with LZMA compression.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`
- Size: `205312` bytes
- File mode: `-rw-r--r--`
- File type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- Mtime (workspace): `May 22 12:12:29 2026`

## Important Symbols / Configuration Signals
- Filename-encoded attributes:
- `linux6.8`: kernel family/version bucket represented in fixture matrix.
- `armv4t`: ISA class variant.
- `le`: little-endian layout.
- `generic-dtbextend-efistub`: configuration family aimed at DTB/EFI-stub path coverage.
- `lzma`: compression branch under test.

## Dependencies
- Consumed by test harness in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` within test `decompress_cat ARM zImage`, which iterates over all `test/fixtures/arm-zimage/*.zimage.bin`.
- Expected output is byte-compared to `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`.
- Fixture semantics and generation rationale documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
Acts as one member of the ARM zImage compatibility matrix so `decompress_cat` can validate decoding across kernel version, architecture/endianness, boot style, and compression combinations. This file specifically strengthens the ARMv4t EFI-stub + LZMA branch.

## Risks
- Binary fixture drift or accidental regeneration can silently alter coverage intent.
- Filename semantics are contract-like; renames break matrix meaning and test diagnostics.
- Large fixture sets increase repository weight and CI I/O time.
- Binary artifacts are hard to review in diffs; provenance relies on README/process discipline.

## Study Notes
- The fixture set intentionally uses synthetic/reworked payloads (per README) to avoid licensing concerns while preserving file-shape realism.
- Test logic requires successful decompression and empty stderr, then strict `cmp` against canonical `image.bin`; failures localize quickly by fixture basename.
