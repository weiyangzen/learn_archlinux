# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lz4.zimage.bin

## Purpose
Binary ARM zImage fixture used by `mkinitcpio` test coverage for `_arm_zimage_cat` and `decompress_cat` behavior on BE-8 + Thumb2 + LZ4 kernel-image layouts. It validates that parser heuristics can locate and decompress embedded payload data from realistic ARM zImage structure.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lz4.zimage.bin`
- Size: `209688` bytes
- File type: `Linux kernel ARM boot executable zImage (big-endian)` (from `file`)
- SHA-256: `dd3aebf2b1b5b7535431a49af1ef13d24dcf50369b42ccb3f15d526eb7cdc63f`
- Header evidence (local byte inspection):
  - `0x24..0x27 = 18 28 6f 01` (ARM zImage big-endian header indicator used by parser)
  - `0x30..0x33 = 04 03 02 01` (CPU endian indicator interpreted as big-endian by parser logic)
  - `0x34..0x37 = 45 45 45 45` (magic table presence marker; required for supported modern format)
- Content provenance context: fixture-set README states these zImages were generated via Linux build-system tooling and machine code was replaced with repeated `0xDEADBEEF` to avoid licensing issues while preserving file shape; this file matches that pattern.

## Important Symbols / Config Signals
- Encoded in filename and exercised by tests:
  - Kernel family/version signal: `linux4.17`
  - Arch/profile signal: `armv7-be8-generic-thumb2`
  - Compression signal: `lz4`
- Parser-relevant invariants expected by `_arm_zimage_cat` in `sources/arch-packaging/mkinitcpio/functions`:
  - Magic table must exist (`0x45454545`) to avoid “too old” rejection.
  - GOT-scan heuristic must yield an `input_data_addr < 0x20000`.
  - Payload should be large enough for heuristic assumptions (README calls out >=128 KiB compressed target).

## Dependencies
- Runtime tooling in tests: `decompress_cat`, `detect_compression`, and `_arm_zimage_cat` shell functions.
- External decompressor dependency path for this fixture class: `lz4cat` (selected when compression probe detects LZ4).
- Test harness dependency: Bats test `decompress_cat ARM zImage` loops over `*.zimage.bin` fixtures and compares extracted bytes against `test/fixtures/arm-zimage/image.bin`.

## Integration Role
- Acts as one point in the ARM fixture matrix (version x endianness x instruction-mode x compression).
- Specifically strengthens coverage for:
  - BE-8 handling (header/cpu endian interactions).
  - Thumb2 layout variant.
  - LZ4 compressed payload extraction path.
- Used as a regression sentinel for parser heuristics that find compressed payload offset via GOT scanning rather than hardcoded offsets.

## Risks
- Heuristic fragility: if kernel linker/script layout changes substantially, this single fixture may still pass while missing new edge cases.
- Toolchain sensitivity: fixture extraction in CI depends on availability/behavior of `lz4cat`.
- Representativeness risk: matrix subset is intentionally curated, not exhaustive; future kernel-format drift may require fixture refresh.

## Study Notes
- This is a binary/unreadable source artifact; analysis relies on local metadata, byte-level checks, filename semantics, and nearby fixture/test documentation.
- `strings` output includes Project Gutenberg Frankenstein text fragments, consistent with fixture README’s explanation that a public-domain text payload is embedded for testability and license safety.
