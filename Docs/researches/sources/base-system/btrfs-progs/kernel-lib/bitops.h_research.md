# Research: sources/base-system/btrfs-progs/kernel-lib/bitops.h

## Purpose
Implements userspace-compatible bit operations and bit scanning helpers modeled after Linux kernel `bitops`, including popcount, first/next set/zero-bit search, and little-endian bit-search variants.

## Important symbols/config
- Sizing/index macros: `BITS_TO_LONGS`, `BITS_TO_U64`, `BIT_MASK`, `BIT_WORD`.
- Mutation helpers: `set_bit`, `clear_bit`, `test_and_set_bit`.
- Weight helpers: `hweight32`, `hweight64`, `hweight_long`.
- Bit search core: `_find_next_bit(...)`; public wrappers `find_next_bit`, `find_next_zero_bit`, `find_first_bit`.
- Endian-aware search: `find_next_bit_le`, `find_next_zero_bit_le` with big-endian `ext2_swab` path.
- Iteration macros: `for_each_set_bit`, `for_each_set_bit_from`.

## Dependencies
- `kerncompat.h`, `common/internal.h` for types/macros (`min`, `round_down`, etc.).
- `<endian.h>` and byte-swap helpers in big-endian path.

## Integration role
Core utility header reused by bitmap/range/tree code across btrfs-progs to keep kernel-like bit logic portable in userspace.

## Risks
- `set_bit`/`clear_bit`/`test_and_set_bit` are not atomic; concurrent mutation is unsafe.
- Correctness depends on `BITS_PER_LONG` and helper macros being consistent with target ABI.
- Endianness-specific branches are subtle; cross-architecture testing is important.

## Study notes
The implementation centers around `_find_next_bit`, then layers variants via invert/endianness handling. This is the key function to inspect when debugging bitmap traversal issues.
