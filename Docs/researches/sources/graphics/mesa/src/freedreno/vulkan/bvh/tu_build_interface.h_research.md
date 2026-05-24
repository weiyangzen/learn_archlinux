# Research: sources/graphics/mesa/src/freedreno/vulkan/bvh/tu_build_interface.h

Source group: `group-020964-a0345f17293e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/vulkan/bvh/copy.comp`
- **Purpose**: GPU compute shader for AS buffer copying in three modes: raw copy, serialize, deserialize.
- **Important symbols/config**: `copy_args` push constants (`src_addr`, `dst_addr`, `mode`), `TU_COPY_MODE_*`, workgroup size `128`, vectorized 16-byte copy (`uvec4`).
- **Key behavior**:
  - Adjusts source/destination offsets around `vk_accel_struct_serialization_header` and instance pointer table.
  - In serialize mode, writes serialization header (`serialization_size`, `deserialization_size`, `instance_count`) once (`global_id == 0`).
  - Rewrites per-instance BLAS addressing:
    - serialize: stores relocatable value `bvh_ptr - bvh_offset`.
    - deserialize: reconstructs absolute `bvh_ptr = stored_base + bvh_offset`.
- **Dependencies**: `tu_build_interface.h` macros/types (`REF`, `DEREF`, struct layouts), `tu_bvh.h` layout compatibility.
- **Integration role**: Final-stage AS memory transform used after build, for device-local copy and host-visible serialization format transitions.
- **Risks**:
  - Strong ABI/layout coupling to struct sizes and offsets.
  - Assumes 16-byte-safe copy span and aligned data interpretation.
  - Mode-specific address math is easy to break if header/instance layout changes.
- **Study notes**: Trace `instance_offset/instance_end` logic first; it defines exactly when pointer fixups happen during the copy loop.

### `sources/graphics/mesa/src/freedreno/vulkan/bvh/encode.comp`
- **Purpose**: Main BVH encoding shader converting intermediate IR nodes into hardware-oriented Freedreno BVH nodes plus instance descriptors.
- **Important symbols/config**:
  - Push constants `encode_args`.
  - Workgroup size `128`.
  - Core routines: `encode_leaf_node`, `encode_internal_node`, `set_parent`.
  - Node/type flags: `TU_NODE_TYPE_*`, Vulkan geometry/instance flags.
- **Key behavior**:
  - Processes internal nodes in reverse index order so root starts first.
  - Dynamically collapses binary IR hierarchy into up to 8-way children by repeatedly expanding the largest-area internal child.
  - Allocates output node ranges with `atomicAdd(dst_node_offset, found_child_count)`.
  - Encodes internal-node AABBs using reduced-precision base/exponent/mantissa scheme with directed rounding helpers.
  - Emits leaf data for triangles/AABBs/instances, including instance transform inversion and BLAS pointer/offset metadata.
  - Uses device-scope memory barriers to synchronize visibility of `bvh_offset` updates across invocations.
- **Dependencies**: `tu_build_helpers.h`, `tu_build_interface.h`, `vk_build_helpers.h`, `vk_bvh.h` IR node definitions, `tu_bvh.h` output layout/constants.
- **Integration role**: Central producer of the compacted traversal structure; downstream `header.comp` and `copy.comp` depend on its output metadata/layout.
- **Risks**:
  - Concurrency correctness depends on barrier semantics and sentinel values (`VK_UNKNOWN_BVH_OFFSET`, `VK_NULL_BVH_OFFSET`).
  - Precision/rounding path is performance-driven approximation; bounding conservativeness must remain correct.
  - Tree-collapse heuristic (largest surface area expansion) affects traversal quality/perf.
- **Study notes**: Understand the IR ID helpers (`ir_id_to_type/offset`) and the `bvh_offset` state machine; they are the control backbone.

### `sources/graphics/mesa/src/freedreno/vulkan/bvh/header.comp`
- **Purpose**: Single-invocation shader computing final header size fields and copy dispatch dimensions.
- **Important symbols/config**: `header_args`, local size `1`, `DIV_ROUND_UP(compacted_size, 16 * 128)` for `copy_dispatch_size[0]`.
- **Key behavior**:
  - Computes `compacted_size` from `bvh_offset + dst_node_offset * sizeof(tu_internal_node)`.
  - Computes `serialization_size` by adding per-instance `uint64_t` table.
  - Computes exposed `size` by subtracting serialization-only overhead.
  - Writes header fields used by later copy/serialize paths.
- **Dependencies**: `tu_build_interface.h` and `tu_accel_struct_header` contract.
- **Integration role**: Metadata finalization between encode output and copy/serialization dispatch.
- **Risks**:
  - Silent mismatch if struct definitions or serialization header policy change.
  - Arithmetic assumes no overflow in 32-bit intermediates for computed sizes.
- **Study notes**: Compare these formulas against consumer expectations in `copy.comp` to verify consistency.

### `sources/graphics/mesa/src/freedreno/vulkan/bvh/meson.build`
- **Purpose**: Build rules compiling BVH GLSL compute shaders into SPIR-V header blobs.
- **Important symbols/config**:
  - `bvh_shaders` list: `encode.comp`, `header.comp`, `copy.comp`.
  - glslang invocation: `-V`, includes, `--target-env spirv1.5`, `-x`.
  - `custom_target(... .spv.h)` per shader.
- **Dependencies**:
  - External build vars/tools: `prog_glslang`, `vk_bvh_include_dir`, `vk_bvh_includes`, `glslang_quiet`, `vk_glsl_shader_preamble`.
  - Local includes: `tu_build_helpers.h`, `tu_build_interface.h`, `tu_bvh.h`.
- **Integration role**: Produces embedded shader binaries consumed by Vulkan driver runtime.
- **Risks**:
  - High coupling to parent Meson scope variables.
  - Shader include or macro drift breaks runtime ABI even when compilation succeeds.
- **Study notes**: Verify generated `.spv.h` regeneration triggers include dependency updates correctly (`depend_files` is the safeguard).

### `sources/graphics/mesa/src/freedreno/vulkan/bvh/tu_build_helpers.h`
- **Purpose**: Shader-side type registration/alignment shim for Freedreno BVH structures.
- **Important symbols/config**: `TYPE(tu_accel_struct_header, 8)`, `TYPE(tu_leaf_node, 4)`, `TYPE(tu_internal_node, 4)`, `TYPE(tu_compressed_node, 4)`, `TYPE(tu_instance_descriptor, 8)`.
- **Dependencies**: `vk_build_helpers.h` macro framework, `tu_bvh.h` struct definitions.
- **Integration role**: Ensures generated shader pointer/ref macros interpret buffer layouts with correct alignment/stride assumptions.
- **Risks**:
  - Incorrect alignment declaration here causes systemic misreads/writes in all BVH shaders.
- **Study notes**: Treat this as ABI glue; cross-check with C struct packing expectations whenever `tu_bvh.h` changes.

### `sources/graphics/mesa/src/freedreno/vulkan/bvh/tu_build_interface.h`
- **Purpose**: Shared CPU/shader interface for BVH build push constants and copy mode enums.
- **Important symbols/config**:
  - `encode_args`, `header_args`, `copy_args`.
  - `TU_COPY_MODE_COPY/SERIALIZE/DESERIALIZE`.
  - `REF`/`VOID_REF` abstraction for Vulkan GLSL vs host C compilation contexts.
- **Dependencies**: `tu_build_helpers.h` under `VULKAN`; otherwise `<stdint.h>` + `tu_bvh.h`.
- **Integration role**: Contract layer between dispatch setup code and shader execution.
- **Risks**:
  - Any field order/type change is ABI-breaking across host dispatch and shader binaries.
  - Dual-mode (`#ifdef VULKAN`) definitions can diverge if not maintained carefully.
- **Study notes**: This is the first file to inspect when debugging bad push-constant decoding or wrong buffer addresses.

### `sources/graphics/mesa/src/freedreno/vulkan/bvh/tu_bvh.h`
- **Purpose**: Canonical BVH/AS data layout and flags for Freedreno ray tracing pipeline.
- **Important symbols/config**:
  - Global sizes: `AS_RECORD_SIZE` (128), `AS_NODE_SIZE` (64).
  - Core structs: `tu_accel_struct_header`, `tu_leaf_node`, `tu_internal_node`, `tu_compressed_node`, `tu_instance_descriptor`.
  - Bit flags: `TU_NODE_TYPE_*`, `TU_INTERSECTION_TYPE_*`, `TU_INSTANCE_ALL_*`.
- **Dependencies**: `vk_bvh.h` (IR/common BVH defs), Vulkan types (`vk_aabb`, `mat3x4`).
- **Integration role**: Shared ABI for shader writers/readers and host-side AS management; every shader here depends on these exact layouts.
- **Risks**:
  - Layout/padding changes have broad blast radius across encoding, copying, serialization, and traversal consumers.
  - Some fields are documented as CPU-updated vs shader-updated; ownership mistakes can corrupt AS state.
- **Study notes**: The comments encode ownership boundaries and hardware format assumptions; keep them synchronized with shader behavior (`encode.comp`, `header.comp`, `copy.comp`).

