# Research: sources/graphics/vulkan-validation-layers/layers/stateless/sl_ray_tracing_micromap.cpp

Source group: `group-022057-c70938163db9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/stateless/sl_ray_tracing_micromap.cpp`

- **Purpose**
  - Stateless pre-call validation for `VK_EXT_opacity_micromap` commands (create/destroy/build/copy/query/compatibility/size APIs).
  - Enforces feature gating, mode enums, pointer/address null checks, and alignment constraints before driver call.

- **Important symbols / configuration**
  - Entry points: `manual_PreCallValidate*Micromap*EXT(...)` methods on `stateless::Device`.
  - Feature gates used: `enabled_features.micromap`, `micromapCaptureReplay`, `micromapHostCommands`.
  - Property-driven checks: `phys_dev_ext_props.acc_structure_props.minAccelerationStructureScratchOffsetAlignment`.
  - Critical validations:
    - Device address alignments: scratch (`min...ScratchOffsetAlignment`), data/triangle array (`256`), host buffers (`16`).
    - Copy mode restrictions:
      - copy micromap: `COMPACT`/`CLONE`
      - micromap→memory: `SERIALIZE`
      - memory→micromap: `DESERIALIZE`
    - Mutual exclusivity: `pUsageCounts` vs `ppUsageCounts`.
    - Query type restriction: only compacted/serialization size query types.

- **Dependencies**
  - `utils/math_utils.h` (`IsPointerAligned`)
  - `error_message/error_location.h` (`Location`, field-path error targeting)
  - Vulkan string helpers (`string_Vk*`) for diagnostics
  - `stateless_validation.h` base infra (`LogError`, feature/property state)

- **Integration role**
  - Works as API-front-door validator in stateless layer; catches obvious spec violations without object lifetime/state tracking.
  - Some TODO comments explicitly defer buffer-address/stateful checks to CoreChecks.

- **Risks / edge cases**
  - Known gap: null/validity checks for device addresses are partly TODO’d for CoreChecks, so responsibility is split.
  - Hardcoded alignment constants (`256`, `16`) must stay synced with spec revisions.
  - Using `device` in some command-buffer validation logs may affect diagnostic object attribution consistency.

- **Study notes**
  - Good example of VUID-to-condition mapping style and `Location::dot(...)` pathing.
  - Compare with CoreChecks for complementary address/buffer backing validation.

---

## `sources/graphics/vulkan-validation-layers/layers/stateless/sl_ray_tracing_nv.cpp`

- **Purpose**
  - Stateless validation for legacy/extension NV ray tracing paths: acceleration structure NV create/build/query, ray tracing pipeline NV creation, and newer NV cluster acceleration input validation dispatch.

- **Important symbols / configuration**
  - Geometry validators:
    - `ValidateGeometryTrianglesNV`, `ValidateGeometryAABBNV`, `ValidateGeometryNV`
    - Enforce format/index-type allowlists and offset alignment multiples.
  - AS info validator:
    - `ValidateAccelerationStructureInfoNV`
    - Checks type/instance/geometry consistency, conflicting flags, limits (`maxGeometryCount`, `maxInstanceCount`, `maxTriangleCount`), homogeneous geometry types for BLAS.
  - Pipeline flag validator:
    - `ValidateCreateRayTracingPipelinesFlagsNV`
    - Rejects many KHR/EXT/NV-incompatible bits for NV pipeline creation path.
  - Shader stage/pipeline creation checks in `manual_PreCallValidateCreateRayTracingPipelinesNV`:
    - Stage create info common validation, feedback count consistency, flags2 bridging via `VkPipelineCreateFlags2CreateInfo`, derivative pipeline base index/handle rules, pipeline binary info checks.
  - Cluster AS commands/build-size APIs:
    - Validates `sType` and `opType`-dependent `opInput` pointer presence + delegated per-op validators.

- **Dependencies**
  - `utils/math_utils.h` (`IsIntegerMultipleOf`)
  - `utils/vk_api_utils.h` (`IndexTypeByteSize`, helpers)
  - Generated flag metadata (`generated/enum_flag_bits.h`)
  - Context helpers (`ValidateFlags`, `ValidateStructType`)
  - Cluster input validators are external methods in same `Device` class (not shown here).

- **Integration role**
  - Bridges old NV ray tracing API semantics and newer Vulkan flag2/pNext patterns into a consistent stateless validation layer.
  - Provides reusable geometry/AS validators shared by multiple NV entry points.

- **Risks / edge cases**
  - Mixed legacy/new flag spaces are error-prone; regressions possible if new flag bits are added upstream.
  - Triangle count derives from `indexCount / 3`; assumes triangle-list semantics and correct indexCount interpretation.
  - Cluster op-type coverage depends on explicit branching; new `opType` values may require code updates to avoid under-validation.

- **Study notes**
  - Useful for understanding how validation layers preserve extension-specific behavior while reusing common helpers.
  - Track VUID differences between command and non-command variants (`is_cmd` branching).

---

## `sources/graphics/vulkan-validation-layers/layers/stateless/sl_render_pass.cpp`

- **Purpose**
  - Large stateless validation module for render pass creation, begin render pass / dynamic rendering begin, attachment/layout compatibility, feature-gated pNext structs, and limited render-pass usage state recording for later pipeline checks.

- **Important symbols / configuration**
  - Core creation path:
    - `ValidateCreateRenderPass(...)` called by both `manual_PreCallValidateCreateRenderPass` and `...CreateRenderPass2`.
    - Converts RP1→RP2 via `ConvertVkRenderPassCreateInfoToV2KHR`.
  - Key specialized validators:
    - `ValidateSubpassGraphicsFlags` for dependency stage masks in graphics-only render-pass context.
    - `ValidateRenderPassTileShadingCreateInfo` (QCOM tile shading feature/flag/property constraints).
    - `ValidateRenderPassStripeBeginInfo` (ARM striped render pass geometry/coverage/granularity).
    - `ValidateMultiviewPerViewRenderAreasRenderPassBeginInfo` (QCOM multiview per-view rectangles).
  - Dynamic rendering path:
    - `manual_PreCallValidateCmdBeginRendering` + helpers:
      - `ValidateBeginRenderingColorAttachment`
      - `ValidateBeginRenderingDepthAttachment`
      - `ValidateBeginRenderingStencilAttachment`
      - `ValidateBeginRenderingAttachmentFlagsInfo`
      - `ValidateBeginRenderingFragmentShadingRateAttachment`
      - shared layout/feedback/custom-resolve validators.
  - Recorded state:
    - `RecordRenderPass`, `PostCallRecordCreateRenderPass*`, `PostCallRecordDestroyRenderPass`
    - Tracks per-subpass usage of color/depth-stencil attachments in `renderpasses_states` with mutex.

- **Dependencies**
  - Format/layout utility stack: `vk_format_utils`, `image_utils`, `sync_utils`, `math_utils`.
  - pNext scanning via `vku::FindStructInPNextChain`.
  - String/diagnostic helpers (`string_Vk*`, `FormatHandle`, `Location`).
  - Device feature/property structs:
    - many feature toggles (`dynamicRendering`, `synchronization2`, `maintenance10`, `multiview`, etc.)
    - limits/properties (`maxColorAttachments`, framebuffer limits, fragment shading rate props, tile shading props, striped props).

- **Integration role**
  - Central stateless render-pass/dynamic-rendering conformance gate.
  - Supplies consistent VUID mapping across classic render passes and dynamic rendering.
  - Post-call recording supports cross-call validations (not fully stateless in practice; lightweight cached metadata only).

- **Risks / edge cases**
  - High complexity and extension density increases maintenance burden when new layouts/flags/extensions land.
  - Many conditional VUID branches (`use_rp2`, feature/extension toggles) are regression-prone.
  - Stripe coverage uses area summation and overlap checks; integer overflow risk is low but theoretically possible with extreme extents.
  - Partial state tracking only stores attachment-usage sets; deeper compatibility rules depend on other modules.

- **Study notes**
  - This file is a good map of modern Vulkan render-pass transition: legacy RP, dynamic rendering, vendor extensions coexisting.
  - Follow helper layering pattern: top-level API validator delegates to small semantic checks with focused VUIDs.

---

## `sources/graphics/vulkan-validation-layers/layers/stateless/sl_shader_object.cpp`

- **Purpose**
  - Stateless validation for `VK_EXT_shader_object` creation and shader binary query APIs.
  - Focuses on shader create flags/stage compatibility, code blob alignment/format sanity, linking rules, descriptor-heap mode constraints, and limits.

- **Important symbols / configuration**
  - `ValidateCreateShadersFlags(...)`:
    - Feature-gated flags: fragment shading rate/density map attachment, 64-bit indexing, subgroup flags, indirect bindable.
    - Stage/flag compatibility: dispatch-base only compute, no-task only mesh, fragment-only flags, full-subgroups stage restrictions.
  - `manual_PreCallValidateCreateShadersEXT(...)`:
    - SPIR-V checks: `pCode` 4-byte aligned, `codeSize` multiple of 4, magic number `spv::MagicNumber`.
    - Binary checks: 16-byte alignment.
    - `nextStage` legality by shader stage (vertex/tess/geom/frag/compute/task/mesh).
    - Invalid stage enums (`ALL_GRAPHICS`, `ALL`, Huawei-specific disallowed bits).
    - Descriptor heap mode constraints (`setLayoutCount/pSetLayouts/pushConstant*` must be empty).
    - Linked-stage consistency check across create infos: heap-linked and non-heap-linked cannot mix.
    - Push constant and descriptor set mapping validation delegation.
    - Limit check: `setLayoutCount <= maxBoundDescriptorSets`.
  - `manual_PreCallValidateGetShaderBinaryDataEXT(...)`:
    - Output pointer alignment (`pData` must be 16-byte aligned when non-null).

- **Dependencies**
  - SPIR-V header (`spirv/unified1/spirv.hpp`) for magic constant.
  - Math helpers (`IsPointerAligned`, `IsIntegerMultipleOf`).
  - Internal validators (push constant ranges, descriptor mapping info) from `stateless_validation.h` ecosystem.

- **Integration role**
  - Implements API-front validation for shader-object workflow before heavier shader/module analysis layers.
  - Guards many misuse cases early, especially for mixed pipeline-style linking semantics within shader objects.

- **Risks / edge cases**
  - SPIR-V validation here is intentionally shallow (alignment/size/magic only); semantic SPIR-V validity is elsewhere.
  - Stage transition matrix (`nextStage` rules) is hardcoded and must evolve with new shader stages/extensions.
  - Cross-create-info linked-stage heap consistency only detects one mixed pattern; broader linkage coherence is likely handled in other modules.

- **Study notes**
  - Strong reference for extension-era validation style where one API combines pipeline-era concepts (layouts, linking) with standalone shader objects.
  - Good example of combining per-item validation with a final cross-item consistency pass.

