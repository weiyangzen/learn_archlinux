# Research: sources/graphics/mesa/src/util/tools/find_hash_func.c

Source group: `group-021797-7b909ac9d28f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/util/tools/find_hash_func.c`

### Purpose
Standalone codegen/search utility for Mesa developers: it brute-forces arithmetic hash formulas for large enum values (GLenums), then prints C macros/tables/enums that avoid large `switch` statements.

### Important symbols and configuration
- `struct entry { result, name, value }`: input dataset; `name == NULL` terminates lists.
- `util_next_power_of_two()`: local copy of Mesa helper.
- `find_perfect_hash_func(...)`:
  - Searches `hash(x) = ((x * mul) >> rshift) & mask`.
  - Goal: injective mapping with smallest observed max hash.
  - Search space: `mul in [1, 2^16)`, `rshift in [1,31]`, `bits in [1,16]`.
- `find_translate_func(...)`:
  - Searches arithmetic mapping to exact target `result` values (no table).
  - Formula tested: `(((value * mul) >> rshift) + add) & mask == result`.
  - Uses OpenMP parallel loop over synthetic `thread_id`.
- `print_hash_code(...)`:
  - Emits generated C snippets for either translate mode or perfect-hash/table mode.
- `main()`:
  - Defines `vertex_types` GL enum set and runs `print_hash_code(..., get_translate_func=false)`.

### Dependencies
- C stdlib: `stdio.h`, `string.h`, `stdbool.h`, `alloca.h`.
- GL headers: `<GL/gl.h>`, `<GL/glext.h>`, `<GLES2/gl2.h>`, `<GLES2/gl2ext.h>` for enum constants.
- OpenMP (`#pragma omp parallel for`) and compile flag `-fopenmp`.

### Integration role
Developer tooling only: generates source snippets (macros, tables, compile-time uniqueness checks, enum typedefs) likely copied into Mesa code. It is not part of runtime rendering path.

### Risks / issues visible in file
- `find_translate_func` parallelization appears ineffective/duplicative:
  - Each `thread_id` starts `mul` from same `start_mul` (no per-thread offset), so threads repeat work.
- Search may be extremely expensive (`mul` up to ~2^31 in translate mode).
- Hard-coded `num_threads = 24` is machine-specific.
- `alloca(4 * num_threads)` assumes `sizeof(unsigned)==4` (non-portable).
- No coordinated early-stop across threads after one solution is found.
- Generated table declaration is fixed `[16]`, which is unsafe if `max + 1 > 16`.
- Generated `PERF_HASH_*` macro format string looks parenthesis-fragile and should be checked after generation.

### Study notes
- Two distinct optimization targets:
  - `find_perfect_hash_func`: compact unique indices (table-backed conversion).
  - `find_translate_func`: direct arithmetic translation (table-free).
- This is a brute-force synth tool; correctness is enforced by generated compile-time checks (`static_assert`/`switch case` uniqueness pattern).

