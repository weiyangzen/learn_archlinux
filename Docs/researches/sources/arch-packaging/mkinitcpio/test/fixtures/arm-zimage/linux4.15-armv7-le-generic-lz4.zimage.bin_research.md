# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lz4.zimage.bin`

## Purpose
Binary test fixture for mkinitcpio ARM zImage parsing tests. It represents a Linux v4.15 ARMv7 little-endian generic `zImage` using LZ4 compression, used to validate file-shape parsing logic rather than executable behavior.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lz4.zimage.bin`
- Size: `214624` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `23c4b5cca0d4b56395a68bcf775ff2957b5159fefaddb6256ce0617e53f02815`
- Header sample: repeated `0xDEADBEEF` pattern appears at file start, consistent with fixture sanitization described in the local README.
- Directory context: resides in `arm-zimage` fixture matrix containing many architecture/endianness/compression/version variants (`v4.15`, `v4.17`, `v6.8`; gzip/lz4/lzma/lzo/xz; LE/BE forms; thumb2 and specialty boot configs).

## Important Symbols / Config Signals
- Encoded variant dimensions in filename:
  - Kernel baseline: `linux4.15`
  - ISA/family: `armv7`
  - Endianness: `le`
  - Profile: `generic`
  - Compression: `lz4`
- Fixture README notes these `linux-*.zimage.bin` files were generated from Linux build outputs and then machine code was replaced with `0xDEADBEEF` via custom `objcopy`, preserving structural layout relevant for parsing.

## Dependencies
- Consumed by mkinitcpio test code handling ARM zImage concatenation/parsing behavior (README references `functions:_arm_zimage_cat()` constraints and zImage-shape validation intent).
- Depends on neighboring fixture conventions (naming matrix and comparable binaries) for cross-case test coverage.

## Integration Role
- Acts as one representative datapoint in the ARM zImage fixture corpus for compression-specific behavior (`lz4`) on the earliest supported kernel series (`v4.15`) and LE ARMv7 generic target.
- Supports regression detection when parser heuristics for offsets/headers/compression handling change.

## Risks
- Binary fixture cannot be meaningfully diff-reviewed at source level; accidental corruption is hard to spot without hash/type checks.
- Tests may overfit to synthetic structure because code bytes are intentionally scrubbed; this is good for licensing/safety but may miss edge behavior tied to real instruction regions.
- If fixture selection drifts from supported kernel realities, coverage can become stale despite broad matrix intent.

## Study Notes
- Local README establishes explicit legal/safety rationale: public-domain payload sources and machine-code scrubbing to avoid infringement and hidden payload concerns.
- The target file’s size aligns with nearby `v4.15 armv7` LZ4 variants, reinforcing matrix consistency.
- For future maintenance, pairing this fixture with periodic hash manifest checks would improve tamper/corruption detection.
