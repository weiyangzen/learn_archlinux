# Research: sources/graphics/mesa/src/intel/vulkan_hasvk/tests/state_pool_free_list_only.c

Source group: `group-021581-b9e1dcbc2776`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/tests/block_pool_grow_first.c`
- **Purpose:** Validates `anv_block_pool` behavior when the very first allocation is larger than the initial pool size, forcing immediate growth.
- **Important symbols/config:** `block_size=16*1024`, `initial_size=block_size/2`; `anv_block_pool_init(..., 4096, initial_size)`; `use_softpin=true`; checks `padding` and `offset`.
- **Dependencies:** `anv_private.h` (ANV device/block pool APIs), `test_common.h` (`ASSERT`), pthread mutex, BO cache init/finish.
- **Integration role:** Regression guard for allocator growth semantics and returned placement metadata (`padding`, `offset`) used by higher-level pool/state allocators.
- **Risks/edge cases:** Assumes deterministic growth accounting (`pool.size >= initial_size + block_size`) and specific padding semantics; backend policy changes could invalidate strict assertions without a real bug.
- **Study notes:** Test also maps/writes allocated memory (`memset`) to verify post-growth mapping validity, not just bookkeeping.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/tests/block_pool_no_free.c`
- **Purpose:** Stress-tests concurrent front/back block allocation paths without free operations, across many threads/runs.
- **Important symbols/config:** `NUM_THREADS=16`, `BLOCKS_PER_THREAD=1024`, `NUM_RUNS=64`; per-thread variable `block_size`; uses `anv_block_pool_alloc` (positive offsets) and `anv_block_pool_alloc_back` (negative offsets).
- **Dependencies:** pthread threading/join, `anv_block_pool_map`, `anv_private.h`, `test_common.h`; physical device sets `use_relocations=true`.
- **Integration role:** Exercises thread-safety and ordering guarantees of monotonic allocation streams for both normal and back allocations.
- **Risks/edge cases:** `validate_monotonic` merges per-thread sequences and assumes global monotonic progression within each allocation mode; very strict ordering assertions may fail if allocator strategy changes while still being correct functionally.
- **Study notes:** Data round-trip (`*data = block` then re-read) confirms mapping coherence under concurrent writes, not just offset sign/ordering.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/tests/hasvk_tests.cpp`
- **Purpose:** GTest bridge that registers C test functions as C++ `TEST` cases.
- **Important symbols/config:** `HASVK_C_TEST` macro wraps `extern "C"` declaration + `TEST`; defines suites for `StatePool` and `BlockPool`; `FAIL_IN_GTEST` maps C assertions into `GTEST_FAIL_AT`.
- **Dependencies:** `gtest/gtest.h`, `test_common.h`.
- **Integration role:** Entry point for test runner integration; enables C test sources to report failures with file/line through shared `ASSERT`.
- **Risks/edge cases:** Macro-based registration is compact but easy to miss when adding new C tests if not listed here.
- **Study notes:** Centralizes assertion plumbing so `ASSERT` in C files produces native GTest failures.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/tests/state_pool.c`
- **Purpose:** Repeated multi-threaded smoke/stress test of `anv_state_pool` with alloc/free activity.
- **Important symbols/config:** `num_threads=8`, `states_per_thread=1<<10`, `num_runs=64`; initializes pool with block size `4096`, back alloc size `256`; pre-allocates one state to make offset `0` unavailable.
- **Dependencies:** `state_pool_test_helper.h` (`run_state_pool_test`), ANV device/BO cache APIs, pthread mutex.
- **Integration role:** Baseline correctness test for standard state pool behavior under repeated lifecycle init/finish and concurrent traffic.
- **Risks/edge cases:** Focuses on internal allocator correctness but does not explicitly assert fragmentation metrics/performance.
- **Study notes:** Looping init/run/finish helps catch lifetime/reset bugs (state leak or stale freelist state between runs).

## `sources/graphics/mesa/src/intel/vulkan_hasvk/tests/state_pool_free_list_only.c`
- **Purpose:** Forces test traffic to come from freelist reuse rather than pool growth, then runs the common concurrent state test.
- **Important symbols/config:** `states_per_thread=1<<12`; pool init uses larger end parameter `4096`; pre-fills `states[]` with `num_threads * states_per_thread`, then frees all.
- **Dependencies:** Same base stack as `state_pool.c` plus `state_pool_test_helper.h`.
- **Integration role:** Isolates freelist path correctness under contention by priming enough reusable states before threaded test.
- **Risks/edge cases:** Assumes preallocated/free volume is sufficient to avoid resizing; allocator policy changes could alter that assumption.
- **Study notes:** Useful contrast against `state_pool.c` (mixed behavior) and `state_pool_no_free.c` (no free path).

## `sources/graphics/mesa/src/intel/vulkan_hasvk/tests/state_pool_no_free.c`
- **Purpose:** Validates monotonicity and concurrency behavior when state allocations are never freed.
- **Important symbols/config:** `NUM_THREADS=16`, `STATES_PER_THREAD=1024`, `NUM_RUNS=64`; barrier synchronizes start; pool initialized with small growth parameter (`64`) to force expansion during run.
- **Dependencies:** pthread threads + `pthread_barrier_t`, ANV state pool APIs, `ASSERT`.
- **Integration role:** Dedicated regression coverage for append-only allocation ordering across threads.
- **Risks/edge cases:** Monotonic validation picks maximum next offset each step; strict global ordering expectation may be sensitive to allocator implementation details.
- **Study notes:** Comment typo references `BLOCKS_PER_THREAD` though file uses `STATES_PER_THREAD` (non-functional but can mislead readers).

## `sources/graphics/mesa/src/intel/vulkan_hasvk/tests/state_pool_padding.c`
- **Purpose:** Tests padding/space-reuse semantics when a large state allocation triggers pool growth.
- **Important symbols/config:** Uses `use_softpin=true`; reads underlying `state_pool.block_pool.size`; allocates `pool_size`-sized state to force growth; checks subsequent smaller allocations fit reclaimed pre-growth space.
- **Dependencies:** `anv_state_pool` + underlying `anv_block_pool` internals from `anv_private.h`, `ASSERT`, pthread mutex/BO cache setup.
- **Integration role:** Verifies nuanced allocator contract: large allocation can skip ahead while old region becomes reusable.
- **Risks/edge cases:** Deeply tied to current offset/padding policy and visible `block_pool` internals; may need updates if internal allocator layout strategy changes.
- **Study notes:** Final assertion confirms a second growth boundary once reclaimed original area is exhausted.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/tests/state_pool_test_helper.h`
- **Purpose:** Shared threaded test harness for state pool tests with varying allocation chunk patterns.
- **Important symbols/config:** `state_pool_test_context`, per-thread `job`; `chunk_size = 1 << (job->id % log2(states_per_thread))`; each thread allocates/fills/frees batches.
- **Dependencies:** `pthread` barriers/threads, `util_logbase2` from `util/u_math.h`, ANV state pool alloc/free/map fields, `ASSERT`.
- **Integration role:** Encapsulates common stress pattern used by multiple state pool test files, reducing duplication and keeping behavior consistent.
- **Risks/edge cases:** Requires `states_per_thread` to be power-of-two compatible with `util_logbase2`-based pattern for intended distribution; stack array `states[chunk_size]` depends on chosen chunk size.
- **Study notes:** Writes marker bytes (`memset(...,139,16)`) to exercise mapped CPU-visible memory and catch invalid mapping/lifetime issues.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/tests/test_common.h`
- **Purpose:** Shared test assertion interface across C and C++ test code.
- **Important symbols/config:** `ASSERT(cond)` macro calls `FAIL_IN_GTEST(__FILE__, __LINE__, ...)`; `extern "C"` guards for C++ compatibility.
- **Dependencies:** Declaration dependency on `FAIL_IN_GTEST` implementation (provided in `hasvk_tests.cpp`); includes `dev/intel_device_info.h`.
- **Integration role:** Unifies failure reporting path so plain C test files can emit line-accurate GTest failures.
- **Risks/edge cases:** `ASSERT` reports failure but does not abort control flow immediately unless test framework handling does so; behavior depends on GTest fail semantics in call context.
- **Study notes:** This is the key glue enabling mixed-language test suite composition without rewriting C tests into C++.

