# Research: sources/graphics/mesa/src/intel/vulkan/bvh/anv_build_interface.h

Source group: `group-021568-3b5faa2a95f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/vulkan/bvh/README.md`
- **Purpose**: Documents Intel ANV BVH debug workflow: dump modes, dump regions, decode path, and visualization flow.
- **Important symbols/configuration**:
  - `INTEL_DEBUG=bvh_tlas,bvh_blas` -> raw ANV BVH dumps.
  - `INTEL_DEBUG=bvh_tlas_ir_hdr,bvh_blas_ir_hdr` and `..._ir_as` -> IR-level dumps.
  - `INTEL_DEBUG=bvh_no_build` -> skips Intel encoding (forces traversal miss behavior).
  - Dump roots: `bvh_dump/BVH_ANV`, `BVH_IR_HDR`, `BVH_IR_AS`.
- **Dependencies**: `xxd`, `python3`, local `interpret.py`, `visualize_json.html`, simple HTTP server.
- **Integration role**: Operational bridge between runtime debug flags and postmortem inspection tools.
- **Risks**:
  - Decoder accuracy depends on Python `ctypes` structs matching driver structs.
  - Captures only end-of-`CmdBuildAccelerationStructure` snapshots, not `CmdCopy` products.
  - CPU wait + disk writes can perturb performance/timing.
- **Study notes**: Start with `BVH_ANV` + `interpret.py`; validate `enable_64b_rt` before interpreting bitfields.

### `sources/graphics/mesa/src/intel/vulkan/bvh/anv_build_helpers.h`
- **Purpose**: Declares shader-side type metadata bindings (via `TYPE(...)`) for ANV BVH structs.
- **Important symbols/configuration**:
  - `TYPE(anv_accel_struct_header, 8)`, node/leaf descriptors with alignment units.
- **Dependencies**: `vk_build_helpers.h` macro system and `anv_bvh.h` struct definitions.
- **Integration role**: Enables GLSL helper macros (`REF`, `SIZEOF`, typed deref) to correctly access ANV layouts.
- **Risks**: Any mismatch between declared type metadata and actual C struct layout breaks shader memory access semantics.
- **Study notes**: Cross-check every `TYPE(...)` entry with `anv_bvh.h` struct size/alignment assumptions.

### `sources/graphics/mesa/src/intel/vulkan/bvh/anv_build_interface.h`
- **Purpose**: Defines push-constant argument contracts shared by BVH compute shaders.
- **Important symbols/configuration**:
  - `encode_args`, `header_args`, `copy_args`.
  - Copy modes: `ANV_COPY_MODE_COPY`, `..._SERIALIZE`, `..._DESERIALIZE`.
  - Non-`VULKAN` fallback defines `REF(type)`/`VOID_REF` as `uint64_t`.
- **Dependencies**: `anv_build_helpers.h` (shader path), `anv_bvh.h`, `VK_UUID_SIZE`.
- **Integration role**: Stable ABI between CPU dispatch setup and shaders (`encode.comp`, `header.comp`, `copy.comp`).
- **Risks**:
  - Push constant layout drift between CPU and shader side is high-impact.
  - UUID fields are correctness-critical for serialization compatibility checks.
- **Study notes**: Verify packing/order of structs wherever host code writes these push constants.

### `sources/graphics/mesa/src/intel/vulkan/bvh/anv_bvh.h`
- **Purpose**: Canonical ANV BVH format definition (header, internal/leaf nodes, instance layout, offsets/sizes).
- **Important symbols/configuration**:
  - Block/header sizing: `ANV_RT_BLOCK_SIZE=64`, `ANV_RT_BVH_HEADER_SIZE=256`.
  - Node types: `ANV_NODE_TYPE_*`, subtypes, instance flags.
  - Core structs: `anv_accel_struct_header`, `anv_internal_node`, `anv_quad_leaf_node`, `anv_procedural_leaf_node`, `anv_instance_leaf`, `bvh_layout`.
- **Dependencies**: `vk_bvh.h`, Vulkan headers/macros, architecture branch on `GFX_VERx10` in shader users.
- **Integration role**: Ground-truth binary contract consumed by traversal HW assumptions, build/copy/header shaders, and debug parser.
- **Risks**:
  - Member order in `anv_accel_struct_header` is explicitly compiler-sensitive.
  - 48-bit vs 64-bit pointer encoding differences across GPU generations are error-prone.
  - Typo/legacy naming (`ANV_INSTNACE_FLAG_NONE`) suggests historical drift risk.
- **Study notes**: Treat this as source of truth for any decoder or serialization code; revalidate after struct edits.

### `sources/graphics/mesa/src/intel/vulkan/bvh/copy.comp`
- **Purpose**: GPU-side BVH copy/serialize/deserialize implementation, including TLAS BLAS-handle remapping.
- **Important symbols/configuration**:
  - `local_size_x=128`; 16-byte copy stride per invocation.
  - Handles `ANV_COPY_MODE_*`; reads/writes `vk_accel_struct_serialization_header`.
  - Uses `instance_leaves_offset` table to patch `anv_instance_leaf.part1.bvh_ptr`, and `QW_startNodePtr`.
- **Dependencies**: `anv_build_interface.h`, `anv_bvh.h` constants, `VK_UUID_SIZE`, `GFX_VERx10`.
- **Integration role**: Implements Vulkan AS copy/serialization semantics and Intel-specific payload adaptation in one pass.
- **Risks**:
  - Incorrect bounds math for instance leaf pointer region can corrupt memory.
  - Pointer patching differs on Xe3+ vs earlier; masking mistakes are catastrophic.
  - Relies on serialized handle mutability behavior from spec/tests.
- **Study notes**: Focus on `instance_base/instance_offset/instance_end` flow and inline patching logic inside copy loop.

### `sources/graphics/mesa/src/intel/vulkan/bvh/encode.comp`
- **Purpose**: Converts IR BVH (`vk_ir_*`) into ANV hardware BVH encoding, including node collapse (binary -> up to 6-way).
- **Important symbols/configuration**:
  - `local_size_x=32`; cluster size 8 (`anv_cluster`).
  - Key paths: `encode_leaf_node`, `encode_internal_node`, `find_children`, quantization helpers.
  - Root writes `header.aabb` and `rootNodeOffset`; tracks `dst_node_offset` atomically.
  - Debug toggles: `DEBUG_DISABLE_WRITE`, `DEBUG_EXIT_EARLY`.
- **Dependencies**: `anv_build_helpers.h`, `anv_build_interface.h`, IR definitions/macros from `vk_bvh.h` ecosystem, subgroup ops, memory barriers.
- **Integration role**: Core builder kernel producing traversal-ready ANV node stream and instance-leaf pointer table.
- **Risks**:
  - Concurrency-heavy spin/wait + barrier protocol; subtle ordering bugs possible.
  - Collapse logic has edge-case path (`collapsed_child_count > 6`) indicating rare topology stress.
  - Quantization and conservative bounds directly affect traversal correctness/perf.
- **Study notes**: Read in phases: ID remap, speculative collapse, parent-child offset publication, clustered encoding, root finalization.

### `sources/graphics/mesa/src/intel/vulkan/bvh/header.comp`
- **Purpose**: Finalizes ANV BVH header metadata (sizes, serialization size, dispatch sizing, generation mode flag).
- **Important symbols/configuration**:
  - `local_size_x=1`.
  - Computes compacted vs full size using `args.is_compacted`.
  - Sets `copy_dispatch_size[0] = ceil(compacted_size / (16*128))` to match `copy.comp`.
  - Sets `enable_64b_rt` by `GFX_VERx10 >= 300`.
- **Dependencies**: `anv_build_interface.h` types/constants and serialization header size definitions.
- **Integration role**: Post-build metadata authority used later by copy/serialize paths and debug tooling.
- **Risks**:
  - Any mismatch with `copy.comp` lane/stride assumptions breaks copy dispatch correctness.
  - Wrong compacted-size formula causes truncation/overrun in downstream operations.
- **Study notes**: Keep this synchronized with any change to `copy.comp` workgroup shape or per-iteration copy width.

### `sources/graphics/mesa/src/intel/vulkan/bvh/interpret.py`
- **Purpose**: Offline BVH binary dump interpreter: parses ANV dump into JSON graph for debugging/visualization.
- **Important symbols/configuration**:
  - `ctypes` structure mirrors (`AnvAccelStructHeader`, nodes/leaves).
  - `BVHInterpreter.parse_bvh()` + DFS over internal-node child descriptors.
  - Bitfield decoding branches on `enable_64b_rt`.
- **Dependencies**: Python stdlib (`ctypes`, `json`, `sys`), dump format from runtime debug output, consumer `visualize_json.html`.
- **Integration role**: Debug-analysis tooling pipeline from raw hex dump to structured/visual output.
- **Risks**:
  - Apparent schema drift vs `anv_bvh.h` (e.g., header fields/padding naming and counts) can misparse data.
  - Child validity heuristic and node-type mappings are fragile to format evolution.
  - No CLI validation/error UX besides parse exceptions.
- **Study notes**: First verify struct parity with current C headers before trusting decoded output.

### `sources/graphics/mesa/src/intel/vulkan/bvh/meson.build`
- **Purpose**: Build-system logic to compile BVH compute shaders into SPIR-V headers per GPU generation.
- **Important symbols/configuration**:
  - `bvh_shaders = ['encode.comp','header.comp','copy.comp']`.
  - `gfx_versions`: `125`, `200`, `300`, `350` define variants.
  - Invokes `glslang` with `-DGFX_VERx10=...`, include dirs for generic + ANV BVH headers.
  - Output naming: `gfx${ver}_${shader}.spv.h`.
- **Dependencies**: Meson, `prog_glslang`, shared Vulkan shader build preamble vars.
- **Integration role**: Produces generation-specific shader blobs expected by runtime selection (`genX(...)` include convention).
- **Risks**:
  - Wrong mapping between filename version and define value breaks runtime shader compatibility.
  - Include dependency omissions can cause stale rebuilds.
- **Study notes**: Confirm new shader or macro additions are mirrored across all `gfx_versions`.

### `sources/graphics/mesa/src/intel/vulkan/bvh/visualize_json.html`
- **Purpose**: Browser-based BVH visualizer combining D3 tree topology + Three.js geometric view.
- **Important symbols/configuration**:
  - Loads `bvh_dump.json`.
  - D3 renders hierarchy/tooltip; Three.js renders AABBs, triangle leaves, instance points with visibility toggles.
  - External CDN deps: `d3.v6`, `three@0.130.1`, `OrbitControls`.
- **Dependencies**: Output schema from `interpret.py`, local HTTP serving, internet/CDN access unless mirrored locally.
- **Integration role**: Human-debug frontend for inspecting encoded BVH structure and spatial bounds.
- **Risks**:
  - Tight coupling to JSON field names/types; parser drift breaks UI silently.
  - Some node labels/types appear inconsistent (`AnvAabbLeafNode` case not produced by interpreter).
  - Large BVHs may stress DOM/WebGL performance.
- **Study notes**: Validate end-to-end with a known small dump first; then inspect mismatches between expected node types and rendered cases.

