# Research: sources/graphics/mesa/src/vulkan/runtime/bvh/lbvh_generate_ir.comp

Source group: `group-021835-709d4ab406d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/hploc_internal.comp`
- **Purpose:** Hierarchical PLOC-style internal-node builder that repeatedly merges leaf/node ranges into BVH internal nodes using subgroup-local clustering.
- **Important symbols/configuration:** `delta()`, `SEARCH_RADIUS`, shared arrays (`node_ids`, `node_aabbs`, `candidate_infos`), push constant `hploc_args`, build flags (`64BIT_KEYS`, `PROPAGATE_CULL_FLAGS`).
- **Dependencies:** `vk_build_interface.h` types/helpers (`vk_ir_*`, key pairs, flag helpers), subgroup ballot/shuffle intrinsics, memory-scope semantics (`memoryBarrier` with device scope).
- **Integration role:** Consumes sorted key/id buffer and `ranges`, produces packed internal nodes in `args.bvh` at `internal_node_base`, increments `header.ir_internal_node_count`.
- **Risks:** Heavy reliance on subgroup width assumptions (`SUBGROUP_SIZE`, bitmask packing to `uint64_t`), subtle race/ordering hazards if barriers/atomics are altered, potential type confusion (`hploc_args.ids` declared as `key32` ref but used for 64-bit path too).
- **Study notes:** Understand this as “range claiming + local SAH-like pairwise merging” for large ranges before final compaction; compare behavior against `ploc_internal.comp` for algorithmic differences.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/lbvh_generate_ir.comp`
- **Purpose:** Second LBVH pass that materializes internal IR box nodes bottom-up once both children of a logical LBVH node are ready.
- **Important symbols/configuration:** `lbvh_node_info.path_count`, `atomicAdd` on `path_count` and `ir_internal_node_count`, cached `previous_bounds/previous_id`, `internal_node_base`.
- **Dependencies:** `vk_build_interface.h` structs (`lbvh_node_info`, `vk_ir_box_node`), `fetch_child_flags()` for cull-flag propagation.
- **Integration role:** Takes topology from `lbvh_main.comp` (`node_info`) and writes concrete internal nodes in encoder-required child-before-parent order.
- **Risks:** Correctness depends on exact atomic semantics; `path_count` must start correctly or parent creation can be missed/duplicated; stale visibility without `memoryBarrierBuffer()` would corrupt parent links.
- **Study notes:** The “count==2 continues upward” pattern is the core mechanism; trace one node from leaf-ready to root to internalize synchronization flow.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/lbvh_main.comp`
- **Purpose:** Builds LBVH radix-tree topology from sorted Morton keys by assigning parent/children relationships per internal index.
- **Important symbols/configuration:** `longest_common_prefix()`, direction decision (`dir`), range expansion (`lmax`, binary search), `LBVH_RIGHT_CHILD_BIT`, `path_count` initialization.
- **Dependencies:** Key buffers (`key32_id_pair`/`key64_id_pair`), `lbvh_node_info` buffer, `active_leaf_count` in `vk_ir_header`.
- **Integration role:** Produces `node_info` graph consumed by `lbvh_generate_ir.comp`; handles degenerate `active_leaf_count <= 1` bootstrap.
- **Risks:** Bit-prefix math is sensitive to off-by-one and equal-key handling; 64-bit and 32-bit paths must stay behaviorally aligned.
- **Study notes:** Comments include a useful worked example; verifying split logic against that example is the fastest way to validate understanding.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/leaf.comp`
- **Purpose:** Thin shader entry file that delegates all logic to `leaf.h`.
- **Important symbols/configuration:** `#include "leaf.h"` only.
- **Dependencies:** Entire implementation and interface come from `leaf.h` and transitive headers.
- **Integration role:** Compile unit used by Meson to emit `leaf.spv.h`.
- **Risks:** None in file itself; all behavior/risk lives in included header.
- **Study notes:** Treat as build wrapper, not algorithm source.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/leaf.h`
- **Purpose:** Builds leaf IR nodes for triangles/AABBs/instances, marks active/inactive primitives, updates global bounds and active leaf count.
- **Important symbols/configuration:** `build_triangle`, `build_aabb`, `build_instance`, `calculate_instance_node_bounds`, flags (`ALWAYS_ACTIVE`, `PROPAGATE_CULL_FLAGS`), geometry-type switch.
- **Dependencies:** `vk_build_interface.h` + helpers (`load_indices`, `load_vertices`, node structs, emulated float min/max atomics, instance format).
- **Integration role:** First major build stage: writes per-primitive leaf nodes and id array consumed by Morton/key sort and internal-node builders.
- **Risks:** NaN/inactive handling is policy-heavy and affects traversal/perf; instance pointer indirection (`stride == 8`) is easy to misuse; bounds atomics rely on emulated-float encoding correctness.
- **Study notes:** Distinguish “inactive primitive” from “always active override”; inspect how `geometry_id_and_flags` and instance root flags feed later cull propagation.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/meson.build`
- **Purpose:** Declares BVH GLSL shader compilation pipeline to SPIR-V headers.
- **Important symbols/configuration:** `bvh_shaders` list, include dirs, required GLSL extensions, specialization-compatible compilation command (`--target-env spirv1.5`).
- **Dependencies:** `glslang`, shader source files, headers (`vk_build_interface.h`, `vk_build_helpers.h`, etc.), optional debug info via `with_mesa_debug`.
- **Integration role:** Build-system glue that ensures runtime BVH shaders are generated and included in Mesa build artifacts.
- **Risks:** Missing extension requirement or include dependency causes shader compile/runtime feature failures; adding new shader requires list update.
- **Study notes:** Useful map of all BVH compute stages currently shipped (`leaf`, `morton`, `lbvh_*`, `ploc_internal`, `hploc_internal`).

### `sources/graphics/mesa/src/vulkan/runtime/bvh/morton.comp`
- **Purpose:** Computes Morton keys from leaf-node centers to enable spatial sorting for LBVH/PLOC/H-PLOC construction.
- **Important symbols/configuration:** `morton_component*`, `morton_code*`, `lbvh_key*`, fallback keys for invalid nodes (`0xFF..`), 32-bit vs 64-bit key path.
- **Dependencies:** Leaf IDs and node AABBs in BVH buffer, global min/max bounds from `vk_ir_header`, build flag `VK_BUILD_FLAG_64BIT_KEYS`.
- **Integration role:** Mid-pipeline stage after leaf generation; writes sortable key fields in `key*_id_pair` arrays.
- **Risks:** Normalization divide by `(bvh_bounds.max - min)` is numerically fragile if extent is zero; invalid-node sentinel ordering assumptions must match downstream sort/merge logic.
- **Study notes:** Key precision differs strongly between 32-bit (8 bits/axis effective here) and 64-bit (~21 bits/axis); affects tree quality.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/ploc_internal.comp`
- **Purpose:** Parallel Locally-Ordered Clustering internal-node builder with global phase synchronization and stream compaction.
- **Important symbols/configuration:** `prefix_scan()` look-back scan, `PHASE/fetch_task` protocol, `PLOC_NEIGHBOURHOOD`, `encode/decode_neighbour_offset`, `push_node()`, dual ID buffers (`ids_0`/`ids_1`).
- **Dependencies:** `vk_build_interface.h` + `vk_build_helpers.h` global sync machinery (`USE_GLOBAL_SYNC`), subgroup and workgroup barriers/atomics, node AABB loads from BVH.
- **Integration role:** Alternative to LBVH internal construction for higher-quality clustering; iteratively merges nearest neighbors until one root remains.
- **Risks:** High synchronization complexity (phase counters, task counters, partition inclusive sums) is brittle under small semantic changes; performance/correctness sensitive to workgroup/subgroup sizing.
- **Study notes:** Read in three blocks: neighbor search, mutual-pair merge, compact/prefix-scan. The immediate-neighbor fallback is a deliberate degeneracy fix.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/vk_build_helpers.h`
- **Purpose:** Core GLSL utility header: Vulkan enum mirrors, pointer/reference macros, type wrappers, geometry loaders, flag helpers, and optional global-sync framework.
- **Important symbols/configuration:** `TYPE/REF/DEREF/OFFSET/INDEX`, `pack_ir_node_id`, `aabb_surface_area`, `load_indices`, `load_vertices`, `fetch_child_flags`, `USE_GLOBAL_SYNC` section (`fetch_task`, `PHASE`).
- **Dependencies:** `vk_bvh.h` struct/layout definitions; GLSL extensions (buffer reference, subgroup ops, memory scope semantics) required at compile-time.
- **Integration role:** Shared low-level substrate for all BVH compute shaders; changing this file has cross-stage impact.
- **Risks:** Macro-heavy pointer arithmetic can hide alignment/aliasing errors; sync code correctness is nontrivial and global; enum/value drift from Vulkan spec would break parsing of input buffers.
- **Study notes:** Start with macro/type model, then geometry loaders, then sync framework; this header explains most “magic” seen in stage shaders.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/vk_build_interface.h`
- **Purpose:** Defines shared build-time interface: specialization constants, build flags, push-constant argument structs, and stage-shared helper structs.
- **Important symbols/configuration:** specialization IDs (`SUBGROUP_SIZE_ID`, `BUILD_FLAGS_ID`, etc.), flags (`ALWAYS_ACTIVE`, `PROPAGATE_CULL_FLAGS`, `64BIT_KEYS`), args structs (`leaf_args`, `morton_args`, `lbvh_*_args`, `ploc_args`, `hploc_args`).
- **Dependencies:** Includes `vk_build_helpers.h` under `VULKAN`; relies on `vk_bvh.h` types in non-Vulkan host context.
- **Integration role:** ABI contract between host driver code and shaders (buffer addresses, offsets, flags, feature toggles).
- **Risks:** Any host/shader mismatch in struct layout, flag meanings, or specialization constants can silently corrupt BVH output.
- **Study notes:** This is the best single file for understanding pipeline data flow and per-stage input/output buffers.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/vk_bvh.h`
- **Purpose:** Canonical BVH IR and metadata schema shared by CPU-side and shader-side code.
- **Important symbols/configuration:** node type tags, `vk_ir_header`, node structs (`vk_ir_box_node`, `vk_ir_triangle_node`, `vk_ir_aabb_node`, `vk_ir_instance_node`), invalid constants, sync struct `vk_global_sync_data`.
- **Dependencies:** Vulkan types when not compiling as GLSL (`#ifndef VULKAN`), basic math structs (`vec3`, `mat3x4`) in host fallback.
- **Integration role:** Defines serialized and in-memory contract for build stages and later hardware encoder/traversal paths.
- **Risks:** Layout/packing compatibility is critical; changing fields or order impacts every shader and driver-side consumer.
- **Study notes:** Map this file to producer stages: leaves fill leaf structs, internal passes fill `vk_ir_box_node`, header fields coordinate dispatch and sync.

### `sources/graphics/mesa/src/vulkan/runtime/bvh/vk_debug.h`
- **Purpose:** Minimal debug-print/assert shim for shader code.
- **Important symbols/configuration:** `printf -> debugPrintfEXT` and `assert(expr, message)` in non-`NDEBUG`; no-op macros in release.
- **Dependencies:** `GL_EXT_debug_printf` extension when debug is enabled.
- **Integration role:** Optional diagnostics utility (currently included by `hploc_internal.comp` in this set).
- **Risks:** Debug extension availability and performance overhead in debug builds; assertions are message-only (no hard abort).
- **Study notes:** Safe to ignore for algorithm flow, but useful for instrumenting tricky subgroup/sync issues.

