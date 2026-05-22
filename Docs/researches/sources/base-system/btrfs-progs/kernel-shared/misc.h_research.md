# Research: sources/base-system/btrfs-progs/kernel-shared/misc.h

## Purpose
Small utility header for shared helpers: range checks, bit helpers, waitqueue wake wrappers, simple rb-tree bytenr indexing, and bitmap range tests.

## Important symbols/config
- Generic helpers: `in_range`, `ENUM_BIT`, `mult_perc`, `is_power_of_two_u64`, `has_single_bit_set`.
- Wakeup helpers: `cond_wake_up`, `cond_wake_up_nomb` (barrier-aware variants).
- Bytenr rb helpers around `struct rb_simple_node`: `rb_simple_search`, `rb_simple_search_first`, `rb_simple_insert`.
- Bitmap helpers: `bitmap_test_range_all_set`, `bitmap_test_range_all_zero`.

## Dependencies
- Includes `kerncompat.h`, `kernel-lib/rbtree.h`, `kernel-lib/bitops.h`.
- Used by transaction/checker code for bit and tree utility logic.

## Integration role
Provides low-level primitives that keep duplicated logic out of larger modules (notably transaction state enums and checker flag/bit validation).

## Risks
- Inline helper misuse can introduce subtle ordering or off-by-one errors (especially range and bitmap APIs).
- `rb_simple_*` assumes node layout starts with `rb_simple_node` fields.

## Study notes
- `ENUM_BIT` is foundational to transaction mode bits in `transaction.h`.
- Checker uses `has_single_bit_set` in profile/type validations.
