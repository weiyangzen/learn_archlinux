# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-xz.zimage.bin

## File classification
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-xz.zimage.bin`
- Type: binary (`Linux kernel ARM boot executable zImage (little-endian)` from `file`)
- Size: `158896` bytes
- SHA-256: `c9866842acd4cc51ffb0bcd787966d1612505b602398c1dfa699737731cf8cd2`
- Permissions: `-rw-r--r--`
- Modified: `May 22 12:12:29 2026` (workspace copy)

## Purpose
- Serves as a fixture input for mkinitcpio ARM zImage decompression tests.
- Represents a Linux `v4.15`, `armv4`, little-endian, `sa1100`, `zbootrom`, `xz`-compressed zImage variant.
- Used to validate that mkinitcpio can locate and extract embedded compressed payload data from real zImage layout patterns.

## Important symbols/config encoded by filename and fixture set
- Kernel version marker: `linux4.15` (noted in fixture README as first supported era for this parser path).
- Architecture/profile markers: `armv4-le-sa1100-zbootrom`.
- Compression marker: `xz`.
- Extension marker: `.zimage.bin` fixture family consumed by test loops.

## Dependencies and surrounding context
- Directory context: `test/fixtures/arm-zimage/` contains many matrix variants across kernel versions, endianness, Thumb2, and compression formats, plus canonical expected payload `image.bin`.
- Provenance/context from fixture README (`test/fixtures/arm-zimage/README.adoc`):
  - Fixtures were generated with external tooling to preserve zImage structure while replacing executable machine code with repeating garbage values to avoid licensing/security concerns.
  - Subset chosen from a much larger generated corpus to cover parser heuristics.
- Runtime dependency in tests: Bats test runner invoking shell functions from mkinitcpio.

## Integration role in codebase
- Included by wildcard in `test/cases/functions.bats` test `decompress_cat ARM zImage`:
  - Iterates all `test/fixtures/arm-zimage/*.zimage.bin`.
  - Calls `decompress_cat` on each file.
  - Compares decompressed output to `test/fixtures/arm-zimage/image.bin`.
  - Fails if stderr is non-empty.
- Exercises `functions:_arm_zimage_cat()` heuristic path in `sources/arch-packaging/mkinitcpio/functions`, including:
  - zImage magic/endianness checks,
  - minimum-version gate (`have_table_indicator` for >= v4.15),
  - `input_data_addr` inference from GOT values under `< 0x20000`,
  - handoff to `decompress_cat` for final extraction.

## Risks and maintenance notes
- Binary fixture is opaque in review; regressions can hide unless hash/provenance is tracked.
- Parser logic depends on heuristics and historical assumptions (GOT value thresholds, layout invariants); this file helps guard only one axis of that matrix.
- If fixture corpus is pruned/renamed, wildcard-based test coverage can silently narrow unless explicitly checked.
- Any regeneration of this file should preserve documented provenance and update checksums in research/QA notes.

## Study notes
- This file’s main value is not its payload semantics but its on-disk structural characteristics for parser robustness.
- The xz+zbootrom+armv4 combination specifically contributes coverage for old ARM boot style with modern-enough table format accepted by mkinitcpio’s ARM zImage parser.
