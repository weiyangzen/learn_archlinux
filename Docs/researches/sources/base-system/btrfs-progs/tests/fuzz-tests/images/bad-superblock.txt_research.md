# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bad-superblock.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: none.
- Observed issue classes: superblock-validation-gap.
- Prominent symbols from traces: nodesize.

## Dependencies
- `btrfs-progs` userspace codebase

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Malformed-image regression artifact; primary risk is parser robustness gaps under adversarial metadata.

## Study Notes
- No additional provenance notes were embedded; rely on adjacent fuzz-test context.
