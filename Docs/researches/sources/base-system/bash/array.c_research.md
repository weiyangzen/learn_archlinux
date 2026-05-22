# Research: `sources/base-system/bash/array.c`

## Purpose
Implements indexed arrays using a sparse doubly-linked list representation (default implementation when `ALT_ARRAY_IMPLEMENTATION` is not set).

## Important symbols/config
- Data-path macros: `ADD_BEFORE`, `ADD_AFTER`, `LASTREF*` optimization helpers.
- Core lifecycle: `array_create`, `array_flush`, `array_dispose`, `array_copy`, `array_slice`.
- Element ops: `array_insert`, `array_remove`, `array_reference`.
- Transform/export ops: `array_to_word_list`, `array_to_kvpair`, `array_to_assign`, `array_to_string`, `array_subrange`, `array_patsub`, `array_modcase`.
- Shift ops: `array_shift`, `array_rshift`, `array_unshift_element`, `array_shift_element`.

## Dependencies
- Shell list/string helpers (`WORD_LIST`, `string_list_pos_params`, quoting/pattern helpers).
- Memory wrappers (`xmalloc`, `xrealloc`, `FREE`).
- Optional test harness section under `TEST_ARRAY`.

## Integration role
Provides low-level indexed-array mechanics consumed by higher-level variable/expansion logic (`arrayfunc.c`). `LASTREF` caches traversal locality for semi-sequential accesses.

## Risks
- Complex pointer bookkeeping in linked-list insert/remove/shift paths.
- Sparse-index semantics plus negative-index adjustment handled externally can create subtle off-by-one behavior.
- Conversion/quoting functions assume non-null value conventions in several loops.

## Study notes
- Compare with `array2.c` to understand shared API but different complexity/perf trade-offs.
- Follow `array_insert` and `array_reference` fast-path heuristics when debugging index lookup anomalies.
