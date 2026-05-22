# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-gzip.zimage.bin`

## Purpose
Binary ARM zImage fixture used by mkinitcpio tests to validate ARM zImage handling/parsing behavior for a specific matrix point: Linux 4.15, ARMv4, little-endian, SA1100/zbootrom profile, gzip-compressed payload.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-gzip.zimage.bin`
- Size: `187,688` bytes
- File type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `2374093c528a5b9aacc40c15e744dd09f62c0c341accf3d6013eeccc91948c95`
- Leading bytes (first 128 bytes): strong `0xDEADBEEF` pattern with embedded non-pattern header/metadata fields, consistent with documented custom-objcopy sanitization in adjacent README.

## Important Symbols / Config Signals
- Filename encodes fixture dimensions:
  - `linux4.15`
  - `armv4`
  - `le`
  - `sa1100-zbootrom`
  - `gzip`
- README context ties this artifact to `linux-*.zimage.bin` generated via `gen-zimage` and code-scrubbed for licensing/security hygiene.

## Dependencies
- Consumed by mkinitcpio ARM zImage test logic (not self-executed in this repo context).
- Semantically depends on parser expectations around ARM zImage container structure and compressed payload offsets.

## Integration Role
- Serves as one concrete fixture in a broader compatibility matrix across kernel versions, compression methods, and architecture/endianness boot modes.
- Enables deterministic tests without bundling real executable kernel code.

## Risks
- Binary fixtures are opaque in code review; corruption or accidental replacement is hard to detect without checksums/type checks.
- If parser assumptions evolve, a single matrix sample may become insufficient unless complemented by other variants.
- Fixture validity is documentation-coupled; if generation assumptions change upstream, this artifact may no longer represent intended edge cases.

## Study Notes
- The `file` signature confirms this is structurally recognizable as an ARM zImage, not arbitrary binary data.
- The `0xDEADBEEF` dominance aligns with intentional executable-code scrubbing and should be considered expected, not damage.
- Checksum pinning is useful when auditing fixture drift over time.
