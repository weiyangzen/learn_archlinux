# Research: sources/graphics/vulkan-validation-layers/layers/external/inplace_function.h

Source group: `group-022024-1d6f4d771099`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/external/inplace_function.h`

### Purpose
Header-only, non-allocating callable wrapper (`stdext::inplace_function`) similar to `std::function`, but with fixed in-object storage (`Capacity`, `Alignment`) to avoid heap allocation and make callable storage size/alignment explicit.

### Important symbols and configuration
- `inplace_function_detail::InplaceFunctionDefaultCapacity = 32`
- `GetDefaultAlignment(Capacity)`: computes a default alignment intended to mimic historical `std::aligned_storage` behavior.
- `vtable<R, Args...>`:
  - Holds function pointers for `invoke`, `copy`, `relocate`, `destructor`.
  - Type-erasure mechanism for stored callable `C`.
- `empty_vtable<R, Args...>`: singleton behavior table for “empty” function state.
- `is_invocable_r` backport: C++11/MSVC-compatible trait used to constrain constructor participation.
- Primary type:
  - `inplace_function<R(Args...), Capacity, Alignment>`
  - Static checks enforce callable copyability, size fit, and alignment compatibility.
- Config macro:
  - `SG14_INPLACE_FUNCTION_THROW(x)` exists, but empty-call path currently does **not** throw (commented out) and returns `R()`.

### Dependencies
- Standard headers: `<algorithm>`, `<cstddef>`, `<functional>`, `<memory>`, `<type_traits>`, `<utility>`.
- Uses placement new, manual destructor calls, move/copy construction through erased function pointers.
- No external project-local dependency inside this file; it is vendored SG14-style utility code.

### Integration role
- Serves as a low-level utility for callback/function object storage in validation layer code paths where allocation-free behavior and predictable object footprint are desirable.
- Because it is in `layers/external/`, it is likely consumed broadly as infrastructure rather than feature logic.

### Risks and caveats
- Empty-call behavior diverges from `std::function`:
  - Comment indicates exceptions are disabled; instead of throwing `std::bad_function_call`, it returns `R()`.
  - For non-default-constructible `R`, this can be problematic at compile time.
- Copy-only target requirement:
  - `static_assert(std::is_copy_constructible<C>)`; move-only callables cannot be stored.
- `operator() const` can still invoke non-const callable state (storage is `mutable`), so logical constness of wrapper does not imply immutable target behavior.
- `swap()` uses stack temp buffer of `Capacity` bytes; very large capacities can increase stack pressure.
- Compile-time conversion constraints (`is_valid_inplace_dst`) are strict: destination capacity/alignment must be compatible.

### Study notes
- Key to understand: erased vtable dispatch + in-place storage lifecycle (`copy_ptr`, `relocate_ptr`, `destructor_ptr`).
- Cross-capacity copy/move constructors are a notable design feature for upgrading/downgrading wrapper sizes safely at compile time.
- This file also documents a migration away from deprecated `std::aligned_storage`, which is relevant for modern C++ compatibility maintenance.

