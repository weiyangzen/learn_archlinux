# Research: sources/graphics/mesa/src/util/tests/vma/vma_random_test.cpp

Source group: `group-021796-75ba7e679fa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/util/tests/vma/meson.build`
- **Purpose:** Registers a Mesa util test target for VMA randomized validation.
- **Important symbols/configuration:**
  - `test('vma_random', ...)` defines the test name visible to Meson/CTest.
  - Builds executable `vma_random_test` from `vma_random_test.cpp`.
  - `suite : ['util']` groups it under Mesa’s `util` test suite.
  - `dependencies : idep_mesautil` links against Mesa util internals required by `util/vma.h` APIs.
- **Dependencies:** Meson test/executable primitives and the internal dependency object `idep_mesautil`.
- **Integration role:** Build-system hook that ensures the randomized allocator test is compiled and run with other util tests in CI/local test runs.
- **Risks:** If `idep_mesautil` changes linkage/exported headers, this test may fail to build even when logic is correct.
- **Study notes:** This file is intentionally minimal; behavior lives entirely in `vma_random_test.cpp`.

### FILE: `sources/graphics/mesa/src/util/tests/vma/vma_random_test.cpp`
- **Purpose:** Stress-tests `util_vma_heap` allocation/free behavior with randomized operations plus deterministic edge phases (`fill`, `empty`) and internal invariants.
- **Important symbols/configuration:**
  - `MEM_PAGE_SIZE = 4096`.
  - Address space model:
    - `MEM_START_PAGE = 1` (avoids page 0, important because allocator returns `0` on failure).
    - `MEM_SIZE = 0xfffffffffffff000`.
    - `MEM_PAGES = MEM_SIZE / MEM_PAGE_SIZE`.
  - `allocation { start_page, num_pages }` models page ranges.
  - `allocation_less` comparator orders non-overlapping intervals; asserts overflow safety for `start_page + num_pages`.
  - `random_test::test(count)` action distribution:
    - `1/1000` `fill()`
    - `1/1000` `empty()`
    - `371/1000` `dealloc()`
    - `627/1000` `alloc()`
  - `alloc()`:
    - Random geometric size/alignment orders capped at `51`.
    - Calls `util_vma_heap_alloc`.
    - On failure, asserts no tracked hole can satisfy request.
    - On success, validates alignment and updates hole-tracker set by splitting holes.
  - `dealloc()`:
    - Frees random live allocation with `util_vma_heap_free`.
    - Merges adjacent holes (next, then prev) to maintain canonical free-space representation.
  - `fill()` tries descending powers-of-two sizes until exhaustion; expects no holes left.
  - `empty()` frees all live allocations; expects exactly one full hole.
  - CLI:
    - `seed` and `iter_count` accepted as two args.
    - Defaults: `seed=8675309`, `count=2459`.
- **Dependencies:**
  - C++ STL (`set`, `vector`, RNG distributions, assertions).
  - Platform error handling (`err.h` on non-Windows; local `errx` macro fallback on Windows).
  - Mesa VMA API: `util_vma_heap_init`, `util_vma_heap_alloc`, `util_vma_heap_free`, `util_vma_heap_finish` from `util/vma.h`.
- **Integration role:** Serves as a property-style randomized regression test for Mesa’s virtual memory allocator utility, checking allocator behavior against an independent free-hole model.
- **Risks:**
  - Uses `assert`; effectiveness depends on assertions being enabled (file forces this with `#undef NDEBUG`, but build-system flags could still affect surrounding assumptions).
  - Randomized tests can be hard to reproduce without capturing `seed`/`count` from failures.
  - Coverage is stochastic; some corner patterns may remain unhit in short runs.
- **Study notes:**
  - Core validation strategy is differential-style: allocator state is checked against `heap_holes` model after each op.
  - `MEM_START_PAGE=1` is a subtle but critical design choice due to `0` as alloc-failure sentinel.
  - Good entry points for deeper study: interval ordering (`allocation_less`) and merge logic in `dealloc()` (most correctness-sensitive code paths).

