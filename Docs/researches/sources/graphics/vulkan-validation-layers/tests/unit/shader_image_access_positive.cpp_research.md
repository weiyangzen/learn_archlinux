# Research: sources/graphics/vulkan-validation-layers/tests/unit/shader_image_access_positive.cpp

Source group: `group-022153-8c63661ea7af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/vulkan-validation-layers/tests/unit/shader_image_access.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/shader_image_access.cpp)
- **Purpose:** Negative coverage for runtime shader image-access validation; intentionally binds incompatible image/sampler/view formats/types/usages and checks expected VUID hits at draw/dispatch.
- **Important symbols/configuration:** `NegativeShaderImageAccess` fixture; repeated `m_errorMonitor->SetDesiredError(...)`; mixed GLSL + SPIR-V ASM shaders; helper objects `CreatePipelineHelper`, `CreateComputePipelineHelper`, `OneOffDescriptorSet`, `vkt::Image/View/Sampler/Buffer`.
- **Key validation themes:** format/component-type mismatch (`...format-07753`), multisample vs non-multisample mismatch (`...samples-08725/08726`), invalid unnormalized coordinates usage (`...08611`), view type mismatch (`...viewType-07752`), feature-bit mismatch for linear filtering (`...magFilter-04553`).
- **Dependencies:** test framework (`layer_validation_tests.h`, `pipeline_helper.h`), Vulkan-Hpp command wrappers (`vk::Cmd*`), optional device-profile-layer hooks (`LoadDeviceProfileLayer` + function pointers) for synthetic format capability changes.
- **Integration role:** Exercises the image-access tracking path through function calls, aliased bindings, array indexing, and descriptor-set aliasing; helps prevent regressions in runtime SPIR-V use-def and descriptor interpretation.
- **Risks/fragility:** Reliance on specific VUID strings and shader compiler behavior; some tests are `DISABLED_...` indicating known analysis gaps (notably function descriptor indexing through calls).
- **Study notes:** Compare with positive counterpart to see exactly which accesses are considered “statically used” vs ignored; aliasing tests around set/binding reuse are especially valuable for understanding validator binding-resolution logic.

## [sources/graphics/vulkan-validation-layers/tests/unit/shader_image_access_positive.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/shader_image_access_positive.cpp)
- **Purpose:** Positive coverage ensuring valid image-access patterns do **not** trigger errors, especially across function-parameter propagation and non-accessed descriptors.
- **Important symbols/configuration:** `PositiveShaderImageAccess`; tests like `FunctionParameterToVariable`, `FunctionParameterToLoad`, `CopyObjectFromLoad`, `AliasImageBinding`; explicit SPIR-V ASM for dataflow corner cases (`OpLoad`, `OpFunctionParameter`, `OpCopyObject`, `OpSampledImage`, `OpUndef`).
- **Key acceptance themes:** correct tracking through call chains; allowing unused incompatible descriptors; valid descriptor aliasing when only compatible path is accessed; successful function-based descriptor indexing when index is in-range and concrete.
- **Dependencies:** same helper framework as negative file; device profile layer used again to simulate format feature toggles and verify “never accessed sampler” is ignored.
- **Integration role:** Guards against false positives in image-access validation and complements negative tests by defining acceptable behavior boundaries.
- **Risks/fragility:** Compiler/optimizer differences can change static-use visibility; disabled tests mark spec/implementation uncertainty (`DISABLED_ExtraUnusedInvalidDescriptor`).
- **Study notes:** Pair each positive with a near-matching negative test to infer validator’s static-use rules and access provenance model.

## [sources/graphics/vulkan-validation-layers/tests/unit/shader_interface.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/shader_interface.cpp)
- **Purpose:** Large negative suite for shader stage interface validation (mostly VS↔FS, plus mesh, dynamic rendering, shader object, input attachments, fragment outputs, and SPIR-V structural rules).
- **Important symbols/configuration:** `NegativeShaderInterface`; many `CreatePipelineHelper::OneshotTest(...)` checks; explicit feature/extension gates (`maintenance4/5`, mesh shader, dynamic rendering/local read, shader object, long vectors, float64, dual source blend).
- **Key validation themes:** location/component/type mismatches (`...07754`, `...08743`), interface component-limit overflow (`...06272`), alpha-to-coverage output requirements (`...08891`), missing input-attachment decoration (`...09558`, `...09644`), output-not-written/not-consumed warnings, fragment output type mismatch warnings, mesh per-primitive decoration mismatch (`...08746`), static SPIR-V invalidity.
- **Dependencies:** core test framework + `shader_object_helper.h`, `render_pass_helper.h`, `shader_helper.h`; heavy use of render pass and dynamic rendering setup variants.
- **Integration role:** Regression net for shader-linking and pipeline/static analysis paths across legacy render pass and modern dynamic rendering/shader object flows.
- **Risks/fragility:** Broad dependence on backend compiler lowering and warning ordering; several `DISABLED_...` tests document unresolved spec/implementation issues and known deep matching limitations.
- **Study notes:** This file effectively documents current validator policy edges; VUID mapping here is a practical index for interface-related failures.

## [sources/graphics/vulkan-validation-layers/tests/unit/shader_interface_positive.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/shader_interface_positive.cpp)
- **Purpose:** Positive companion to interface negatives; verifies legal interface matching, layout relaxations, attachment semantics, and extension-enabled behaviors pass cleanly.
- **Important symbols/configuration:** `PositiveShaderInterface`; success-oriented calls (`ExpectSuccess`, no desired error) over component packing, struct/block matching, multidimensional arrays, tess/geom/mesh handoff, input-attachment indexing patterns, dynamic-rendering attachment remap.
- **Key acceptance themes:** valid location/component packing, relaxed matching under maintenance4, relaxed/scalar/std430 block layout extension acceptance, legal “extra producer output” cases, valid alpha-to-coverage declarations, valid dynamic rendering local-read remap behavior.
- **Dependencies:** same framework plus `descriptor_helper.h` and render pass helpers; explicit feature gates for each modern path.
- **Integration role:** Prevents over-validation and false positives; codifies allowed flexibility in shader interface/linkage rules.
- **Risks/fragility:** Some historically ambiguous/spec-evolving areas remain disabled; behavior depends on enabled features/extensions being correctly negotiated.
- **Study notes:** Best read alongside negative file as an allowlist; tests around input attachments and dynamic rendering are especially useful for understanding post-1.2 behavior changes.

