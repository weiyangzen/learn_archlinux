# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_spirv.cpp

Source group: `group-022018-6fc049b7bc79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_spirv.cpp`

**Purpose**
- Runtime SPIR-V validation layer for `CoreChecks`, covering checks that need device features/properties, pipeline/shader-object state, render pass/dynamic rendering state, descriptor layouts, and specialization-constant-resolved shader IR.
- Bridges stateless SPIRV-Tools validation and Vulkan-object-aware validation, emitting VUID-specific errors/warnings.

**Important symbols / configuration**
- Main orchestrator: `CoreChecks::ValidateShaderStage(...)`.
- High-impact validators:  
  `ValidatePushConstantUsage`, `ValidateShaderInterfaceVariable` (+ `...DSL`, `...YcbcrSampler`), `ValidateCooperativeMatrix`, `ValidateCooperativeVector`, `ValidateShader64BitIndexing`, `ValidateWorkgroupSharedMemory`, `ValidateComputeWorkGroupSizes`, `ValidateTaskMeshWorkGroupSizes`, `ValidateShaderExecutionModes`, `ValidateTransformFeedbackPipeline`, `ValidateShaderTileImage`, `ValidateImageWrite`.
- Shader module entry points:  
  `ValidateShaderModuleCreateInfo`, `RunSpirvValidation`, `PreCallValidateCreateShaderModule`, `PreCallRecordCreateShaderModule`, `PreCallRecordCreateShadersEXT`.
- Specialization constant handling: uses SPIRV-Tools optimizer passes (`SetSpecConstantDefaultValue`, `FreezeSpecConstantValue`, `FoldSpecConstantOpAndComposite`) then re-validates with spirv-val.
- Datagraph (ARM) path:  
  `ValidateDataGraphPipelineShaderModuleSpirv`, `ValidateDataGraphResourceVariables`, `ValidateDataGraphConstants`, `ValidateDataGraphOperations`.

**Dependencies**
- SPIR-V parsing/model: `spirv::Module`, `spirv::EntryPoint`, `spirv::Instruction`.
- SPIRV-Tools: optimizer + validator APIs.
- Vulkan state tracker objects: pipeline, layout, render pass, descriptor set layout, shader stage state.
- Device capabilities/features/limits caches (`phys_dev_props*`, `phys_dev_ext_props`, `enabled_features`, extension flags).
- VUID routing helpers (`GetSpirvInterfaceVariableVUID`, error location/string helpers).

**Integration role**
- Called during pipeline/shader-object creation and shader module creation validation/record paths.
- Acts as the central “semantic legality” gate for shader/runtime compatibility, with per-feature branches (descriptor heap mode, cooperative matrix/vector, mesh/task, tile image, dynamic rendering local read, transform feedback, datagraph).
- Also provides warnings for likely misconfigurations (not only hard errors).

**Risks / fragility**
- Large monolithic file with many feature branches increases regression risk when adding new SPIR-V ops/extensions.
- Heavy dependence on exact property/feature combinations; easy to miss interaction edge cases (pipeline vs shader object vs descriptor heap mapping).
- Specialization-constant re-materialization changes module IDs; diagnostics can be harder to correlate to original source.
- Several paths rely on assumptions/asserts (`assert(false)` on unexpected encodings/opcodes), which can hide graceful handling gaps for future spec additions.
- Performance sensitivity: shader validation includes optional spirv-opt + spirv-val passes.

**Study notes**
- Read `ValidateShaderStage` first to understand control flow and feature gates.
- Then follow three clusters:
  1. Interface/layout checks (`ValidateShaderInterfaceVariable*`, descriptor heap mapping, YCbCr rules).
  2. Compute/mesh/task limits (`LocalSize`, subgroup, shared memory, cooperative matrix/vector).
  3. Module-level validation pipeline (`ValidateShaderModuleCreateInfo` + specialization-constant optimization path).
- Pay attention to pipeline-vs-shader-object split; many VUIDs and flags differ by path.

