# Research: sources/graphics/mesa/src/vulkan/runtime/radix_sort/radix_sort_vk_devaddr.h

Source group: `group-021836-f46b845c8495`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/LICENSE`
- **Purpose:** Declares redistribution terms for the radix sort runtime code imported from Fuchsia.
- **Important terms:** BSD-2-Clause-style conditions (retain copyright + disclaimer in source/binary redistributions).
- **Dependencies/integration:** Legal dependency for downstream packaging/distribution; referenced by file header comments in core runtime files.
- **Risks:** Mixed-license subtree (BSD license file here, MIT headers in some newer files) requires correct NOTICE/compliance handling.
- **Study notes:** Treat this as the governing license artifact for original Fuchsia-derived portions.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/meson.build`
- **Purpose:** Build manifest for Vulkan radix sort runtime sources and shader subdir.
- **Important symbols/config:** `subdir('shaders')`; `radix_sort_files` list defines compilation unit membership.
- **Dependencies:** Pulls common Vulkan helpers (`common/vk/*`, `common/util*`) plus runtime headers and u64/u96 entrypoints.
- **Integration role:** Controls which source files are compiled into Mesa’s Vulkan runtime radix sort component.
- **Risks:** File-list drift can silently omit runtime pieces; shader generation in `shaders` must stay in sync with C-side SPIR-V include names.
- **Study notes:** This is the authoritative source inventory for this module.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/radix_sort_u64.c`
- **Purpose:** Creates a 64-bit-keyval radix sort instance by binding the correct SPIR-V module set.
- **Important symbols/config:** `vk_create_radix_sort_u64`; `assert(config.keyval_dwords == 2)`; fixed 8-module table (`init/fill/histogram/prefix/scatter0/1 even+odd`).
- **Dependencies:** Generated shader headers under `radix_sort/shaders/*.spv.h`; core constructor `radix_sort_vk_create`.
- **Integration role:** Thin adapter from target config to generic Vulkan runtime constructor.
- **Risks:** Relies on strict shader ordering matching runtime expectations; assert is debug-time only.
- **Study notes:** Pattern mirrors u96 variant with different pass count/shader set.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/radix_sort_u64.h`
- **Purpose:** Public C API declaration for creating u64 radix sort instance.
- **Important symbols/config:** `vk_create_radix_sort_u64(...)`; C++ `extern "C"` guards.
- **Dependencies:** `radix_sort_vk.h` for core types and config struct.
- **Integration role:** Entrypoint consumed by higher Vulkan runtime code selecting 64-bit mode.
- **Risks:** Minimal; correctness depends on caller-provided `radix_sort_vk_target_config`.
- **Study notes:** Header is intentionally thin and delegates behavior to shared runtime.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/radix_sort_u96.c`
- **Purpose:** Creates a 96-bit-keyval radix sort instance with 3 scatter stages.
- **Important symbols/config:** `vk_create_radix_sort_u96`; `assert(config.keyval_dwords == 3)`; fixed 10-module table (adds `scatter_2_even/odd`).
- **Dependencies:** u96 shader headers in `radix_sort/shaders`; shared `radix_sort_vk_create`.
- **Integration role:** 3-dword specialization wrapper over generic pipeline creation path.
- **Risks:** Same ordering coupling risk as u64; shader/header mismatch would break pipeline creation.
- **Study notes:** Extends u64 pattern by one extra dword pass pair.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/radix_sort_u96.h`
- **Purpose:** Public C API declaration for u96 constructor.
- **Important symbols/config:** `vk_create_radix_sort_u96(...)`.
- **Dependencies:** `radix_sort_vk.h`.
- **Integration role:** API surface for 96-bit sorting target instantiation.
- **Risks:** None in header itself.
- **Study notes:** Symmetric with u64 header; only function name differs.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/radix_sort_vk.c`
- **Purpose:** Core Vulkan radix sort implementation: memory sizing, pipeline creation/destruction, direct and indirect sort command recording.
- **Important symbols/config:**
  - `radix_sort_vk_get_memory_requirements`: computes padded keyval/internal/indirect sizes and alignments.
  - `radix_sort_vk_create` / `radix_sort_vk_destroy`: creates layouts, shader modules, compute pipelines; sets specialization constants from `radix_sort_vk_target_config`.
  - `radix_sort_vk_sort_devaddr` and `radix_sort_vk_sort_indirect_devaddr`: main algorithms (fill/zero -> histogram -> prefix -> iterative scatter with barriers).
  - Wrappers `radix_sort_vk_sort` and `radix_sort_vk_sort_indirect` adapt `VkDescriptorBufferInfo` to device addresses.
- **Dependencies:** Vulkan dispatch table (`vk_device.h`, `vk_command_buffer.h`), barrier helpers, push-constant structs (`shaders/push.h`), shader config IDs (`shaders/config.h`), optional debug utils and extension timestamp hooks.
- **Integration role:** Execution engine that records compute work into caller command buffers; central bridge between target config + shader binaries and runtime sort operations.
- **Risks:**
  - Heavy reliance on ordered pipeline arrays and matching SPIR-V index contracts.
  - Several hard assumptions are documented in comments (8-bit radix, partition alignment behavior, sequential-dispatch behavior).
  - Extension enum usage in this file (`RS_VK_EXT_TIMESTAMPS`) must match external definitions/macros not shown here.
  - Error paths destroy all handles up to `pipeline_count`; correctness depends on zero-initialized handle arrays and Vulkan null-handle tolerance.
- **Study notes:** Read this file in three passes: creation path, direct sort flow, indirect sort flow. The barrier sequence and pass parity (`even/odd`) are key to reasoning about correctness.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/radix_sort_vk.h`
- **Purpose:** Public API and core structs for Vulkan radix sort runtime.
- **Important symbols/config:**
  - `radix_sort_vk_t` internal handle layout and pipeline unions.
  - API: `radix_sort_vk_create/destroy`, memory requirements query, direct/indirect sort entrypoints.
  - `radix_sort_vk_memory_requirements_t`, `radix_sort_vk_sort_info_t`, `radix_sort_vk_sort_indirect_info_t`.
  - `RS_KV_DWORDS_MAX` set to `3`.
- **Dependencies:** Vulkan core types; `target.h` config schema.
- **Integration role:** Contract layer for callers: required buffers/usages, alignment expectations, and behavior of output buffer selection.
- **Risks:** Header includes a likely comment artifact near “Create a Radix Sort instance...” and contains strict usage assumptions that callers must satisfy (buffer usages, alignment, count bounds).
- **Study notes:** This header is the best high-level behavior spec; implementation details in `.c` closely mirror the documented step sequencing.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/radix_sort_vk_devaddr.h`
- **Purpose:** Device-address-oriented API variants and callback hooks for fill/indirect dispatch.
- **Important symbols/config:** `radix_sort_vk_buffer_info_t`; function pointer types `radix_sort_vk_fill_buffer_pfn` and `radix_sort_vk_dispatch_indirect_pfn`; `*_devaddr_info` structs; `radix_sort_vk_sort_devaddr` and `radix_sort_vk_sort_indirect_devaddr`.
- **Dependencies:** `radix_sort_vk.h` base types.
- **Integration role:** Enables runtime embedding where buffer operations are driver/platform-integrated via callbacks and raw device addresses.
- **Risks:** Caller-supplied callbacks are trusted; bad offsets/usages can corrupt GPU memory or dispatch invalid workloads.
- **Study notes:** Useful for lower-level integration than descriptor-based wrappers in `radix_sort_vk.c`.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/radix_sort_vk_ext.h`
- **Purpose:** Optional extension chain structs for radix sort features (currently timestamps).
- **Important symbols/config:** `enum radix_sort_vk_ext_type` with timestamp type; `radix_sort_vk_ext_timestamps` linked-extension struct (`ext` next pointer, query pool, counters).
- **Dependencies:** Vulkan query types; compile-time guard `RADIX_SORT_VK_DISABLE_EXTENSIONS`.
- **Integration role:** Enables opt-in instrumentation without changing core sort API shape (`void *ext` chains).
- **Risks:** Naming consistency risk: enum constant here (`RADIX_SORT_VK_EXT_TIMESTAMPS`) must align with switch cases in implementation.
- **Study notes:** Extension chain pattern is simple singly-linked traversal by `type`.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/radix_sort/target.h`
- **Purpose:** Defines target-tuned configuration schema used to specialize runtime behavior and pipelines.
- **Important symbols/config:** `struct radix_sort_vk_target_config` fields for `keyval_dwords`, workgroup/subgroup log2 sizes, block rows, `nonsequential_dispatch`.
- **Dependencies:** Includes `<stdint.h>`; uses `bool` in struct.
- **Integration role:** Single configuration object threaded through constructors and specialization constants.
- **Risks:** `bool` requires `<stdbool.h>` or prior include; this header currently relies on transitive inclusion context.
- **Study notes:** Config maps directly to specialization constants in `radix_sort_vk_create`, so field semantics are performance-critical.

