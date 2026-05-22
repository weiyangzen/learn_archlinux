# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-gzip.zimage.bin

## Purpose
Binary ARM zImage fixture used by `mkinitcpio` tests to validate ARM32 self-decompressing kernel extraction for the `zbootrom`/ARMv4 little-endian path with `gzip` payload compression characteristics.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-gzip.zimage.bin`
- Size: `187784` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `d3d91dc2491bbc28af7aa3dce73e4a0176385de8dd78a12e6a932b2b74b3bbe0`
- Directory context: located in `test/fixtures/arm-zimage/`, a curated matrix of generated ARM zImage variants used for regression testing.
- Fixture provenance context (`README.adoc`): generated via kernel build tooling and sanitized with repeated `0xDEADBEEF` machine-code replacement to avoid bundling live executable code while preserving file shape.

## Important Symbols / Config Signals
The filename encodes the key scenario dimensions:
- `linux4.17`: kernel generation selected as a format-coverage case in fixture curation.
- `armv4-le-sa1100`: old ARMv4 little-endian StrongARM/SA1100 profile.
- `zbootrom`: non-zero `CONFIG_ZBOOT_ROM_TEXT` scenario affecting address handling in parser logic.
- `gzip`: compression path that triggers `_arm_zimage_cat` special-size adjustment for gzip trailer behavior.

Observed header-level markers from local byte inspection align with parser expectations in `functions:_arm_zimage_cat()`:
- ARM zImage endian marker present at `0x24` (`18 28 6f 01` in bytes).
- CPU endian indicator bytes present at `0x30` (`01 02 03 04`).
- `have_table_indicator` present at `0x34` (`45 45 45 45`).

## Dependencies and Consumers
- Direct consumer loop: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test iterates `test/fixtures/arm-zimage/*.zimage.bin`).
- Parsing/extraction implementation under test: `sources/arch-packaging/mkinitcpio/functions`, especially `_arm_zimage_cat`, `detect_compression`, and `decompress_cat`.
- Expected payload comparator: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`.
- Fixture family specification: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
Acts as a regression sentinel for one specific corner of the ARM zImage compatibility matrix: older ARMv4 `zbootrom` layout plus gzip compression. It helps verify that mkinitcpio’s heuristic extraction of `input_data_addr` and decompression handling remains stable across non-generic ARM boot image formats.

## Risks
- Binary opacity: semantic intent is inferred from provenance and naming; internal payload cannot be audited like source text.
- Heuristic sensitivity: `_arm_zimage_cat` depends on structural assumptions (GOT scan, `<0x20000` bound); malformed fixture updates could produce false confidence or noisy failures.
- Matrix coupling: this fixture is meaningful only as part of the larger variant set; accidental deletion or renaming reduces coverage without obvious compile-time signals.

## Study Notes
- Treat as immutable test artifact; do not hand-edit.
- If failures involve this fixture, inspect stderr from the BATS subtest and `_arm_zimage_cat` branches (`too old`, `input_data_addr` discovery, gzip size adjustment).
- For fixture regeneration, preserve filename schema and matrix dimensions so automated sweep tests continue to exercise the same compatibility surface.
