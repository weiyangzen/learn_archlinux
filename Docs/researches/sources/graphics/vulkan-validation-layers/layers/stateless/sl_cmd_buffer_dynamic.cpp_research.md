# Research: sources/graphics/vulkan-validation-layers/layers/stateless/sl_cmd_buffer_dynamic.cpp

Source group: `group-022054-8a51b287cafe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/layers/stateless/sl_buffer.cpp`
- **Purpose:** Stateless pre-call validation for buffer and buffer-view creation paths (`vkCreateBuffer`, `vkCreateBufferView`), including feature/flag/usage compatibility and numeric bounds/alignment checks.
- **Important symbols/config:** `manual_PreCallValidateCreateBuffer`, `manual_PreCallValidateCreateBufferView`, `ValidateCreateBufferFlags`, `ValidateCreateBufferBufferDeviceAddress`, `ValidateCreateBufferTileMemory`; heavy use of `enabled_features`, `phys_dev_props*`, `phys_dev_ext_props`.
- **Dependencies:** `vku::FindStructInPNextChain` for pNext feature structs, format helpers (`vkuFormat*`, `GetTexelBufferFormatSize`), math helpers (`IsIntegerMultipleOf`, `SafeDivision`), generated flag masks (`AllVkBufferUsageFlagBits`).
- **Integration role:** Acts as early API-parameter/spec conformance gate before stateful validation and driver entry; maps failures to precise VUIDs and `Location` fields.
- **Risks:** High branch complexity across optional features/extensions (descriptor heap, tile memory, protected/sparse, maintenance4/11); potential VUID drift as spec evolves; explicit workaround logic for `maxBufferSize==0` hints historical false-positive handling.
- **Study notes:** Track how usage is sourced (`VkBufferUsageFlags2CreateInfo` overrides `usage`), and how protected/sparse/tile-memory rules combine; this file is a strong example of “same API, many extension-dependent legal sets.”

### FILE: `sources/graphics/vulkan-validation-layers/layers/stateless/sl_cmd_buffer.cpp`
- **Purpose:** Large stateless validation surface for command-buffer recording commands (binding buffers, push constants, copy/update/fill operations, transform feedback, conditional rendering, descriptor-buffer commands, cooperative vector matrix conversion, etc.).
- **Important symbols/config:** Reusable helpers `ValidateCmdBindIndexBuffer`, `ValidateCmdPushConstants`, `ValidateViewport`, `ValidateCmdSetDescriptorBufferOffsets`, `ValidateVkConvertCooperativeVectorMatrixInfoNV`; numerous `manual_PreCallValidate*` entrypoints for both legacy and “2/KHR/EXT” forms.
- **Dependencies:** Device limits/features/extensions (`phys_dev_props*`, `enabled_features`, extension tables), address/range utilities (`vvl::range`, `string_range_hex`), numeric/alignment helpers (`IsPointerAligned`, `IsIntegerMultipleOf`), pNext probes.
- **Integration role:** Core stateless guardrail for command recording API correctness; consolidates repeated rules for variant commands to keep behavior consistent and VUID mapping stable.
- **Risks:** Very high maintenance burden from duplicated/near-duplicated checks across command variants; some loops directly dereference user pointers assuming prior parameter validation; overlap checks in memory copy paths are O(n²) per call.
- **Study notes:** Useful pattern: helper-based dedup plus `is_2` VUID switching; also note careful overflow avoidance in push constants and numeric robustness logic in viewport validation.

### FILE: `sources/graphics/vulkan-validation-layers/layers/stateless/sl_cmd_buffer_dynamic.cpp`
- **Purpose:** Stateless validation for dynamic-state commands (viewport/scissor families, dynamic vertex input, discard/exclusive scissor controls, line state, depth clamp range).
- **Important symbols/config:** `manual_PreCallValidateCmdSetViewportWithCount`, `...CmdSetScissorWithCount`, `...CmdSetVertexInputEXT`, `...CmdSetViewport`, `...CmdSetScissor`; reuses `ValidateViewport` and `ValidateCoarseSampleOrderCustomNV`.
- **Dependencies:** Device limits/features, extension version gates (`discard_rectangles_extension_version`, `scissor_exclusive_extension_version`), format capability query via `DispatchGetPhysicalDeviceFormatProperties`.
- **Integration role:** Complements `sl_cmd_buffer.cpp` with dynamic-pipeline-state-specific VUs, especially multiViewport behavior and int32 overflow guards for rectangle math.
- **Risks:** Similar validation logic repeated across old/new command forms can diverge; direct array element access assumes upstream pointer validity checks; extension-version-based behavior is easy to regress.
- **Study notes:** Good file for comparing Vulkan’s “legacy command” vs “with count / dynamic state 2+” validation deltas.

### FILE: `sources/graphics/vulkan-validation-layers/layers/stateless/sl_data_graph.cpp`
- **Purpose:** Stateless validation for ARM Data Graph pipeline creation (`vkCreateDataGraphPipelinesARM`) and pipeline flag constraints.
- **Important symbols/config:** `ValidateCreateDataGraphPipelinesFlags`, `manual_PreCallValidateCreateDataGraphPipelinesARM`; validates allowed flag mask, `dataGraph`/`dataGraphDescriptorBuffer` features, deferred operation and pipeline-cache interactions.
- **Dependencies:** Common pipeline validation helper (`ValidateCreatePipelinesFlagsCommon`), pNext scanning (`VkDataGraphPipelineIdentifierCreateInfoARM`), pNext debug printing.
- **Integration role:** New/extension-specific validation module that plugs into the same pre-call VUID reporting framework as other stateless files.
- **Risks:** Explicit TODOs indicate incomplete coverage (`ValidatePipelineShaderStageCreateInfoCommon`, pipeline binary validation currently disabled), so behavior may lag spec intent.
- **Study notes:** Treat as an evolving area; prioritize tracking TODO re-enablement and any future expansion of valid flag masks.

### FILE: `sources/graphics/vulkan-validation-layers/layers/stateless/sl_descriptor.cpp`
- **Purpose:** Broad stateless validation for descriptor/sampler/query-pool related APIs: sampler creation constraints, descriptor set layout/pool rules, descriptor write/update sanity, descriptor heap writes/binds, YCbCr conversion checks, custom border color registration.
- **Important symbols/config:** `ValidateSamplerCreateInfo` plus sub-helpers (`ValidateSamplerFilterMinMax`, `ValidateSamplerCustomBorderColor`, `ValidateSamplerSubsampled`, `ValidateSamplerImageProcessingQCOM`); `ValidateDescriptorSetLayoutCreateInfo`; `ValidateWriteDescriptorSet`; `ValidateHeapTexelBufferAlignment`; `manual_PreCallValidateWriteResourceDescriptorsEXT` / `...WriteSamplerDescriptorsEXT`.
- **Dependencies:** Format utilities (`vkuFormat*`, `GetTexelBufferFormatSize`), enum/flag string helpers, pNext scanning, alignment/math helpers, descriptor-heap property structs, feature gates across many extensions.
- **Integration role:** Central descriptor-domain stateless policy layer; reused by multiple API entrypoints and cross-references helpers used by other stateless modules.
- **Risks:** Dense extension interaction matrix (descriptor buffer/heap, mutable descriptors, ARM tensor, custom border color, YCbCr) increases regression risk; some checks use `UNASSIGNED` placeholders (spec/VUID still moving); mutable type overlap logic is nontrivial and easy to mis-handle.
- **Study notes:** Focus on three “hot spots”: mutable descriptor type rules, descriptor heap alignment/size contracts, and sampler+YCbCr compatibility rules (many subtle cross-field constraints).

