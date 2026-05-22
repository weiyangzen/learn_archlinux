# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin

## Purpose
This file is a binary ARM32 `zImage` fixture used by mkinitcpio tests to validate that `decompress_cat` and `_arm_zimage_cat` can locate and decompress embedded payload data from self-decompressing ARM kernels. In the `decompress_cat ARM zImage` test loop, this fixture must round-trip to `test/fixtures/arm-zimage/image.bin` with no stderr output.

## File Metadata and Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin`
- Size: `258560` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- Mode: `-rw-r--r--`
- SHA-256: `6800d402e20fec1e5b2ac1399aa4599c50891896dcbd35738799f2c4b709341c`
- Fixture family context: `test/fixtures/arm-zimage/` contains a matrix of generated zImage binaries across kernel versions, CPU modes, endianness, and compression algorithms.

## Important Binary Markers / Config Signals
Observed from local hex inspection of the file header:
- `0x24..0x27`: `18 28 6f 01` (ARM zImage little-endian header indicator expected by detection logic).
- `0x30..0x33`: `01 02 03 04` (CPU endian indicator interpreted as little-endian in `_arm_zimage_cat`).
- `0x34..0x37`: `45 45 45 45` ("have_table" indicator used to gate support for newer table-based layout; code rejects older pre-v4.15 format).
- Large runs of `DE AD BE EF` appear at the front, consistent with fixture generation notes that machine code is replaced to avoid license issues while preserving structural shape.

Filename-encoded attributes:
- Kernel lineage marker: `linux4.17`
- ISA/profile marker: `armv4t-le-generic`
- Build traits: `dtbextend`, `efistub`
- Compression variant under test: `lz4`

## Dependencies
Runtime/tools implicitly required by the consuming path:
- `mkinitcpio` shell functions: `detect_compression`, `decompress_cat`, `_arm_zimage_cat`.
- External userland decompressor for this variant: `lz4cat` (invoked after offset/size inference).
- Test harness dependencies: Bats test runner and shell utilities (`cmp`, `diff`, `od`, `tail`, `head`, etc.).

## Integration Role
- Directly consumed by: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` in test `decompress_cat ARM zImage` (iterates all `*.zimage.bin` fixtures).
- Behavioral contract in suite:
1. `decompress_cat "$zimage"` must produce byte-identical output to canonical `image.bin`.
2. Stderr must be empty.
- This specific artifact covers an ARMv4t + efistub + dtbextend + LZ4 point in the compatibility matrix, helping validate heuristic robustness for nontrivial header/GOT layouts mentioned in fixture documentation.

## Risks and Failure Modes
- Heuristic coupling risk: `_arm_zimage_cat` infers `input_data_addr` from GOT-derived values `<0x20000`; future kernel layout changes could break extraction even if fixture-based tests pass.
- Toolchain drift risk: if `lz4cat` behavior/availability differs in CI environments, decompression may fail despite correct fixture format.
- Fixture representativeness risk: synthetic code replacement (`DEADBEEF`) intentionally removes executable semantics, so it validates structural parsing only, not real bootability.
- Naming as metadata risk: variant characteristics are encoded in filename rather than in sidecar manifest; accidental renames would reduce traceability.

## Study Notes
- Fixture README explains this corpus was generated via a dedicated script and then subset-selected from a much larger matrix; this file is one representative for Linux 4.17 where multi-early-GOT-value behavior was a specific motivation.
- The test design intentionally compares decompressed payload against a known public-domain text blob to avoid shipping large real kernels and avoid licensing complications.
