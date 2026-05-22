# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`

## File Provenance & Metadata
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`
- Type: Linux kernel ARM boot executable zImage (little-endian) (`file` output)
- Size: 188,928 bytes (`wc -c`)
- SHA-256: `340af180f3184437c79ea84fea73c68403c541604337727fa7d7dd2c2ed676e8`
- Binary readability: non-text fixture; content is not source code and is analyzed via metadata, header bytes, and neighboring test docs.

## Purpose
Representative ARM zImage fixture used to validate `mkinitcpio` zImage decompression logic for an LZMA-compressed ARM payload variant. The filename encodes the test dimensions:
- Kernel line: `linux4.17`
- Arch profile: `armv4t`
- Endianness: `le`
- Build/profile tags: `generic-dtbextend-efistub`
- Compression: `lzma`

## Important Symbols / Config Signals
- Header sampling (`xxd -l 128`) shows repeated `DE AD BE EF` marker bytes. Per fixture README, these binaries were intentionally post-processed to replace machine code with inert marker patterns, retaining file structure while avoiding licensing and executable-code concerns.
- Fixture family context (`README.adoc`):
  - Built from Linux build outputs across versions/configurations with varied compression methods.
  - Includes `armv4t ... dtbextend-efistub` specifically because this family exercises edge cases around large `input_data_addr`.
  - Version `4.17` is included because it has early GOT layouts with multiple sub-`0x20000` values (except noted `lz4` cases), making it useful for parser robustness.

## Dependencies
- Runtime test dependency: `decompress_cat` path that handles ARM zImage payload extraction.
- Validation oracle: `test/fixtures/arm-zimage/image.bin` (expected decompressed payload).
- Test harness: BATS case `decompress_cat ARM zImage` in `test/cases/functions.bats`.
- External tools used by tests around this fixture: shell loop, `cmp`, `diff`, `mktemp`.

## Integration Role
- Included by glob loop: `for zimage in test/fixtures/arm-zimage/*.zimage.bin; do ...`.
- For each fixture, test pipeline:
  1. `decompress_cat "$zimage"` writes extracted payload.
  2. `cmp` checks extracted payload equals canonical `image.bin`.
  3. `stderr` is diffed against empty output to assert clean execution.
- This specific file contributes coverage for ARMv4t + LE + efistub/dtb-arg-merge + LZMA path in that matrix.

## Risks
- Binary fixture drift risk: replacing/re-generating fixture without preserving structural properties can silently reduce edge-case coverage.
- Opaque-content risk: because it is binary and synthetic, maintainers may misinterpret it as executable artifact; provenance documentation is essential.
- Coverage coupling: if `image.bin` baseline changes independently, fixture comparisons can fail broadly and mask root cause.

## Study Notes
- First-pass triage for failures should check:
  - `file` type still reports ARM zImage.
  - exact size/hash unchanged (or intentionally updated with note).
  - parity with sibling fixtures in `arm-zimage` matrix.
- Related context files to read together:
  - `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`
  - `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test block).
