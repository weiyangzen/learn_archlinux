# Research: sources/graphics/vulkan-validation-layers/tests/unit/geometry_tessellation_positive.cpp

Source group: `group-022124-d444ffd26748`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/geometry_tessellation.cpp`

- **Purpose:** Negative validation coverage for geometry/tessellation pipeline rules, shader interface compatibility, feature gating, and draw-time execution-mode/topology checks.
- **Core symbols/patterns:** `NegativeGeometryTessellation : VkLayerTest`, `CreatePipelineHelper::OneshotTest`, `m_errorMonitor->SetDesiredError/VerifyFound`, `AddRequiredFeature/AddRequiredExtensions`, `InitRenderTarget` / `InitDynamicRenderTarget`.
- **Key configuration axes tested:**
  - Feature-disabled use (`geometryShader`, `tessellationShader`) and forbidden stage masks.
  - Topology/shader-stage compatibility (`PATCH_LIST`, GS input primitive, dynamic primitive topology).
  - Built-in interface mismatches (`gl_PerVertex` order/size) including shader-object draw path.
  - Device-limit overflow generation for tess/geom input-output components and geom invocation/vertex counts.
  - Tess execution-mode mismatches (subdivision/order/spacing/output vertices) at pipeline-create and draw-time.
  - Point-size propagation rules across tess/geom stages, including maintenance interactions.
- **Dependencies:** Vulkan core API + VVL test framework (`layer_validation_tests.h`, `pipeline_helper.h`), shader-object extensions, dynamic rendering, transform feedback, extended dynamic state.
- **Integration role:** Regression net for many VUID families across static pipeline creation and runtime SPIR-V validation; protects against validator regressions and spec-rule drift.
- **Risks/fragility:**
  - Heavy VUID-string pinning; spec/VUID renumbering will break tests.
  - Some tests are compiler/codegen-sensitive (inline SPIR-V ASM used deliberately).
  - Device-capability dependent; many skip paths reduce coverage on limited hardware.
  - One disabled test documents unresolved spec ambiguity (`DISABLED_TessellationPatchDecorationMismatch`).
- **Study notes:** Map tests by failure surface: feature bits, pipeline state completeness, stage interface matching, execution modes, and draw-time dynamic-state interactions.

## `sources/graphics/vulkan-validation-layers/tests/unit/geometry_tessellation_positive.cpp`

- **Purpose:** Positive counterpart ensuring legal geometry/tessellation scenarios do **not** raise false validation errors.
- **Core symbols/patterns:** `PositiveGeometryTessellation : VkLayerTest`, successful `CreateGraphicsPipeline`, dynamic topology setup/draw.
- **Important scenarios covered:**
  - `maintenance5` relaxing point-size requirement path.
  - Dynamic primitive topology compatibility when state is dynamic.
  - Valid tessellation `point_mode` pipeline with geometry stage writing `gl_PointSize`.
  - Valid VS/GS/FS interface component flow (`InterfaceComponents` regression case).
  - Valid tess+geom primitive topology combination from issue-driven regression.
- **Dependencies:** Same VVL framework helpers, plus required feature/extension enabling (`VK_KHR_maintenance5`, `VK_EXT_extended_dynamic_state`).
- **Integration role:** Guards against overvalidation introduced by negative-rule enforcement; issue-linked tests preserve bug-fix intent.
- **Risks/fragility:** Relies on “no unexpected errors” semantics rather than explicit expected-message checks; future validator behavior changes can silently alter what is being asserted.
- **Study notes:** Read together with negative file as paired constraints/exceptions (especially point-size and dynamic-topology rules).

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av.cpp`

- **Purpose:** Negative and robustness tests for GPU-Assisted Validation (GPU-AV) initialization, feature wiring, shader instrumentation selection, and failure-safe behavior.
- **Core symbols/patterns:** `NegativeGpuAV : GpuAVTest`, `InitGpuAvFramework`, `GetGpuAvValidationFeatures`, `VkLayerSettingEXT` configuration, descriptor/pipeline helpers.
- **Important configuration/symbols:**
  - Layer settings such as `gpuav_select_instrumented_shaders`, `gpuav_shaders_to_instrument`.
  - Validation feature toggles via `VkValidationFeaturesEXT` (`GPU_ASSISTED`, reserve binding slot, sync validation).
  - Shader-object paths and dynamic rendering paths alongside classic pipeline paths.
- **Main coverage themes:**
  - Safe GPU-AV disable/abort when requirements unmet (e.g., Vulkan 1.0).
  - Invalid validation-feature combinations and expected VUIDs.
  - Selective instrumentation behavior (including regex and debug names, and post-pipeline shader destruction).
  - Descriptor-slot exhaustion/reservation warnings and continued functionality.
  - Cleanup/lifetime robustness (bad destroy, leaked resources, leaked memory) without crashes.
- **Dependencies:** `shader_object_helper.h`, `descriptor_helper.h`, `gpu_av_helper.h`, Vulkan extensions (`debug utils`, `shader object`, `validation features`, device address commands).
- **Integration role:** Ensures GPU-AV is operationally safe, correctly configurable, and resilient in edge lifecycle paths.
- **Risks/fragility:**
  - Expected message counts (e.g., `..., 3`) can be brittle across instrumentation changes.
  - Some tests permit/allow noisy failures due to environment/feature variability.
  - Regex/name-based instrumentation behavior depends on object naming and layer internals.
- **Study notes:** Separate mentally into three buckets: initialization policy, instrumentation-selection correctness, and teardown/resource-leak resilience.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_buffer_device_address.cpp`

- **Purpose:** Extensive negative suite for GPU-AV runtime checking of Physical Storage Buffer Address (BDA) safety: OOB, bad pointer chains, alignment, layout rules, atomics, and compiler/codegen edge cases.
- **Core symbols/patterns:** `NegativeGpuAVBufferDeviceAddress : GpuAVBufferDeviceAddressTest`, `InitGpuVUBufferDeviceAddress`, `m_errorMonitor` with `VUID-RuntimeSpirv-PhysicalStorageBuffer64-*`, compute + graphics pipelines, push constants/descriptors carrying raw addresses.
- **Key coverage areas:**
  - Pointer-before/pointer-after OOB via push constants and uniform descriptors.
  - `std140`/`std430`/`scalar`/relaxed block layout behavior and boundary detection.
  - Alignment faults (`...-06315`) and invalid base-address offsets.
  - Proxy/full-struct loads (including diagnostics when toolchain emits full-struct `OpLoad`).
  - Atomic operand paths (`atomicLoad/Store/Exchange/Add/Min/Max`) through BDA pointers.
  - Multi-hop pointer chains where first/last link is invalid.
  - Slang-specific emitted SPIR-V patterns (non-struct pointers, chained access, etc.).
  - GPL linkage scenarios ensuring both VS/FS instrumentation still reports BDA violations.
- **Dependencies:** `descriptor_helper.h`, VVL `range.h`, pipeline helper; optional Slang support; multiple Vulkan feature gates (memory model, scalar layout, GPL, etc.).
- **Integration role:** High-value stress suite for GPU-AV address-range tracking and instrumentation correctness across diverse SPIR-V forms and execution models.
- **Risks/fragility:**
  - Highly sensitive to compiler/SPIR-V generator behavior (comments already note Slang version drift).
  - Some tests match detailed diagnostic strings, not only VUIDs, increasing brittleness.
  - Address-allocation variability is mitigated (e.g., overlap filtering with `vvl::range`), but still environment-influenced.
- **Study notes:** Best studied by matrix: pointer source (push constant/UBO/SSBO), operation type (load/store/atomic), memory layout/alignment model, and pipeline form (compute/graphics/GPL).

