# Research: sources/graphics/vulkan-validation-layers/tests/unit/memory_positive.cpp

Source group: `group-022141-f5671062ef34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/memory.cpp`

- **Purpose:** Large negative-test suite for Vulkan memory validation. It intentionally issues invalid API usage and asserts specific VUIDs are reported.
- **Important symbols/configuration:** `NegativeMemory : VkLayerTest`, `m_errorMonitor->SetDesiredError(...)`, `SetAllowedFailureMsg(...)`, `RETURN_IF_SKIP(Init())`, many `AddRequiredExtensions(...)` / `AddRequiredFeature(...)`, `SetTargetApiVersion(...)`.
- **Coverage areas:**  
  - `VK_EXT_memory_decompression` (direct + indirect count paths, alignment/range/stride/count/method/feature checks).  
  - Memory mapping (`vkMapMemory`, `vkMapMemory2KHR`, flush/invalidate, non-coherent atom-size alignment rules).  
  - Placed mapping (`VK_EXT_map_memory_placed`, guarded by `#ifndef VK_USE_PLATFORM_WIN32_KHR`, uses `mmap`).  
  - Memory binding correctness (rebind, destroyed objects, no-bound-memory usage, sparse/disjoint/multiplane, `Bind*Memory2KHR` arrays).  
  - Dedicated allocation and dedicated aliasing behavior (`KHR` + `NV` paths).  
  - Buffer device address (`EXT`/`KHR`, capture-replay, disabled-feature cases).  
  - Allocation constraints (type index, heap size, allocation count, coherent AMD flags, pNext chain conflicts, memory priority, device-group binding info, maintenance4/6-related checks).
- **Dependencies:** Test framework wrappers (`vkt::Buffer`, `vkt::Image`, `vkt::DeviceMemory`, `VkLayerTest`), Vulkan utility initializers (`vku::InitStructHelper`), command wrapper namespace `vk::`.
- **Integration role:** Primary regression net for memory-related validation layer logic; ties concrete invalid usage to expected spec VUIDs.
- **Risks:**  
  - Some tests are driver/layout-sensitive and allow alternate failures.  
  - Many capability/property gates lead to frequent skips on unsupported platforms.  
  - A few tests rely on assumptions like identical requirements for similarly created unchecked objects.
- **Study notes:** Read by feature cluster (decompression, mapping, binding, dedicated allocation, device address) and track repeated VUID families to map behavior to spec chapters faster.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/memory_positive.cpp`

- **Purpose:** Positive-path counterpart ensuring valid memory usage does **not** trigger validation errors.
- **Important symbols/configuration:** `PositiveMemory : VkLayerTest`, success assertions (`ASSERT_EQ(VK_SUCCESS, ...)`), queue submission (`SubmitAndWait`) to validate end-to-end command execution.
- **Coverage areas:**  
  - Valid `VK_EXT_memory_decompression` direct and indirect count flows with proper synchronization barriers.  
  - Valid `vkMapMemory2KHR`/`vkUnmapMemory2KHR` behavior.  
  - Valid placed mapping flow (`VK_EXT_map_memory_placed`) including reserve/unmap semantics and address expectations (non-Win32).  
  - Valid `Get*MemoryRequirements2KHR` + `Bind*Memory`/`Bind*Memory2KHR` integration and actual command usage.  
  - Non-coherent mapping/flush/invalidate patterns that previously risked access issues with `VK_WHOLE_SIZE`.  
  - Device-group multi-instance heap mapping, multithreaded bind stress (MockICD only), maintenance6 bind status structs, Vulkan 1.3 device memory requirement APIs, zero-initialize device memory extension.
- **Dependencies:** Same framework stack as negatives (`layer_validation_tests.h`, `vkt::*` wrappers), plus `mmap` for placed mapping and `<thread>` for multithreaded stress.
- **Integration role:** Guards against over-validation regressions by proving accepted usage remains clean across old and new memory APIs.
- **Risks:**  
  - Several tests are platform/driver-conditional (MockICD-only or real-driver-only checks).  
  - Heavy feature/extension prerequisites reduce runnable matrix on limited devices.
- **Study notes:** Pair each positive test with its negative analog in `memory.cpp` to understand the exact boundary between legal and illegal usage.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/mesh.cpp`

- **Purpose:** Negative validation suite for mesh/task shader functionality across `VK_EXT_mesh_shader` and `VK_NV_mesh_shader`.
- **Important symbols/configuration:** `NegativeMesh : MeshTest`, `InitBasicMeshAndTask()`, `CreatePipelineHelper::OneshotTest(...)`, `VkShaderObj` from GLSL and SPIR-V ASM, extensive VUID-targeted `m_errorMonitor` checks.
- **Coverage areas:**  
  - Graphics pipeline creation constraints (cannot mix vertex+mesh stages, required stage presence, invalid dynamic state with mesh pipelines).  
  - Runtime SPIR-V limit violations (workgroup sizes/counts, output vertices/primitives) for EXT and NV paths.  
  - Draw command validation for direct/indirect/indirect-count mesh draws, stride/count/offset bounds, wrong pipeline stage bound.  
  - Feature-disabled behavior (using mesh/task stages or stage flags when corresponding features are off).  
  - Multiview limits for mesh shaders (render pass and dynamic rendering viewMask checks).  
  - Query incompatibilities (transform feedback/primitives generated/pipeline statistics with mesh draws).  
  - Niche checks: conservative rasterization incompatibility, `gl_DrawID` + task shader restrictions, constant `SetMeshOutputsEXT` overflow diagnostics.
- **Dependencies:** `pipeline_helper.h`, `shader_templates.h`, `test_framework.h`, plus common validation framework infrastructure.
- **Integration role:** Ensures mesh-shader validation paths catch both API-state and shader-runtime-spec violations, including vendor-extension variants.
- **Risks:**  
  - Property-driven tests can skip depending on device limits.  
  - SPIR-V assembly tests are brittle if validator diagnostics/VUID mapping shifts.  
  - Overlapping VUIDs in some scenarios can complicate strict expectation maintenance.
- **Study notes:** Keep EXT and NV branches mentally separate; command names/VUID namespaces differ and are both covered in this file.

