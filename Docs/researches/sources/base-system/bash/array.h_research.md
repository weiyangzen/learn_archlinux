# Research: `sources/base-system/bash/array.h`

## Purpose
Defines portable indexed-array API and structure abstraction for both linked-list (`array.c`) and alternate dense (`array2.c`) implementations.

## Important symbols/config
- Types: `arrayind_t`, `ARRAY`, `ARRAY_ELEMENT`.
- Core APIs: creation, mutation, traversal, conversion, stringification.
- Macros: `array_num_elements`, `array_max_index`, `array_first_index`, `array_empty`, `ARRAY_ELEMENT_REPLACE`, convenience `array_push/array_pop`.
- Feature switch: `ALT_ARRAY_IMPLEMENTATION` alters struct layout and some function signatures (`array_shift`, `array_slice`, traversal helpers).

## Dependencies
- `stdc.h`, `WORD_LIST` types from broader shell headers.
- Callers in variables/expansion/builtins.

## Integration role
Acts as the canonical boundary for indexed-array operations across Bash; compile-time switch hides implementation detail from most callers.

## Risks
- Conditional ABI differences under `ALT_ARRAY_IMPLEMENTATION` require careful build consistency.
- Macro-heavy API can mask side effects and ownership behavior.

## Study notes
- When reading callers, resolve which implementation is active to interpret semantics correctly.
