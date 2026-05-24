# Research: sources/multimedia/sof/zephyr/test/CMakeLists.txt

Source group: `group-026239-99bf97e6fb0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/zephyr/test/CMakeLists.txt`
- **Purpose**: Conditionally includes SOF boot-test source files into the Zephyr test build based on Kconfig/device-tree options.
- **Important symbols/configuration**:
  - `CONFIG_SOF_BOOT_TEST` gates core boot tests.
  - `CONFIG_VIRTUAL_HEAP` -> `vmh.c`
  - `CONFIG_SOF_VREGIONS` -> `vpage.c`, `vregion.c`
  - `CONFIG_USERSPACE` -> `userspace/ksem.c`, plus `userspace/test_mailbox.c` when standalone.
  - `CONFIG_SOF_BOOT_TEST_STANDALONE` + `CONFIG_SOF_USERSPACE_INTERFACE_DMA` + DT flags choose Intel HDA/SSP tests.
  - `CONFIG_SOF_USERSPACE_LL` adds low-latency task test.
- **Dependencies**: Zephyr CMake helpers (`zephyr_library_sources*`), Kconfig symbols, DT-generated `CONFIG_DT_HAS_*` capabilities.
- **Integration role**: Build-time routing layer that determines which test coverage exists in a given firmware configuration.
- **Risks**:
  - Silent coverage gaps if required configs are off.
  - Combined `if()` expressions rely on Kconfig values being defined as expected in Zephyr.
- **Study notes**: For any missing test execution, check this file first against the active `.config` and DT output.

### `sources/multimedia/sof/zephyr/test/vmh.c`
- **Purpose**: End-to-end ztest suite for virtual memory heap (`vmh_*`) creation, allocation/free behavior, content integrity checks, and configured heap modes.
- **Important symbols/configuration**:
  - Core APIs under test: `vmh_init_heap`, `vmh_alloc`, `vmh_free`, `vmh_free_heap`.
  - Config struct usage: `struct vmh_heap_config` and `block_bundles_table[]`.
  - Mode toggle: `allocating_continuously` tests two allocator behaviors.
  - Entry test: `ZTEST(sof_boot, virtual_memory_heap)`.
- **Dependencies**:
  - SOF memory headers: `adsp_memory_regions.h`, `sof/lib/regions_mm.h`.
  - Zephyr test/logging: `ztest`, `LOG_MODULE_DECLARE`, `k_cycle_get_32()`.
- **Integration role**: Validates allocator correctness in boot-test context, including allocation failure paths and basic memory write/read sanity.
- **Risks**:
  - Randomized size generation via `k_cycle_get_32()` can make failures less reproducible.
  - `verify_memory_content()` assumes non-zero `alloc_size`; currently protected by callers but fragile if reused.
  - Tests mostly functional; limited fragmentation/long-run stress assertions.
- **Study notes**: Compare behavior differences between continuous vs non-continuous allocation paths, especially configured heap case (`32 * 256` blocks) where 512-byte allocation is expected to fail in single-block mode.

### `sources/multimedia/sof/zephyr/test/vpage.c`
- **Purpose**: Minimal smoke test for virtual page allocator API (`vpage_alloc/free`).
- **Important symbols/configuration**:
  - `ZTEST(sof_boot, vpage)` performs alloc/free sequence with `1` and `2` page requests.
- **Dependencies**:
  - SOF page API: `sof/lib/vpage.h`
  - Zephyr ztest/logging.
- **Integration role**: Quick regression guard that allocator returns non-null and supports reuse after free.
- **Risks**:
  - No negative tests (e.g., zero pages, over-allocation, double-free).
  - No explicit alignment/content checks.
- **Study notes**: Good starting point but low depth; pair with allocator internals or stress tests for stronger coverage.

### `sources/multimedia/sof/zephyr/test/vregion.c`
- **Purpose**: Tests virtual region allocation semantics across interim vs lifetime memory classes, alignment, exhaustion, and teardown.
- **Important symbols/configuration**:
  - Region creation: `vregion_create(CONFIG_MM_DRV_PAGE_SIZE - 100, CONFIG_MM_DRV_PAGE_SIZE)`.
  - Allocation APIs: `vregion_alloc`, `vregion_alloc_align`, `vregion_free`.
  - Memory types: `VREGION_MEM_TYPE_INTERIM` vs `VREGION_MEM_TYPE_LIFETIME`.
  - Finalization: `vregion_info`, `vregion_put`.
- **Dependencies**:
  - SOF vregion API: `sof/lib/vregion.h`
  - Zephyr ztest/logging.
- **Integration role**: Confirms intended lifetime policy:
  - Interim allocations can be freed/reused.
  - Lifetime allocations are non-reclaimable during region life.
- **Risks**:
  - Relies on page-size-dependent sizing; behavior may shift with `CONFIG_MM_DRV_PAGE_SIZE`.
  - No explicit test for invalid alignment/size inputs.
  - Function name typo (`test_vreg_alloc_lifet`) is harmless but reduces readability.
- **Study notes**: This file encodes key allocator policy expectations; useful as executable spec for memory-type semantics.

