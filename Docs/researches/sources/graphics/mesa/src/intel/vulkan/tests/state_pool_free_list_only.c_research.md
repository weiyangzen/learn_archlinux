# Research: sources/graphics/mesa/src/intel/vulkan/tests/state_pool_free_list_only.c

Source group: `group-021571-7b8cb4258d67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan/tests/anv_slab_bo_test.c`
- **Purpose:** Unit test for `anv_slab_bo` aligned allocation/reclaim behavior without real kernel BO allocation.
- **Important symbols/config:** `__wrap_anv_device_alloc_bo`, `__wrap_anv_device_release_bo` (link-time wrappers); `anv_slab_bo_alloc_with_alignment`; helpers that inspect `pb_slabs[].reclaim`.
- **Dependencies:** Vulkan core types, `anv_slab_bo.h`, `util/pb_slab.h`, Mesa list helpers, `test_common.h`.
- **Integration role:** Verifies slab-manager selection, free-list accounting, reclaim-list placement, and reuse from the same slab after free.
- **Risks:** `bo` is dereferenced (`bo->...`) before `ASSERT(bo != NULL)`; a failed alloc would crash before assertion reporting. Test is tightly coupled to internal slab list/layout details, so allocator refactors may break it.
- **Study notes:** Good reference for expected `actual_size` vs requested size under explicit alignment and reclaim-list invariants.

## `sources/graphics/mesa/src/intel/vulkan/tests/anv_slab_bo_test.cpp`
- **Purpose:** GTest C++ bridge for C test function in `anv_slab_bo_test.c`.
- **Important symbols/config:** `ANV_C_TEST` macro; `FAIL_IN_GTEST` implementation via `GTEST_FAIL_AT`.
- **Dependencies:** `gtest/gtest.h`, `test_common.h`.
- **Integration role:** Exposes `anv_slab_bo_alloc_with_alignment` to GTest runner and provides assertion sink used by C-side `ASSERT`.
- **Risks:** Minimal; relies on C/C++ linkage consistency.

## `sources/graphics/mesa/src/intel/vulkan/tests/anv_tests.cpp`
- **Purpose:** Main GTest registration unit for multiple ANV C tests (state pool, block pool, shader heap).
- **Important symbols/config:** `ANV_C_TEST` macro; list of extern C test entrypoints; `FAIL_IN_GTEST`.
- **Dependencies:** `gtest/gtest.h`, `test_common.h`, linked C test objects.
- **Integration role:** Aggregates legacy C tests into one C++ test binary interface.
- **Risks:** Defines `FAIL_IN_GTEST` globally; if combined with another TU defining same symbol, could cause duplicate symbol issues unless split into separate binaries.

## `sources/graphics/mesa/src/intel/vulkan/tests/block_pool_grow_first.c`
- **Purpose:** Confirms `anv_block_pool` grows on first allocation when initial pool is too small.
- **Important symbols/config:** `anv_block_pool_init(..., initial_size = block_size/2, max_size = 1GiB)`; single alloc of `block_size = 16KiB`.
- **Dependencies:** `anv_private.h`, `test_common.h`, stub KMD backend, BO cache, pthread mutex.
- **Integration role:** Validates growth path, returned `padding`, and expected `offset == initial_size`.
- **Risks:** Focused on one scenario; does not probe concurrent growth or edge alignments.
- **Study notes:** Uses `anv_block_pool_map`+`memset` as functional sanity for mapped memory validity.

## `sources/graphics/mesa/src/intel/vulkan/tests/block_pool_max_size.c`
- **Purpose:** Verifies block-pool growth respects configured max size and returns OOM when exceeded.
- **Important symbols/config:** `max_size = 1MiB`, fixed `block_size = 16KiB`; loop allocates until full, then one extra allocation expects `VK_ERROR_OUT_OF_DEVICE_MEMORY`.
- **Dependencies:** Same device/bootstrap path as other tests.
- **Integration role:** Guards contract of bounded allocator growth and error signaling.
- **Risks:** Assumes constant-size allocations only; does not validate fragmentation behavior.
- **Study notes:** Also asserts `pool.size <= max_size` on each successful alloc.

## `sources/graphics/mesa/src/intel/vulkan/tests/block_pool_no_free.c`
- **Purpose:** Multi-threaded stress of monotonic block allocation without frees.
- **Important symbols/config:** `NUM_THREADS=8`, `BLOCKS_PER_THREAD=1024`, `NUM_RUNS=32`; per-thread varying `block_size`.
- **Dependencies:** pthreads, block pool APIs, test ASSERT.
- **Integration role:** Exercises allocator concurrency and validates data persistence by writing block offsets into mapped memory.
- **Risks:** Validation is monotonic-order based and may miss some race classes; only no-free path is tested.
- **Study notes:** `validate_monotonic` merges per-thread sequences by current minimum and asserts strict global increase.

## `sources/graphics/mesa/src/intel/vulkan/tests/shader_heap_small_allocs.c`
- **Purpose:** Smoke test for many small/medium shader-heap allocations in both low/high paths.
- **Important symbols/config:** `anv_shader_heap_init` over VA range `{addr=3GiB,size=1GiB}`, orders `21..27`; allocation sizes from 64B to ~16MiB+.
- **Dependencies:** `anv_private.h`, `test_common.h`, shader heap APIs.
- **Integration role:** Ensures allocator returns non-zero `alloc_size` across varied request sizes for both `high=false` and `high=true`.
- **Risks:** Assertions are shallow (success-only); no checks on alignment, address class, reuse, or free behavior.
- **Study notes:** Useful as compatibility guard after allocator internal changes.

## `sources/graphics/mesa/src/intel/vulkan/tests/state_pool.c`
- **Purpose:** Repeated concurrent alloc/free stress for `anv_state_pool`.
- **Important symbols/config:** `num_threads=8`, `states_per_thread=1024`, `num_runs=32`, `block_size=256`, `max_size=1GiB`.
- **Dependencies:** `state_pool_test_helper.h` workload helper, device/bootstrap utilities.
- **Integration role:** Baseline regression test of state-pool behavior under threaded churn.
- **Risks:** Mostly behavioral smoke; limited direct checks of fragmentation, growth bounds, or reuse metrics.
- **Study notes:** Pre-allocates one state so zero offset can be treated as invalid sentinel in helper assertions.

## `sources/graphics/mesa/src/intel/vulkan/tests/state_pool_free_list_only.c`
- **Purpose:** Forces heavy free-list population, then runs threaded state-pool test intended to avoid resizing.
- **Important symbols/config:** `states_per_thread=1<<12`, `block_size=4096`; pre-alloc/free of `num_threads * states_per_thread` states.
- **Dependencies:** Same as `state_pool.c` plus helper header.
- **Integration role:** Targets free-list path specifically, reducing interaction with growth logic.
- **Risks:** Assumes prefilling is sufficient to prevent resize; allocator policy changes could make test less deterministic.
- **Study notes:** Good reference for constructing “free-list-only” workload conditions.

## `sources/graphics/mesa/src/intel/vulkan/tests/state_pool_max_size.c`
- **Purpose:** Tests state-pool behavior with max-size limit under parallel allocation pressure.
- **Important symbols/config:** `NUM_THREADS=8`, `STATES_PER_THREAD=1024`; computes `expected_allocation_fails` from pool capacity; two exported tests (`within_limit`, `over_limit`).
- **Dependencies:** pthread barrier, state-pool APIs, test framework.
- **Integration role:** Verifies allocation failures occur exactly when configured capacity is exceeded and successful per-thread offsets are increasing.
- **Risks:** Expected-failure formula assumes capacity in `block_size` units as modeled by this allocator; behavior changes in packing/granularity could invalidate assumptions.
- **Study notes:** Uses `alloc_size==0` as failure marker rather than Vulkan error code path.

## `sources/graphics/mesa/src/intel/vulkan/tests/state_pool_no_free.c`
- **Purpose:** Multi-threaded no-free stress test collecting state offsets.
- **Important symbols/config:** `NUM_THREADS=8`, `STATES_PER_THREAD=1024`, `NUM_RUNS=32`, `block_size=64`.
- **Dependencies:** pthread barrier, state-pool APIs.
- **Integration role:** Attempts to validate monotonic progression properties under concurrent allocation-only workload.
- **Risks:** Monotonic check selects the **highest** next element each step, unlike the block-pool test’s minimum-merge approach; this may be logically fragile and could over/under-detect ordering issues.
- **Study notes:** Useful to compare against `block_pool_no_free.c` for intended ordering invariant.

## `sources/graphics/mesa/src/intel/vulkan/tests/state_pool_padding.c`
- **Purpose:** Verifies padding/returned-space behavior when a large allocation forces pool growth.
- **Important symbols/config:** captures initial `state_pool.block_pool.size`; allocates state of exactly old pool size; then allocates 4KiB chunks into reclaimed space.
- **Dependencies:** state pool + block pool internals (`state_pool.block_pool`), test utilities.
- **Integration role:** Regression guard for “grow then reuse hole” semantics.
- **Risks:** Depends on internal structure visibility and specific growth/reuse policy, so may be brittle across allocator refactors.
- **Study notes:** Explicitly checks second growth occurs only after reclaimed original region is exhausted.

## `sources/graphics/mesa/src/intel/vulkan/tests/state_pool_test_helper.h`
- **Purpose:** Shared threaded workload generator for state-pool tests.
- **Important symbols/config:** `state_pool_test_context`, per-thread `job`, `alloc_states`, `run_state_pool_test`.
- **Dependencies:** pthreads, `util_logbase2`, `anv_state_pool_alloc/free`, test ASSERT.
- **Integration role:** Centralizes concurrency stress pattern used by multiple tests, improving consistency.
- **Risks:** Assumes `states_per_thread` supports `util_logbase2`-based chunking and is non-zero; no explicit validation. Barrier is initialized but not explicitly destroyed.
- **Study notes:** Varies per-thread allocation batch size (`chunk_size`) to create heterogeneous contention patterns.

## `sources/graphics/mesa/src/intel/vulkan/tests/test_common.h`
- **Purpose:** Common test glue for C tests running under GTest.
- **Important symbols/config:** `ASSERT(cond)` macro forwarding failures to `FAIL_IN_GTEST`; `test_device_info_init` sets `mem_alignment=4096`.
- **Dependencies:** `intel_device_info.h`, C/C++ linkage guards.
- **Integration role:** Provides shared assertion mechanism and minimal device-info bootstrap across all tests.
- **Risks:** `ASSERT` does not itself return/abort C function flow; if failure path continues, follow-on crashes are possible depending on `FAIL_IN_GTEST` behavior.
- **Study notes:** This header is the coupling point between C test code and C++ gtest runtime.

