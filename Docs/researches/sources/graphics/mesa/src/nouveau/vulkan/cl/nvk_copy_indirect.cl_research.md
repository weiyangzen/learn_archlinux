# Research: sources/graphics/mesa/src/nouveau/vulkan/cl/nvk_copy_indirect.cl

Source group: `group-021708-b2d6b3c8d196`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/src/nouveau/vulkan/cl/nvk_copy_indirect.cl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/vulkan/cl/nvk_copy_indirect.cl)
- **Purpose:** GPU-side routine that converts an array of `VkCopyMemoryIndirectCommandKHR` records into packed NV90B5 DMA push commands.
- **Important symbols/config:**
  - `nvk_copy_indirect(...)`
  - Thread index: `get_sub_group_local_id() + cl_group_id.x * 32` (fixed 32-lane mapping).
  - Command size contract: `NVK_COPY_INDIRECT_CMD_WORDS` (asserted at end).
  - NV90B5 methods/fields: `OFFSET_IN_*`, `OFFSET_OUT_*`, `LINE_LENGTH_IN`, `LAUNCH_DMA`.
- **Dependencies:** `nvk_copy_indirect.h`; `nv_push.h` + `nv_push_cl90b5.h` macro packers; `compiler/libcl/libcl_vk.h` for CL/Vulkan-side builtins/types.
- **Integration role:** Likely used as a preprocessing/encoding step for Vulkan indirect copy execution on Nouveau, producing one 8-DWORD push packet per indirect command in `out`.
- **Risks:**
  - Hardcoded subgroup geometry (`* 32`) assumes launch/subgroup behavior matches.
  - No validation of `in_stride`/alignment or command `size` against HW/API limits.
  - `assert` may disappear in non-assert builds; malformed packing would go unchecked.
- **Study notes:** Track how `VkCopyMemoryIndirectCommandKHR.{srcAddress,dstAddress,size}` maps 1:1 into NV90B5 DMA method sequence and why `REMAP_ENABLE_TRUE` is required for this path.

### [sources/graphics/mesa/src/nouveau/vulkan/cl/nvk_copy_indirect.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/vulkan/cl/nvk_copy_indirect.h)
- **Purpose:** Defines fixed packet sizing for encoded indirect copy commands.
- **Important symbols/config:**
  - `NVK_COPY_INDIRECT_CMD_WORDS 8`
  - `NVK_COPY_INDIRECT_CMD_BYTES` derived from word count.
- **Dependencies:** Standard `uint32_t` sizing assumptions from included CL/C environment.
- **Integration role:** Shared ABI contract between encoder kernel and any consumer allocating/reading the output command buffer.
- **Risks:** Any future push-format change must update this constant consistently across producer/consumer code.
- **Study notes:** Verify all call sites allocate `count * NVK_COPY_INDIRECT_CMD_BYTES` and index by words consistently.

### [sources/graphics/mesa/src/nouveau/vulkan/cl/nvk_query.cl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/vulkan/cl/nvk_query.cl)
- **Purpose:** Copies query pool results from device-side pool memory to destination buffer with Vulkan query-result flag handling.
- **Important symbols/config:**
  - `nvk_copy_queries(...)`
  - Availability gate: `available || (flags & VK_QUERY_RESULT_PARTIAL_BIT)`.
  - Per-report write: `vk_write_query(...)`.
  - Optional availability write when `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT`.
- **Dependencies:** `compiler/libcl/libcl_vk.h` (`vk_write_query`, Vulkan flag constants, builtins); `nvk_query.h` for report layout context.
- **Integration role:** Implements the data movement/format behavior for query result copy operations (e.g., Vulkan query result retrieval path) in CL code.
- **Risks:**
  - Raw address arithmetic/casts (`uint64_t` -> pointer) rely on correct alignment/layout from caller.
  - Uses `report[r * 2]`, implicitly depending on interleaved layout (value/timestamp stride).
  - `write_results` is computed but not used directly here; behavior depends on `vk_write_query` semantics.
- **Study notes:** Confirm `vk_write_query` handles flags like `WAIT`, `64_BIT`, and suppression when unavailable; this function supplies availability/values but delegates final encoding policy.

### [sources/graphics/mesa/src/nouveau/vulkan/cl/nvk_query.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/vulkan/cl/nvk_query.h)
- **Purpose:** Declares the query report record layout.
- **Important symbols/config:**
  - `struct nvk_query_report { uint64_t value; uint64_t timestamp; };`
- **Dependencies:** `compiler/libcl/libcl.h` for CL-compatible integer types.
- **Integration role:** Defines memory layout contract likely shared by producers of query reports and copy/readback code.
- **Risks:** Layout/padding assumptions must remain stable across all producers/consumers; timestamp field may be ignored in some copy paths.
- **Study notes:** Cross-check where query reports are written to ensure the `value,timestamp` ordering matches the `report[r * 2]` access pattern in `nvk_query.cl`.

