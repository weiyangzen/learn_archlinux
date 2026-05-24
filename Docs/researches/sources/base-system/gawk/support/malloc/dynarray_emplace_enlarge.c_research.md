# Research: sources/base-system/gawk/support/malloc/dynarray_emplace_enlarge.c

Source group: `group-002174-5ac7a9dc30a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/support/malloc/dynarray-skeleton.c`
- **Purpose**: Macro-template implementation that generates a type-safe dynamic array API for a chosen element type and function prefix.
- **Important symbols/configuration**:
  - Required macros: `DYNARRAY_STRUCT`, `DYNARRAY_ELEMENT`, `DYNARRAY_PREFIX`.
  - Optional behavior macros: `DYNARRAY_ELEMENT_FREE`, `DYNARRAY_ELEMENT_INIT`, `DYNARRAY_INITIAL_SIZE`, `DYNARRAY_FINAL_TYPE`.
  - Internal state mirrors `struct dynarray_header` (`used`, `allocated`, `array`) plus optional inline `scratch[]`.
  - Failure state is encoded via `allocated == __dynarray_error_marker()`.
- **Dependencies**:
  - Internal helpers declared in `dynarray.h`: `__libc_dynarray_emplace_enlarge`, `__libc_dynarray_resize`, `__libc_dynarray_resize_clear`, `__libc_dynarray_finalize`, `__libc_dynarray_at_failure`.
  - libc/glibc macros and attrs (`__glibc_unlikely`, `__attribute_*`), `malloc/free`, `memset`.
- **Integration role**: Main user-facing API layer (`init`, `add`, `emplace`, `resize`, `finalize`, etc.), delegating raw allocation strategy to lower-level `.c` helpers.
- **Risks**:
  - Misconfigured macros can create ABI/layout mismatches (`DYNARRAY_FINAL_TYPE` requires pointer+`size_t` first fields).
  - `at()` is fail-fast (terminates process), not recoverable error handling.
  - `finalize` behavior differs depending on `DYNARRAY_FINAL_TYPE` definition (NULL ambiguity in pointer-return variant for empty vs failure unless caller knows non-empty invariant).
- **Study notes**:
  - Read as a generic container generator, not a single concrete type.
  - Trace error flow: low-level helper failure -> `mark_failed` -> later operations become no-ops/NULL.

### `sources/base-system/gawk/support/malloc/dynarray.h`
- **Purpose**: Shared dynarray contract: base header layout, error marker utilities, and prototypes for internal allocation/finalization helpers.
- **Important symbols/configuration**:
  - `struct dynarray_header` is the ABI bridge used by generated code.
  - `__dynarray_error_marker()` returns `(size_t)-1`.
  - `__dynarray_error()` checks deferred failure state.
- **Dependencies**: `<stddef.h>`, `<string.h>`, libc visibility macros (`libc_hidden_proto`).
- **Integration role**: Connects macro-generated per-type APIs (from skeleton) with common non-generic allocator logic.
- **Risks**:
  - Any change to `dynarray_header` field order breaks skeleton assumptions.
  - Internal API is tightly coupled; external consumers must follow skeleton contract exactly.
- **Study notes**:
  - The comment examples are effectively usage spec.
  - Distinguish this header’s “internal helper” APIs from generated public per-type APIs.

### `sources/base-system/gawk/support/malloc/dynarray_at_failure.c`
- **Purpose**: Central handler for out-of-bounds `at()` access.
- **Important symbols/configuration**:
  - `__libc_dynarray_at_failure(size, index)` is `_Noreturn`.
  - Under `_LIBC`: emits fatal glibc message then aborts via `__libc_fatal`.
  - Outside `_LIBC`: plain `abort()`.
- **Dependencies**: `dynarray.h`, libc/non-libc config headers, stdio/stdlib.
- **Integration role**: Called by generated `DYNARRAY_NAME(at)` in skeleton for bounds violations.
- **Risks**:
  - Hard process termination may be surprising in library users expecting recoverable errors.
- **Study notes**:
  - This enforces “programmer error” semantics for bounds checks, not runtime error returns.

### `sources/base-system/gawk/support/malloc/dynarray_emplace_enlarge.c`
- **Purpose**: Grow capacity by one-step policy for append/emplace slow path.
- **Important symbols/configuration**:
  - If `allocated==0`: bootstrap capacity based on `element_size` (16/8/4).
  - Otherwise exponential-ish growth: `allocated + allocated/2 + 1`.
  - Overflow checks via `INT_MULTIPLY_WRAPV` and monotonicity guard.
  - Handles scratch-to-heap transition with `malloc+memcpy`; heap-to-heap via `realloc`.
- **Dependencies**: `dynarray.h`, `intprops.h`, `errno`, `malloc/realloc`, `memcpy`.
- **Integration role**: Capacity engine for skeleton’s `add__` and `emplace__`.
- **Risks**:
  - Growth factor can still lead to fragmentation/overallocation tradeoffs.
  - On allocation failure, caller must enforce consistent failed-state transition.
- **Study notes**:
  - Key distinction: this function changes `allocated` capacity, not logical `used` unless caller increments.

### `sources/base-system/gawk/support/malloc/dynarray_finalize.c`
- **Purpose**: Convert current dynarray content into right-sized heap-owned result buffer.
- **Important symbols/configuration**:
  - Rejects deferred-error state via `__dynarray_error(list)`.
  - Empty list returns `{NULL,0}` and frees non-scratch backing if present.
  - Non-empty path allocates exact `used * element_size`, copies, and frees old heap backing.
- **Dependencies**: `dynarray.h`, `malloc/free`, `memcpy`.
- **Integration role**: Backend for generated `finalize` variants in skeleton.
- **Risks**:
  - Allocation failure leaves cleanup to caller (skeleton handles with `DYNARRAY_FREE` and sets `errno=ENOMEM`).
  - Copy semantics assume elements are trivially movable by byte copy.
- **Study notes**:
  - Ownership transfer is explicit: result owns returned heap buffer; source list is reinitialized by caller.

### `sources/base-system/gawk/support/malloc/dynarray_resize.c`
- **Purpose**: Resize to an exact target length, allocating exactly `size` capacity when growth is needed.
- **Important symbols/configuration**:
  - Fast path when `size <= allocated`: just set `used=size`.
  - Growth path: overflow-checked `size * element_size`, scratch->heap or realloc migration, then set both `allocated` and `used` to `size`.
- **Dependencies**: `dynarray.h`, `intprops.h`, `errno`, `malloc/realloc`, `memcpy`.
- **Integration role**: Used by skeleton `resize`; also foundation for `resize_clear`.
- **Risks**:
  - No over-allocation policy here, so repeated small growth calls can realloc frequently.
  - Does not initialize new elements; callers must handle initialization policy.
- **Study notes**:
  - Contrast with emplace growth: `resize` is exact-size semantic, not amortized append policy.

### `sources/base-system/gawk/support/malloc/dynarray_resize_clear.c`
- **Purpose**: Resize and zero-initialize newly added region.
- **Important symbols/configuration**:
  - Captures `old_size`, calls `__libc_dynarray_resize`, then `memset` only `[old_size, size)`.
- **Dependencies**: `dynarray.h`, `string.h`, and transitively `__libc_dynarray_resize`.
- **Integration role**: Used when skeleton has `DYNARRAY_ELEMENT_FREE` without `DYNARRAY_ELEMENT_INIT`, ensuring safe later element cleanup.
- **Risks**:
  - Relies on zeroed representation being safe baseline for element cleanup logic.
- **Study notes**:
  - This function is policy glue: memory growth + safety initialization for resource-owning element types.

