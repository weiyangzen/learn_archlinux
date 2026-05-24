# Research: sources/multimedia/sof/test/cmocka/src/lib/fast-get/fast-get-tests.c

Source group: `group-026112-33209e097a77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/test/cmocka/src/lib/fast-get/CMakeLists.txt`

- **Purpose**
  - Defines a `cmocka` unit-test target `fast-get-tests` for validating `fast_get`/`fast_put` behavior in SOF’s fast-get library path.

- **Important symbols / configuration**
  - `cmocka_test(fast-get-tests ...)` compiles test code plus implementation dependencies directly into the test binary:
    - `fast-get-tests.c`
    - `objpool.c`
    - `zephyr/lib/fast-get.c`
    - `alloc.c`
    - platform `memory.c`
  - `target_link_libraries(... "-Wl,--wrap=rzalloc,--wrap=rmalloc,--wrap=rfree")` enables linker wrapping for allocator hooks used by production code.

- **Dependencies**
  - Build-time: CMake + `cmocka` helper macro (`cmocka_test`), linker support for `--wrap`.
  - Source-level: fast-get implementation and memory/allocation support files pulled from SOF tree.

- **Integration role**
  - Acts as a focused unit-test harness that replaces RTOS allocators with host-side wrappers, allowing fast-get logic to run in a standard test environment.

- **Risks / caveats**
  - Directly compiling multiple low-level sources may hide missing interface boundaries.
  - Reliance on GNU ld `--wrap` can be toolchain-sensitive.
  - Test fidelity depends on wrapper behavior matching RTOS allocation semantics closely enough.

- **Study notes**
  - Good entry point to understand which concrete modules `fast-get` needs to function outside full firmware runtime.
  - The wrap flags indicate allocation interception is central to test isolation.

---

## `sources/multimedia/sof/test/cmocka/src/lib/fast-get/fast-get-tests.c`

- **Purpose**
  - Implements unit tests for core `fast_get`/`fast_put` semantics: basic copy/retrieval, size mismatch handling, >32 object handling, and reference-count reuse behavior.

- **Important symbols / configuration**
  - `testdata[33][100]`: fixture data; 33 entries deliberately exercises “over 32” path.
  - Tests:
    - `test_simple_fast_get_put`
    - `test_fast_get_size_missmatch_test` (name has “missmatch” typo)
    - `test_over_32_fast_gets_and_puts`
    - `test_fast_get_refcounting`
  - `main()` configures TAP output via `cmocka_set_message_output(CM_OUTPUT_TAP)`.
  - Linker-wrapped allocator shims:
    - `__wrap_rzalloc`, `__wrap_rmalloc`, `__wrap_rfree`
    - Map SOF allocation calls to `malloc/free` (+zeroing for `rzalloc`).

- **Dependencies**
  - SOF headers: `fast-get`, allocator/memory/common macros (`ARRAY_SIZE`).
  - C runtime: `malloc`, `free`, `memcmp`, `memset`.
  - `cmocka` assertion/test framework.

- **Integration role**
  - Provides a host-executable verification layer for firmware-side fast-get logic, validating dedup/cache/refcount behaviors without booting RTOS/firmware stack.

- **Risks / caveats**
  - `test_fast_get_size_missmatch_test` calls `fast_put(NULL, NULL, ret);` where `ret` is an array (`const void *ret[2]`), not `ret[0]`; this looks like a likely test bug/type misuse.
  - Tests assume successful host `malloc` (`assert(ret)`), so OOM/error paths are not covered.
  - No concurrency/thread-safety coverage.
  - No explicit checks for invalid pointers/double-free behavior on `fast_put`.

- **Study notes**
  - Pointer-equality assertions in refcount test strongly imply `fast_get` de-duplicates identical payloads and bumps refs.
  - The 33-item fixture suggests an internal table/pool threshold around 32 entries is important in implementation behavior.


