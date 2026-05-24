# Research: sources/graphics/mesa/src/amd/vulkan/bvh/encode_triangles_gfx12.comp

Source group: `group-020779-51085be232fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vulkan/bvh/.clang-format`
- **Purpose:** Local formatting override for `bvh/` sources.
- **Important config:** `BasedOnStyle: InheritParentConfig`, `DisableFormat: false`, `TypenameMacros: [REF]` so GLSL/C-like macro types are parsed correctly.
- **Dependencies:** Parent `.clang-format` in higher directory.
- **Integration role:** Keeps macro-heavy shader headers consistently formatted without breaking `REF(...)` constructs.
- **Risks / study notes:** If `REF` macro behavior changes, formatter parsing may drift; verify formatting stability when adding new typename-like macros.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/README.md`
- **Purpose:** Spec-style documentation for GFX12 BVH8 node encodings and intersect return semantics.
- **Important symbols/config:** Layouts for `radv_gfx12_box_node`, primitive node header/pair-desc bitfields, instance node fields, and VGPR return payload mapping.
- **Dependencies:** Hardware instructions `image_bvh8_intersect_ray` / `image_bvh_dual_intersect_ray`; shared constants in code should match bit allocations documented here.
- **Integration role:** Ground truth for encoder/update shader correctness and debugging of traversal/return data.
- **Risks:** Bitfield mismatches between docs and implementation can silently corrupt traversal or hit attributes.
- **Study notes:** Cross-check `indices_midpoint`, node type/size nibble usage, and `navigation_bits` handling against `encode*.comp`.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/build_helpers.h`
- **Purpose:** Common low-level helpers/macros for BVH shader-side encoding/build logic.
- **Important symbols/config:** `TYPE(...)` declarations, `id_to_offset/id_to_type/pack_node_id`, `node_to_addr/addr_to_node`, `ir_type_to_bvh_type`, instance/pointer flag encoders, SPIR-V rounding convert intrinsics.
- **Dependencies:** `bvh.h`, `spirv_internal_exts.h`, `vk_build_helpers.h`, Vulkan geometry flags.
- **Integration role:** Shared primitive used across encode/copy/update shaders for node addressing and ABI-compatible flags.
- **Risks:** Address pack/unpack bit math is brittle; any change impacts serialization/deserialization and instance pointer correctness.
- **Study notes:** Validate 45-bit/flag-bit assumptions against hardware VA layout and GFX12 pointer flag masks.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/build_interface.h`
- **Purpose:** Push-constant argument ABI and build flag definitions shared by compute shaders.
- **Important symbols/config:** `RADV_BUILD_FLAG_*` extension bits, `copy_args`, `encode*_args`, `header_args`, `update*_args`, IR header driver-internal slot indices.
- **Dependencies:** `vk_build_interface.h`; under `VULKAN` includes `build_helpers.h`, otherwise fallback typedef/macros.
- **Integration role:** Contract between driver dispatch code and shader kernels.
- **Risks:** Field order/size mismatch breaks all kernels; build flag bit allocation must stay in sync with host code.
- **Study notes:** Treat as ABI surface; versioning discipline is critical.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/bvh.h`
- **Purpose:** Core RADV BVH data structures/constants for pre-GFX12 and GFX12 formats.
- **Important symbols/config:** Node type IDs, instance/BLAS pointer flags, accel-struct headers, node structs (`triangle/aabb/instance/box16/box32`, `gfx12_box/instance/primitive`), stack sentinel constants.
- **Dependencies:** `vk_bvh.h`, Vulkan types/matrices/vectors.
- **Integration role:** Shared memory layout backbone for build/update/copy and runtime traversal expectations.
- **Risks:** Any packing/layout drift is catastrophic; many bit-level contracts (e.g., pointer flag bits 54+).
- **Study notes:** Map each struct field back to README bit tables for GFX12 consistency.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/copy.comp`
- **Purpose:** Generic BVH copy/serialize/deserialize kernel (pre-GFX12 leaf-order caveat noted).
- **Important symbols/config:** `RADV_COPY_MODE_*`, serialization header handling, inline instance BLAS address extraction/restoration using `node_to_addr/addr_to_node`.
- **Dependencies:** `build_interface.h`, structs in `bvh.h`.
- **Integration role:** Moves compacted BVH blobs and patches instance-address table during serialize/deserialize.
- **Risks:** Mode-specific offset math is easy to miscompute; guarded logic excludes BVH8 due to different leaf ordering.
- **Study notes:** Verify instance table size/address base calculations and `node_end` gating.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/copy_blas_addrs_gfx12.comp`
- **Purpose:** GFX12-specific BLAS address copy/patch pass for serialization/deserialization.
- **Important symbols/config:** Uses `leaf_node_offsets_offset` to locate instance nodes, patches `pointer_flags_bvh_addr` while preserving high pointer-flag bits.
- **Dependencies:** `build_interface.h`, GFX12 instance structs in `bvh.h`.
- **Integration role:** Complements generic copy path for BVH8 where instance data/ordering differ.
- **Risks:** Bitmask `0xFFC0000000000000` must match pointer flag region exactly; wrong mask corrupts node address or flags.
- **Study notes:** Confirm `instance_count` iteration aligns with leaf-offset table semantics.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/encode.comp`
- **Purpose:** Pre-GFX12 BVH encoder: writes leaf nodes, builds internal box nodes, sets parent links/root header.
- **Important symbols/config:** Child collapsing heuristic to fill up to 4-way nodes, optional `box16` choice by surface-area error ratio, `RADV_BUILD_FLAG_NO_INFS` workaround, cull-flag propagation.
- **Dependencies:** `build_helpers.h`, `build_interface.h`, `encode.h`, `vk_ir_*` node layouts.
- **Integration role:** Main TLAS/BLAS encoding kernel for legacy BVH format.
- **Risks:** Busy-wait on `VK_UNKNOWN_BVH_OFFSET` relies on synchronization correctness; collapsing/parent bookkeeping bugs can orphan nodes.
- **Study notes:** Track the `dst_node_offset` atomic allocation path and parent writeback location math.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/encode.h`
- **Purpose:** Shared encoding helpers for triangles/AABBs/instances and generic bit-packing utilities.
- **Important symbols/config:** `radv_encode_*_gfx10_3`, `radv_encode_*_gfx12`, `bit_writer` API, `RADV_GFX12_UPDATABLE_PRIMITIVE_NODE_INDICES_OFFSET`.
- **Dependencies:** `build_helpers.h`, Vulkan/IR node structs.
- **Integration role:** Common implementation used by encode/update passes to ensure identical packed layout.
- **Risks:** `bit_writer_write` edge behavior around 32-bit boundaries is critical; duplicated function name overloads rely on GLSL preprocessing/toolchain support.
- **Study notes:** Validate `indices_midpoint` and pair-desc placement against README and update pass read offsets.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/encode_gfx12.comp`
- **Purpose:** GFX12 internal-node/leaf scheduling encoder with subgroup cluster cooperation.
- **Important symbols/config:** `radv_invocation_cluster` (8 lanes/node), node collapsing, pair/batch triangle compression hooks, quantized child bounds encoding, leaf-offset write option.
- **Dependencies:** `build_helpers.h`, `build_interface.h`, `encode.h`, `invocation_cluster.h`.
- **Integration role:** Primary BVH8 structure builder; may emit immediate primitive nodes or deferred triangle encode tasks.
- **Risks:** High synchronization complexity (`memoryBarrier` loops), task bookkeeping for batch compression, and child ordering/node_size metadata correctness.
- **Study notes:** Follow control-flow split for `PAIR_COMPRESS` vs `BATCH_COMPRESS`; both alter child/type semantics.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/encode_triangles_gfx12.comp`
- **Purpose:** Advanced GFX12 deferred triangle batch compressor that packs many triangle pairs into minimal primitive nodes.
- **Important symbols/config:** Cluster size 8, retry mode (`RADV_BUILD_FLAG_BATCH_COMPRESS_TRIANGLES_RETRY`), dynamic vertex dedup, bit-budget heuristic selection, two-batch merge for single-triangle nodes.
- **Dependencies:** GLSL subgroup/explicit type extensions, `build_*`, `encode.h`, `invocation_cluster.h`, `vk_debug.h`.
- **Integration role:** Second-stage encoder consuming `radv_triangle_encode_task` produced by `encode_gfx12.comp`.
- **Risks:** Most complex kernel here; heavy subgroup coordination and bit arithmetic can deadlock/corrupt if any ballot/index assumption fails.
- **Study notes:** Focus on retry-path invariants and parent child-entry rewrite logic (`node type`/jump size/primitive_base_id rewrites).

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/header.comp`
- **Purpose:** Finalizes accel-struct header metadata after build.
- **Important symbols/config:** Computes `update_dispatch_size`, `compacted_size`, `serialization_size`, `copy_dispatch_size`, `size`.
- **Dependencies:** `build_interface.h`, header struct definitions.
- **Integration role:** Produces dispatch dimensions and sizes consumed by copy/update kernels and host-side APIs.
- **Risks:** Integer overflow/alignment mistakes can break memory bounds or dispatch coverage.
- **Study notes:** `update_dispatch_size[0]` formula ties directly to internal-node count and 8-lane cluster design.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/invocation_cluster.h`
- **Purpose:** Subgroup utility layer for fixed-size invocation clusters.
- **Important symbols/config:** `radv_invocation_cluster`, init function, `radv_read_invocation`, `radv_ballot`, `radv_first_active_invocation`.
- **Dependencies:** GLSL subgroup operations (`subgroupShuffle`, `subgroupBallot`).
- **Integration role:** Core abstraction enabling encode/update GFX12 cooperative algorithms.
- **Risks:** Assumes cluster size power-of-two and `<32`; misuse can produce wrong masks/shuffles.
- **Study notes:** This file is foundational for reasoning about per-cluster control flow and data exchange.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/leaf.comp`
- **Purpose:** Leaf build helper specialization for instance AABB computation (used via included `leaf.h` framework).
- **Important symbols/config:** `update_instance_aabb`, `calculate_fine_instance_node_bounds`, transformed AABB from OBB using absolute matrix trick.
- **Dependencies:** `build_helpers.h`, external `leaf.h` convention macro `CALCULATE_FINE_INSTANCE_NODE_BOUNDS`.
- **Integration role:** Supplies refined instance bounds computation for build/update of instance geometry.
- **Risks:** Mixed indentation/style suggests less formatting hygiene; traversal only inspects root and one box32 level (intentional but limited depth).
- **Study notes:** NaN initialization path for empty roots is explicit; verify this matches downstream expectations.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/meson.build`
- **Purpose:** Build-system wiring for compiling BVH GLSL compute shaders to SPIR-V headers.
- **Important symbols/config:** `bvh_shaders` list, include dirs, `bvh_includes` dependencies, `custom_target` loop emitting `*.spv.h`.
- **Dependencies:** `glslang`, shared Vulkan BVH headers, shader preamble variables.
- **Integration role:** Ensures shader sources are compiled and embedded for driver runtime.
- **Risks:** Missing shader in `bvh_shaders` means kernel silently unavailable; dependency list must include all shared headers.
- **Study notes:** `encode_triangles_gfx12` inclusion indicates multi-pass GFX12 pipeline is build-enabled.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/update.comp`
- **Purpose:** Pre-GFX12 BVH refit/update kernel: rebuilds leaves then propagates bounds upward.
- **Important symbols/config:** `fetch_parent_node`, leaf rebuild via `radv_build_triangle/aabb`, per-parent readiness counter (`internal_ready_count`), optional in-place behavior.
- **Dependencies:** `build_interface.h`, `update.h`.
- **Integration role:** Supports dynamic geometry updates without full rebuild.
- **Risks:** Atomic ready-count synchronization and parent traversal correctness are critical; wrong `leaf_node_size` or `first_leaf_offset` breaks indexing.
- **Study notes:** Source parent topology is read from `src_bvh`, while bounds/children may be written to `dst_bvh`.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/update.h`
- **Purpose:** Shared leaf reconstruction helpers for update passes (triangles/AABBs, gfx10 and gfx12 encode paths).
- **Important symbols/config:** `radv_build_triangle`, `radv_build_aabb`; transform application; geometry/primitive ID wiring.
- **Dependencies:** `encode.h`, geometry loading helpers (`load_indices/load_vertices`) from included Vulkan BVH helper stack.
- **Integration role:** Centralizes leaf node regeneration logic used by both update kernels.
- **Risks:** Transform interpretation/layout assumptions (3x4 in 4x4 expansion) and ID field width assumptions can affect hit identity.
- **Study notes:** `gfx12` bool selects encoder path, ensuring consistent node format during refit.

---

### `sources/graphics/mesa/src/amd/vulkan/bvh/update_gfx12.comp`
- **Purpose:** GFX12 BVH8 refit kernel with 8-lane cluster processing per internal node.
- **Important symbols/config:** Reads primitive indices from fixed offset in primitive node, rebuilds leaf bounds, waits on child readiness for internal nodes, re-quantizes child boxes.
- **Dependencies:** `build_interface.h`, `invocation_cluster.h`, `update.h`.
- **Integration role:** GFX12 counterpart to `update.comp`; updates primitive nodes and internal quantized bounds/top-level AABB.
- **Risks:** Busy-wait loops on readiness flags can stall if producer paths fail; child type decoding (`dword2>>24`) must stay ABI-consistent with encode.
- **Study notes:** Uses separate `args.bounds` scratch + `internal_ready_count` to propagate internal-node completion bottom-up.

