# Research: sources/multimedia/sof/test/cmocka/src/lib/alloc/CMakeLists.txt

Source group: `group-026111-37044cd12257`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/test/cmocka/src/lib/alloc/CMakeLists.txt`

- **Purpose:** Defines how the `alloc` cmocka unit test target is built for host vs non-host test environments.
- **Important symbols/configuration:**
  - `BUILD_UNIT_TESTS_HOST` switches source set:
    - Host: uses generic `src/platform/library/lib/memory.c`.
    - Non-host: adds `src/debug/panic.c` and uses platform memory file via `MEMORY_FILE`.
  - `CONFIG_CAVS` sets `MEMORY_FILE` to Intel cAVS-specific memory implementation.
  - `target_include_directories(sof_options INTERFACE ...cavs/include)` always appends cAVS include path to `sof_options`.
- **Dependencies:**
  - `cmocka_test(...)` macro from test build system.
  - Core allocator implementation: `src/lib/alloc.c`.
  - Platform memory backends (`library` or `intel/cavs` path).
- **Integration role:** Connects allocator unit tests to platform-specific memory plumbing so the same test logic can run in different build targets.
- **Risks/observations:**
  - In non-host path, `MEMORY_FILE` is only set when `CONFIG_CAVS`; if other platforms exist, this may produce incomplete source selection unless handled elsewhere.
  - cAVS include path is added unconditionally; may increase coupling to Intel-specific headers.
- **Study notes:** This file is mainly a build-matrix selector; behavior differences come from which memory backend is compiled in.

### `sources/multimedia/sof/test/cmocka/src/lib/alloc/alloc.c`

- **Purpose:** Parameterized cmocka test suite validating SOF runtime allocation APIs (`rmalloc`, `rzalloc`, `rfree`) across sizes, counts, and flags (including DMA).
- **Important symbols/configuration:**
  - `enum test_type`: `TEST_BULK`, `TEST_ZERO`, `TEST_IMMEDIATE_FREE`.
  - `struct test_case`: `{alloc_size, alloc_flags, alloc_num, type, name}`.
  - `TEST_CASE(...)` macro auto-generates readable TAP test names.
  - `test_cases[]` drives all test permutations (user and user|DMA flags; multiple sizes/counts).
  - Group setup: `platform_init_memmap(sof_get())`, `init_heap(sof_get())`.
  - Per-test setup: `clear_sys()` resets `memmap->system[*].info.{used,free}`.
- **Dependencies:**
  - Cmocka (`cmocka.h`, `CMUnitTest`, TAP output).
  - SOF runtime/memory APIs and types:
    - `rtos/alloc.h` (`rmalloc`, `rzalloc`, `rfree`)
    - `sof/lib/mm_heap.h`, `sof/lib/memory.h` (`memmap_get`, heap metadata)
    - `rtos/sof.h` (`sof_get`)
- **Integration role:** Acts as allocator regression coverage in SOF’s host/platform unit-test layer, verifying allocation success, zero-initialization guarantees, and free paths under repeated loads.
- **Risks/observations:**
  - `TEST_IMMEDIATE_FREE` path exists but no test case currently uses it.
  - `test_cases[]` contains repeated blocks; duplication can obscure intent and complicate maintenance.
  - `clear_sys()` only resets accounting fields, not underlying memory contents; tests rely on allocator semantics, not full heap reinitialization per case.
  - Comment notes some zone-related tests were removed/disabled due to multicore changes, indicating known coverage gaps.
- **Study notes:** Key behavior assertions are minimal but targeted: non-null allocation and byte-wise zero checks for `rzalloc`; no fragmentation/stress edge cases (alignment, exhaustion, double-free, invalid free) are covered here.

