# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-xz.zimage.bin

## Purpose
Binary fixture used by mkinitcpio tests to validate ARM `zImage` decompression logic for an XZ-compressed kernel payload variant (`linux 4.15`, `armv5`, `BE-32`, `ixp4xx`). It is part of the representative matrix consumed by the `decompress_cat ARM zImage` test.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-xz.zimage.bin`
- Size: `158472` bytes
- File type: `Linux kernel ARM boot executable zImage (big-endian)`
- Mode/mtime: `-rw-r--r--`, `May 22 12:12:29 2026` (workspace copy)
- SHA-256: `9251476c31a2c70b9ced66331c03dd4e5faee944ed4bd7ede83616fdd58fa668`
- Header signal: leading bytes are dominated by repeated `0xDEADBEEF`, consistent with fixture generation strategy that replaces machine code with sentinel garbage.

## Important Symbols / Config Signals
- No source-level symbols are inspectable (binary artifact).
- Encoded identity is in filename tokens:
  - `linux4.15`: lowest supported kernel series in fixture matrix.
  - `armv5-be32-ixp4xx`: architecture/endianness/platform coverage.
  - `xz`: compression family under test.

## Dependencies
- Test harness: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats`
  - Loop over `test/fixtures/arm-zimage/*.zimage.bin` in test `decompress_cat ARM zImage`.
  - Calls `decompress_cat` and compares extracted output to `test/fixtures/arm-zimage/image.bin`.
- Fixture documentation: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`
  - Describes generation approach and why these binaries are intentionally code-scrubbed.

## Integration Role
This file is one matrix point that helps ensure `decompress_cat` correctly recognizes and extracts ARM zImage payloads across compression methods and platform/layout variants. Failure on this file likely indicates regression in XZ path handling, BE-32 parsing assumptions, or zImage structure scanning.

## Risks
- Binary fixtures are opaque; accidental corruption is hard to detect without hash/size checks.
- Test intent is tightly coupled to filename semantics; renaming breaks implicit scenario labeling.
- If upstream zImage layout assumptions evolve, this older-kernel fixture may no longer represent edge cases sufficiently on its own.

## Study Notes
- `README.adoc` states fixtures were produced with a custom process that strips executable code (repeated `0xDEADBEEF`) to avoid license issues and reduce smuggling risk.
- The chosen subset intentionally spans kernel versions, compression formats, endianness modes, thumb/non-thumb, and special boot configurations; this file specifically covers `v4.15 + BE-32 + xz`.
