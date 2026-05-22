# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lzo.zimage.bin

## Purpose
Binary test fixture for `mkinitcpio` ARM zImage-related tests. The filename indicates it models a Linux 4.17 ARMv4T little-endian generic image variant used to exercise parser/inspection behavior across DTB extension and EFI-stub dimensions.

## Important Symbols / Config
- Fixture name: `linux4.17-armv4t-le-generic-dtbextend-efistub-lzo.zimage.bin`
- Encoded scenario axes in name:
- `linux4.17` (kernel series target)
- `armv4t-le` (architecture/endian target)
- `generic` (flavor)
- `dtbextend` (device-tree extension behavior axis)
- `efistub` (EFI stub boot metadata axis)
- `lzo` (compression-related axis)

## Dependencies
- Consumed by tests under `sources/arch-packaging/mkinitcpio/test/...`.
- Depends on fixture lookup conventions (typically by explicit path/name).
- Indirectly depends on test code that parses ARM zImage internals.

## Integration Role
- Deterministic binary input for regression testing.
- Helps validate that image detection/parsing logic handles ARM-specific boot image variants consistently.
- Complements sibling fixtures in the same directory to cover multiple boot-image permutations.

## Binary Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lzo.zimage.bin`
- Manifest size: `238080` bytes
- Readability: non-text binary blob (not human-readable source)
- Provenance context: packaged fixture inside `mkinitcpio` test fixtures tree; intended for repeatable local test execution.

## Risks
- Binary fixtures are opaque; drift can occur if replacement happens without checksum/update notes.
- Repository size/performance impact from accumulating large fixtures.
- Name-encoded assumptions can diverge from actual binary properties if fixture generation changes.

## Study Notes
- Validate fixture identity with local checksum tracking in test docs/CI if not already enforced.
- Compare behavior against sibling ARM fixtures to isolate parser regressions quickly.
- If deeper forensic analysis is needed, use local tools (`file`, `hexdump`, `binwalk`) outside this report flow.
