# Research: sources/graphics/vulkan-validation-layers/tests/unit/graphics_library.cpp

Source group: `group-022136-b89f60dac260`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/graphics_library.cpp`

### Purpose
Negative-test suite for Vulkan Graphics Pipeline Library (GPL) validation.  
It intentionally builds invalid pipeline/library/layout/descriptor combinations and verifies expected validation errors (`VUID-*`) are emitted.

### Important symbols and configuration
- **Fixture:** `class NegativeGraphicsLibrary : public GraphicsLibraryTest`
- **Core test helpers:**
  - `CreatePipelineHelper` for constructing GPL subsets and linked executables
  - `vkt::GraphicsPipelineLibraryStage` for per-stage shader setup
  - `vkt::PipelineLayout`, `vkt::DescriptorSetLayout`, `OneOffDescriptorSet`
  - `m_errorMonitor->SetDesiredError(...)` / `VerifyFound()`
- **Common init flow:**
  - `Init()` for general graphics validation tests
  - `InitBasicGraphicsLibrary()` for GPL-capable setup
  - `InitRenderTarget()` when render-pass/draw paths are needed
- **Feature/extension gates used repeatedly:**
  - `VK_EXT_graphics_pipeline_library`
  - `VK_KHR_dynamic_rendering`
  - `VK_EXT_extended_dynamic_state`, `VK_EXT_vertex_input_dynamic_state`
  - `VK_EXT_shader_module_identifier`
  - `VK_KHR_pipeline_executable_properties`
  - `VK_KHR_fragment_shading_rate`
  - `VK_EXT_descriptor_buffer`, `VK_EXT_descriptor_heap`
- **State domains heavily exercised:**
  - pipeline layout compatibility and independent sets bit behavior
  - missing/invalid shader subset linkage (VI/PreRaster/FS/FO)
  - render pass vs dynamic rendering consistency
  - multisample/depth-stencil/fragment shading rate cross-library consistency
  - push constants and descriptor set layout compatibility
  - shader stage/module identifier constraints

### Dependencies
- Vulkan core API (`vulkan_core.h`)
- Validation-layer test framework:
  - `layer_validation_tests.h`
  - `pipeline_helper.h`
  - `descriptor_helper.h`
- SPIR-V compile path via `GLSLToSPV(...)`
- Khronos VUID mapping (test correctness depends on spec/VUID updates)

### Integration role
This file is a **spec conformance regression guard** for validation layers:
- Ensures validation catches invalid GPL creation/link/bind/draw patterns.
- Locks behavior for previously reported issues (several tests link to Khronos/GitHub issues).
- Acts as compatibility safety net as new extensions/features are added.

### Risks / fragility
- **High VUID churn sensitivity:** exact VUID strings are hardcoded; spec renumbering or rule splits can break tests.
- **Driver variability:** some shader-module-identifier paths explicitly handle non-deterministic compile-required behavior.
- **Feature matrix complexity:** many tests rely on precise extension/feature/API version combinations; accidental setup drift can cause false failures.
- **State interaction density:** GPL subset linking rules are nuanced; small framework changes may cascade across many tests.

### Study notes
- Best read in thematic clusters rather than linearly:
  1. **Layout/descriptor compatibility:** `DSL*`, `SetLayoutCount*`, `NullDSL*`, `IncompatibleLayouts*`, `IndependentSetLayout*`
  2. **Subset presence/structure:** `MissingPreRasterization`, `MissingFragmentShader`, `MissingFragmentOutput`, `StageCount`, `NullStages`
  3. **Dynamic rendering + DS/CB/MS state:** `MissingDSState*`, `MissingColorBlendState`, `DepthStencilStateIgnored`, multisample family
  4. **Advanced extension interactions:** shader module identifier, descriptor buffer/heap flags, pipeline executable properties
  5. **Draw-time validation:** descriptor binding mismatch, destroyed/invalid linked libraries, view mask/dynamic topology cases
- If maintaining this file, validate changes against both:
  - helper abstractions (`CreatePipelineHelper` behavior), and
  - current Vulkan Valid Usage text/VUID IDs.

