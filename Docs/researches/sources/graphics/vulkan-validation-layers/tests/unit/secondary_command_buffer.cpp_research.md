# Research: sources/graphics/vulkan-validation-layers/tests/unit/secondary_command_buffer.cpp

Source group: `group-022151-7727750cfdba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/render_pass_positive.cpp`
- **Purpose**: Positive/regression coverage for render pass and dynamic-rendering-adjacent behavior, focused on preventing false positives in layout transitions, subpass dependencies, attachment aliasing/usage, and extension-specific render pass paths.
- **Important symbols/config**: `PositiveRenderPass` fixture; helpers `RenderPassSingleSubpass`, `RenderPass2SingleSubpass`, `CreatePipelineHelper`, `OneOffDescriptorSet`; frequent feature/extension gates (`imagelessFramebuffer`, `separateDepthStencilLayouts`, `VK_ARM_render_pass_striped`, `maintenance7`, `VK_EXT_multisampled_render_to_single_sampled`, etc.).
- **Dependencies**: Vulkan core + many extensions, test framework wrappers (`vkt::*`, `vku::InitStructHelper`, `m_command_buffer`, `m_default_queue`, `m_errorMonitor`).
- **Integration role**: Guards validator state tracking across begin/end render pass, subpass transitions, mixed depth/stencil layouts, 3D image slice views, and compatibility with RP2 and dynamic rendering rules.
- **Risks**: High matrix of feature-dependent skips can reduce coverage on common CI GPUs; layout/sync tests are sensitive to subtle framework behavior and may miss regressions if execution path is skipped.
- **Study notes**: Group by theme when reading: (1) layout transitions, (2) attachment/reference edge cases, (3) extension-specific behavior. The provided excerpt ends mid-file, so this is partial coverage.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/robustness.cpp`
- **Purpose**: Negative tests for `VK_EXT_pipeline_robustness` and robustness2 interactions; ensures correct VUID emission when feature/extension prerequisites are missing.
- **Important symbols/config**: `NegativeRobustness`; `VkPipelineRobustnessCreateInfo`; `CreateComputePipelineHelper`; stage-level `pNext` robustness chaining; shader-module-identifier path (`VK_EXT_shader_module_identifier`).
- **Dependencies**: `VK_EXT_pipeline_robustness`, `VK_EXT/KHR_robustness_2`, optional extension probing, feature queries via `GetPhysicalDeviceFeatures2`.
- **Integration role**: Validates feature-gating logic in pipeline creation for storage/uniform/vertex/image robustness behaviors (`06926`–`06934`, `06930`).
- **Risks**: Environment-dependent branching (API version and optional extension exposure) can make failures non-reproducible across machines.
- **Study notes**: Map each test block to one VUID; this file is mainly a spec conformance matrix for robustness knobs.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/robustness_positive.cpp`
- **Purpose**: Positive counterpart to robustness negatives; confirms legal robustness and null-descriptor combinations do not trigger false errors.
- **Important symbols/config**: `PositiveRobustness`; descriptor updates with null acceleration-structure handles; `VkPipelineRobustnessCreateInfo` accepted cases; both `KHR` and `EXT` robustness2 paths.
- **Dependencies**: `VK_EXT_pipeline_robustness`, `VK_EXT/KHR_robustness_2`, `VK_NV_ray_tracing`, `nullDescriptor`, `pipelineRobustness`.
- **Integration role**: Protects against over-validation in robustness feature handling and descriptor update paths.
- **Risks**: Narrow positive cases; if spec interpretation evolves, these tests may need synchronized VUID/runtime expectation updates.
- **Study notes**: Read alongside `robustness.cpp` as allowlist vs denylist behavior.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/sampler.cpp`
- **Purpose**: Large negative suite for sampler creation/use validation: feature gating, invalid enum/value combos, descriptor/image/sampler compatibility, and shader-instruction-level unnormalized-coordinate checks.
- **Important symbols/config**: `NegativeSampler`; `CreateSamplerTest`; `SafeSaneSamplerCreateInfo`; runtime draw-time checks using `m_errorMonitor`; custom SPIR-V assembly tests (`OpInBoundsAccessChain`, `OpCopyObject`, shared `OpSampledImage`) for hard-to-hit validator paths.
- **Dependencies**: Core sampler rules plus many extensions (`custom_border_color`, `sampler_filter_minmax`, `image_robustness`, `sampler_ycbcr_conversion`, `non_seamless_cube_map`, etc.), descriptor/pipeline helpers.
- **Integration role**: Covers both stateless create-time validation and stateful draw-time validation where shader usage + descriptor state must be jointly analyzed.
- **Risks**: Very broad and brittle surface area; hardware format support and extension variability can reduce exercised cases. One test is explicitly disabled/TODO, indicating known coverage gap.
- **Study notes**: Best read by buckets: (1) create-time VUIDs, (2) descriptor/YCbCr correctness, (3) shader-instrumented runtime VUIDs (`08609/08610/08611`, etc.).

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/sampler_positive.cpp`
- **Purpose**: Positive tests for sampler behaviors that are easy to over-reject (mirror clamp across API/extension boundaries, YCbCr conversion handle mismatch scenario).
- **Important symbols/config**: `PositiveSampler`; `AllowPromotedExtensions`; explicit Vulkan version pinning; maintenance6 descriptor count handling in YCbCr descriptor allocation/update path.
- **Dependencies**: `VK_KHR_sampler_mirror_clamp_to_edge`, Vulkan 1.1/1.2/1.3 feature semantics, `VK_KHR_maintenance_6`, `samplerYcbcrConversion`.
- **Integration role**: Regression guard for “legal but unusual” sampler usage and promoted-extension behavior.
- **Risks**: Tight version assumptions (e.g., exactly 1.1 in one test) can hide issues if runtime version differs.
- **Study notes**: Pair with sampler negatives to understand boundary conditions around extension promotion and conversion compatibility.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/secondary_command_buffer.cpp`
- **Purpose**: Negative coverage for secondary command buffer misuse across submission, inheritance, render-pass scope, dynamic rendering, nested command buffers, and custom resolve flows.
- **Important symbols/config**: `NegativeSecondaryCommandBuffer`; heavy use of `VkCommandBufferInheritanceInfo`/`...RenderingInfo`; `vkCmdExecuteCommands` VUID matrix; nested CB feature tests (`VK_EXT_nested_command_buffer`); custom resolve (`VK_EXT_custom_resolve`); descriptor heap inheritance checks.
- **Dependencies**: Core command buffer lifecycle rules plus many optional extensions (`dynamicRendering`, `customResolve`, `descriptorHeap`, `synchronization2`), render pass/pipeline helpers.
- **Integration role**: Exercises validator’s command buffer state machine and cross-buffer compatibility logic (record-time + execute-time + submit-time).
- **Risks**: Complex state sequencing makes tests sensitive to small framework/API behavior changes; multi-extension permutations may under-run on limited devices.
- **Study notes**: Read in stages: (1) basic secondary misuse, (2) render pass inheritance/contents, (3) dynamic rendering + custom resolve/nesting. Excerpt appears partial, so additional cases may exist below.

