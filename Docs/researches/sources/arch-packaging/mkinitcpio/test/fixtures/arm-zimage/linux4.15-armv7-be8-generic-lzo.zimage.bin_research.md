# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lzo.zimage.bin`

## Purpose
This file is a test fixture binary used by `mkinitcpio` ARM zImage parsing tests. It represents a Linux kernel ARM zImage variant (`v4.15`, `armv7`, `BE-8`, `generic`, `lzo`) so test logic can validate header/layout detection across architecture, endianness, and compression combinations.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lzo.zimage.bin`
- Size: `201712` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- Mode: `-rw-r--r--`
- Owner: `wangweiyang:staff`
- MTime: `May 22 12:12:29 2026`
- SHA-256: `e8e40ba1e2e3aaaecc576e2f51f18bec3168772e0660e5e1bac724454cf44521`

## Binary Characteristics (Observed)
- First bytes contain repeating `DE AD BE EF`, matching fixture-generation notes that executable machine code was replaced with synthetic filler.
- Embedded strings include text from Project Gutenberg’s *Frankenstein*, consistent with fixture payload documentation.
- The fixture is not source-readable; analysis is based on metadata, byte/strings inspection, and local fixture README context.

## Important Symbols / Config Signals
- Encoded variant information is in filename:
  - `linux4.15`: kernel version bucket
  - `armv7`: ARM ISA generation
  - `be8`: big-endian BE-8 mode
  - `lzo`: compressed payload format
  - `zimage`: ARM boot image format
- No code symbols are exported (binary artifact).

## Dependencies
- Consumed by mkinitcpio test scripts/functions that parse ARM zImage structure and compression-related offsets.
- Semantically coupled to neighboring fixtures in `test/fixtures/arm-zimage/` that form a matrix over kernel versions, compression methods, endianness, and build modes.
- Provenance depends on the generation workflow described in local `README.adoc` (kernel build + custom objcopy replacement).

## Integration Role
- Acts as a representative specimen in regression tests, helping ensure ARM zImage parsing remains stable for BE-8 + LZO cases, especially at minimum fixture size constraints discussed by fixture docs.
- Helps avoid shipping full real kernel code while preserving the binary “shape” needed by parser tests.

## Risks
- If regenerated with different tooling or kernel config, internal offsets may shift and break parser assumptions/tests.
- Being synthetic (garbage code + text payload) means it validates structure/format behavior, not execution semantics.
- Large binary fixtures can be accidentally altered by line-ending, transfer, or tooling mistakes; hash verification is important.

## Study Notes
- Neighboring `README.adoc` documents that these zImages were generated to cover a representative matrix, not exhaustive output.
- The presence of `DE AD BE EF` and Gutenberg text is intentional provenance evidence, not corruption.
- For future fixture updates, keep filename encoding and matrix consistency to preserve test coverage clarity.
