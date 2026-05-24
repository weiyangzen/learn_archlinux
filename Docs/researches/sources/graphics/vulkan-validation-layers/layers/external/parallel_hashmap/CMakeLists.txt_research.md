# Research: sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/CMakeLists.txt

Source group: `group-022025-e85731d81f37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/CMakeLists.txt`
- **Purpose:** Registers the vendored `parallel_hashmap` headers as sources of `VkLayer_utils` for build/IDE visibility.
- **Important symbols/configuration:** `target_sources(VkLayer_utils PRIVATE ...)` lists `btree.h`, `meminfo.h`, and core `phmap_*` headers.
- **Dependencies:** Build-time dependency on the `VkLayer_utils` CMake target and the local header files.
- **Integration role:** Declares this third-party header set as part of Vulkan Validation Layers utility code organization.
- **Risks:** Headers are listed, not compiled units; changes in these files can have wide transitive template impacts without obvious CMake-level granularity.
- **Study notes:** Treat this as the manifest/entrypoint for the embedded `parallel_hashmap` component in this repo.

## `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/btree.h`
- **Purpose:** Full header-only ordered-container implementation for `phmap` B-tree variants (`btree_set`, `btree_map`, `btree_multiset`, `btree_multimap`), including node logic, iterators, and container wrappers.
- **Important symbols/configuration:**
  - Comparison model emulation: `weak_equality`, `strong_equality`, `partial_ordering`, `weak_ordering`, `strong_ordering`.
  - Comparator adapters: `key_compare_to_adapter`, `StringBtreeDefaultLess/Greater`, `compare_internal::*`.
  - Parameterization: `common_params`, `map_params`, `set_params`, `TargetNodeSize` (default 256 in public aliases).
  - Core structures: `btree_node`, `btree_iterator`, `btree`.
  - Container facades: `btree_container`, `btree_set_container`, `btree_map_container`, multiset/multimap variants.
- **Dependencies:** Standard C++ type traits/utility headers; local `phmap_fwd_decl.h` and `phmap_base.h`; optional `std::string_view` via `PHMAP_HAVE_STD_STRING_VIEW`; sanitizer hooks and allocator abstractions from `phmap::priv`.
- **Integration role:** Supplies ordered associative containers for internal use where deterministic ordering/range queries are needed; acts as a major foundational data-structure module inside vendored `parallel_hashmap`.
- **Risks:**
  - High template and inline complexity; compile-time and binary-size cost.
  - Manual node memory/layout management and sanitizer poison/unpoison patterns are correctness-sensitive.
  - Comparator contract is strict (must return `bool` or weak-ordering-compatible type).
  - No built-in thread safety; concurrent mutation is unsafe.
  - Portability nuance around compiler-specific warnings/traits, especially MSVC branches.
- **Study notes:** Focus on `internal_locate`, `rebalance_or_split`, `try_merge_or_rebalance`, and node split/merge/rebalance methods to understand correctness/perf. Track invariants: root/leftmost/rightmost sentinel behavior, `kNodeValues`, and multi-container exact-match handling.

## `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/meminfo.h`
- **Purpose:** Cross-platform utility functions for memory metrics (`system`, `total used`, `process used`, `physical`) under `namespace spp`.
- **Important symbols/configuration:**
  - Platform gating macros: `SPP_WIN`, `__linux__`, `__FreeBSD__`.
  - Public functions: `GetSystemMemory`, `GetTotalMemoryUsed`, `GetProcessMemoryUsed`, `GetPhysicalMemory`.
  - All implementations are inline in-header.
- **Dependencies:** OS APIs (`GlobalMemoryStatusEx`, `GetProcessMemoryInfo`, Linux `sysinfo` and `/proc/self/status`, FreeBSD `sysctl`/`kvm`).
- **Integration role:** Lightweight diagnostics/support utility for memory reporting inside the vendored library stack.
- **Risks:**
  - Linux process metric reads `VmSize` (virtual size), not resident set; may mislead if interpreted as RAM usage.
  - Limited error handling (`fopen`, API return checks largely omitted).
  - Integer parsing uses `int` in Linux helper lambda, potential overflow/precision loss on very large processes.
  - Unsupported platforms silently return `0`, which can mask portability gaps.
- **Study notes:** Verify unit consistency (all returned in bytes), and if used for profiling decisions, consider replacing `VmSize` with RSS/PSS depending on intent.

