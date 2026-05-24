# Research: sources/graphics/wlroots/test/test_vulkan_stage_buffer.c

Source group: `group-022309-cf2a36012984`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/test/bench_scene.c`
- **Purpose:** Micro-benchmark for wlroots scene graph operations: tree construction, point hit-testing (`wlr_scene_node_at`), and full buffer traversal (`wlr_scene_node_for_each_buffer`).
- **Important symbols/config:** `tree_spec` controls synthetic scene shape (`depth`, `branching`, `rect_size`, `spread`) and collects stats (`tree_count`, `rect_count`, `max_x/max_y`). `build_tree()` recursively creates `wlr_scene_tree` and leaf `wlr_scene_rect` nodes. `timespec_diff_msec()` is used for throughput output.
- **Dependencies:** C stdlib/time, wlroots scene API (`<wlr/types/wlr_scene.h>`), monotonic clock.
- **Integration role:** Registered as Meson `benchmark('scene', ...)`; used for performance regression visibility, not functional correctness.
- **Risks/limitations:** Synthetic diagonal layout may not represent real compositor workloads. Reported `nodes/ms` in lookup/traversal benches is a derived metric (`(total_nodes * iters) / elapsed`) rather than true visited-node counts. No warmup/statistical variance handling.
- **Study notes:** Default params (`depth=5`, `branching=5`) imply large fanout; tree and rect totals are deterministic from recursion and useful for estimating benchmark scale.

### `sources/graphics/wlroots/test/meson.build`
- **Purpose:** Defines wlroots test/benchmark build targets and conditional execution.
- **Important symbols/config:**  
  - `lib_wlr_internal`: static library made from `lib_wlr` objects to test internal symbols.  
  - `test('box', executable('test-box', ...))`: unit test for box utilities.  
  - Vulkan-gated test: only built/run when `features.get('vulkan-renderer')` is enabled.  
  - `benchmark('scene', executable('bench-scene', ...), timeout: 30)`.
- **Dependencies:** `wlroots`, `wlr_deps`, `wlr_inc`, Meson feature flag map.
- **Integration role:** Central wiring from test sources to CI/runtime targets; also exposes internal Vulkan code to tests via `link_with: lib_wlr_internal`.
- **Risks/limitations:** Internal-object linking can couple tests tightly to private implementation layout. Feature-gated tests may leave gaps on builders without Vulkan renderer enabled.
- **Study notes:** This file is the authoritative map of what gets executed as `test` vs `benchmark`.

### `sources/graphics/wlroots/test/test_box.c`
- **Purpose:** Assertion-based unit tests for `wlr/util/box.h` geometry semantics.
- **Important symbols/config:** Exercises `wlr_box_empty`, `wlr_box_intersection`, `wlr_box_intersects`, `wlr_box_contains_point`, `wlr_box_contains_box`. Explicitly checks edge rules: zero/negative extents, edge-touch non-intersection, inclusive lower vs exclusive upper bounds, NULL handling.
- **Dependencies:** `<assert.h>`, `<stddef.h>`, wlroots box API; runtime assumes assertions enabled (`#ifdef NDEBUG` guard in `main`).
- **Integration role:** Fast correctness guard for core geometry helpers used broadly in rendering/input region math.
- **Risks/limitations:** Primarily hand-picked examples; no randomized/property coverage. Uses `fprintf`/`stderr` in `main` without showing `<stdio.h>` include in this file snippet, which may rely on compiler permissiveness/transitive includes.
- **Study notes:** Good reference for intended boundary semantics when implementing or reviewing box-related logic elsewhere.

### `sources/graphics/wlroots/test/test_vulkan_stage_buffer.c`
- **Purpose:** Unit tests for Vulkan stage-buffer ring allocation/reclaim behavior (internal wlroots Vulkan path).
- **Important symbols/config:**  
  - `BUF_SIZE=1024`, `ALLOC_FAIL=((VkDeviceSize)-1)`.  
  - Helpers: `stage_buffer_init/finish`, `push_watermark`, `watermark_count`.  
  - Core APIs under test: `vulkan_stage_buffer_alloc`, `vulkan_stage_buffer_reclaim`.  
  - Scenarios: simple alloc, alignment, full-limit rejection, wrap-around, reclaim none/partial/all.
- **Dependencies:** Vulkan type usage via internal header `"render/vulkan.h"`, Wayland dynamic array (`wl_array`), assertions.
- **Integration role:** Validates private allocator invariants around head/tail movement and timeline-watermark-based reclamation; built only when Vulkan renderer feature is enabled in Meson.
- **Risks/limitations:** Focused on deterministic small cases; no stress/concurrency tests; assumes internal structure visibility and thus may break with refactors.
- **Study notes:** Encodes intended invariant that allocation must not make `head == tail` (sentinel for full/empty distinction), and demonstrates reclaim progression tied to timeline completion points.

