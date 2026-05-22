# Research: sources/base-system/btrfs-progs/tests/ioctl-test.c

## Purpose
Compile/runtime verifier for btrfs ioctl number definitions and ABI layout assumptions.

## Important symbols/config
- Macro lists (`LIST_BASE`, `LIST_32_COMPAT`, `LIST_64_COMPAT`) enumerate tested ioctls.
- `expected_list[]` maps defined constants to hardcoded expected numeric values.
- Includes many `__attribute__((used))` struct instances to force compile-time type coverage for ioctl argument structs.
- `value_to_string()` maps numeric ioctl constants to names for diagnostics.

## Dependencies
- Internal headers: `kernel-shared/uapi/btrfs.h`, `kernel-shared/ctree.h`, `kerncompat.h`.

## Integration role
Guards against accidental ioctl renumbering or ABI drift across architecture/word-size variants.

## Risks
- Hardcoded expected values require maintenance with intentional ioctl evolution.
- Architecture conditionals (`BITS_PER_LONG`) must match build target accurately.

## Study notes
- Returns non-zero when mismatches exist, making it CI-friendly.
