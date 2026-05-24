## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00042-of-00060`)

### Purpose
This chunk is a dense slice of Vulkan Valid Usage ID (VUID) metadata for draw commands, mainly:
- tail of `vkCmdDrawMeshTasksIndirectCountEXT`
- large body of `vkCmdDrawClusterHUAWEI`

It encodes machine-readable validation rules (`vuid`, rule text, spec page) used to enforce API correctness against the Vulkan spec.

### Important symbols / configuration
- Command keys: `vkCmdDrawMeshTasksIndirectCountEXT`, `vkCmdDrawClusterHUAWEI`.
- Rule record shape: `{ "vuid": "...", "text": "...", "page": "chapters/drawing.html" }`.
- Strong focus on:
  - descriptor/pipeline compatibility (`VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, descriptor heap mappings)
  - dynamic state preconditions (`vkCmdSet*` calls required before draw)
  - feature/extension gates (`drawIndirectCount`, `shaderObject`, `dynamicRenderingUnusedAttachments`, many `VK_EXT`/`VK_NV`/`VK_QCOM`/`VK_ANDROID` flags)
  - attachment/layout/sample-count compatibility in dynamic rendering and custom resolve paths
  - shader-stage and SPIR-V type/format matching constraints.

### Dependencies
- Text links point heavily into Vulkan spec chapters (`chapters/drawing.html`) and many feature/limit definitions.
- Rule semantics depend on extension ecosystems: QCOM image processing, descriptor heaps, dynamic rendering, fragment shading rate, sample locations, mixed samples, custom resolve, etc.
- Implicit dependency on consumers that parse VUID JSON (likely validation/codegen tooling).

### Integration role
This chunk acts as a normative rule database segment for draw-time validation. It is especially important for vendor/extension-heavy paths where runtime state, pipeline creation flags, shader object binding, and attachment metadata must align exactly.

### Risks
- Extremely high combinatorial complexity (feature + extension + dynamic-state interactions).
- Easy to regress: missing one required `vkCmdSet*` or mismatched attachment format/sample count can trigger VUID failures.
- Vendor-specific rules (QCOM/HUAWEI/NV/ANDROID) increase portability risk.
- Chunk ends mid-rule (`customResolve-11529`), so this is a partial view and must be interpreted with neighboring chunks.

### Study notes
- Best way to study: group VUIDs by concern, not by raw order:
  1. command-buffer/pipeline binding invariants
  2. descriptors/descriptor-heap mappings
  3. render-pass vs dynamic-rendering compatibility
  4. attachment format/layout/sample-count constraints
  5. dynamic-state “must have called vkCmdSet*” requirements
  6. extension-specific branches (QCOM/NV/ANDROID).
- Track repeated VUID prefixes (`086xx`, `07xxx`, `11xxx`) as families of related constraints.
