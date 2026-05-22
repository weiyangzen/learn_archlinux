# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzma.zimage.bin`

## Purpose
Binary test fixture used by mkinitcpio ARM zImage decompression tests. It represents a Linux 4.17 ARMv7 BE-8 zImage variant with LZMA-compressed payload characteristics, validating that `decompress_cat` can correctly locate and extract embedded image data from ARM zImage layout heuristics.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzma.zimage.bin`
- Size: `151704` bytes
- Mode: `-rw-r--r--`
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- mtime in workspace: `May 22 12:12:29 2026`
- Binary signature observations:
  - Header region includes repeated `0xDEADBEEF` patterns.
  - Endianness indicators visible in header bytes include `0x016f2818` and `0x04030201`, consistent with big-endian header/CPU interpretation paths.
  - `strings` output is mostly high-entropy/non-semantic text, consistent with intentionally scrubbed machine-code regions.

## Important Symbols / Config Signals (from surrounding code/docs)
- Fixture naming encodes test dimensions: `linux4.17` + `armv7` + `be8` + `generic` + `lzma`.
- In mkinitcpio logic, this fixture exercises:
  - `detect_compression` path recognizing `ARM zImage`.
  - `_arm_zimage_cat()` heuristics in `sources/arch-packaging/mkinitcpio/functions`.
  - Recursive `decompress_cat` extraction at computed `input_data_addr` and `size`.
- README context (`test/fixtures/arm-zimage/README.adoc`): fixtures were generated via Linux build system then code-scrubbed (`0xDEADBEEF`) to avoid shipping meaningful kernel code while preserving file shape for parser tests.

## Dependencies
- Runtime tools used by tested code path: `od`, `tail`, `head`, `xzcat` (for LZMA), plus shell utilities.
- Test harness dependency:
  - `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` iterates all `*.zimage.bin` fixtures and compares extracted output against `test/fixtures/arm-zimage/image.bin`.

## Integration Role
- This specific fixture is one cell of a larger ARM zImage matrix (kernel versions, compression formats, endianness, thumb2, special boot configs).
- It contributes BE-8 + LZMA + Linux 4.17 coverage, important because project notes indicate 4.17 has edge-case GOT patterns (multiple sub-`0x20000` values) relevant to `_arm_zimage_cat()`’s address heuristic.
- Pass criteria in tests:
  - `decompress_cat` emits exact bytes matching canonical `image.bin`.
  - No stderr diagnostics are produced.

## Risks
- Heuristic fragility: `_arm_zimage_cat()` depends on GOT scanning and `<0x20000` assumptions; future kernel/linker layout drift could invalidate this class of fixture without obvious code changes.
- Tool availability assumptions (`xzcat` etc.) can cause environment-specific failures unrelated to parser correctness.
- Binary fixtures are static snapshots; they may lag new kernel format variations and create false confidence if matrix coverage is not periodically refreshed.

## Study Notes
- The repeated `0xDEADBEEF` is deliberate provenance evidence, not corruption.
- Use `README.adoc` and `functions.bats` as the authoritative explanation of why fixture size/content are synthetic.
- When debugging regressions, compare behavior across neighboring fixtures (`be8/le`, `thumb2/non-thumb2`, `4.15/4.17/6.8`) to isolate which header/layout dimension breaks heuristics.
