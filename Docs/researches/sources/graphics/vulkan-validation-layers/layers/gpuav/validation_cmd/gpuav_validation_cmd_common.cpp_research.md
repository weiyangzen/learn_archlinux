# Research: sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_validation_cmd_common.cpp

Source group: `group-022044-8306dd3c1923`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_copy_buffer_to_image.cpp`
- **Purpose:** Pre-validates `vkCmdCopyBufferToImage*` depth uploads on GPU, specifically float depth formats (`D32_SFLOAT`, `D32_SFLOAT_S8_UINT`) to catch source texels outside `[0,1]`.
- **Key symbols/config:** `CopyBufferToImageValidationShader`, `BufferImageCopy` (CPU/GPU ABI contract with `copy_buffer_to_image.comp`), `validate_buffer_copies` setting, skip when `VK_EXT_depth_range_unrestricted` is enabled.
- **Dependencies:** `Validator`, `CommandBufferSubState`, `valpipe::ComputePipeline`, shared `ValidationCommandsGpuavState`, offline SPIR-V blob `validation_cmd_copy_buffer_to_image_comp`.
- **Integration role:** Packs region metadata into a host-coherent staging buffer, binds source+metadata buffers, dispatches compute, then registers an error logger mapping shader subcodes to VUIDs (`07931`, `13022` variants).
- **Risks/notes:** `gpu_regions_count == 0` check is inside the region loop after increment, so it is effectively dead; “no valid regions” early return likely intended after loop. Region extent/stride packing must stay bit-for-bit in sync with shader struct layout.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_copy_buffer_to_image.h`
- **Purpose:** Public declaration for `valcmd::CopyBufferToImage`.
- **Key symbols:** Function signature ties validator, location, cmd-buffer substate, and `VkCopyBufferToImageInfo2`.
- **Integration role:** Entry point used by command interception path; no logic here.
- **Risks/notes:** Minimal; header must stay aligned with cpp signature.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_copy_memory_indirect.cpp`
- **Purpose:** GPU pre-validation for `vkCmdCopyMemoryIndirectKHR` and `vkCmdCopyMemoryToImageIndirectKHR` command streams stored in device-address ranges.
- **Key symbols/config:** `CopyMemoryIndirectValidationShader`, `CopyMemoryIndirectCommon`, `validate_copy_memory_indirect`, `safe_mode` (shader may sanitize bad indirect commands), VUID mapping for address validity/alignment/row-length/image-height.
- **Dependencies:** Dispatch wrappers, validation pipeline infra, shader error protocol (`kErrorGroup_GpuCopyMemoryIndirect`), physical device limits for dispatch capping.
- **Integration role:** Uploads compact API metadata struct to GPU, dispatches validator, optional `PipelineBarrier2` to make shader rewrites visible before indirect copy stage.
- **Risks/notes:** Casts `VkDeviceSize` fields to `uint32_t` with assumption they won’t exceed 4GB; if assumption breaks, truncation risk. Barrier uses global memory barrier instead of targeted buffer barrier (explicit TODO).

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_copy_memory_indirect.h`
- **Purpose:** Declares indirect-copy validation API and common input struct.
- **Key symbols:** `CopyMemoryIndirectCommon { count, VkStridedDeviceAddressRangeKHR }`.
- **Integration role:** Shared shape for both memory→memory and memory→image indirect command validators.
- **Risks/notes:** Struct is small and stable; must match cpp expectations.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_dispatch.cpp`
- **Purpose:** Validates `vkCmdDispatchIndirect` payload against `maxComputeWorkGroupCount`.
- **Key symbols/config:** `DispatchValidationShader`, push constants (`limit_x/y/z`, indirect dword offset), `validate_indirect_dispatches_buffers`.
- **Dependencies:** Common binding helper, compute validation pipeline, GPU error record decoding.
- **Integration role:** One compute dispatch reads indirect command and logs VUID `00417/00418/00419` violations.
- **Risks/notes:** In Z-limit error message, reported limit uses `maxComputeWorkGroupCount[0]` instead of `[2]` (likely reporting bug only).

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_dispatch.h`
- **Purpose:** Declaration for indirect-dispatch validator.
- **Key symbols:** `DispatchIndirect(...)` with `LastBound` context.
- **Integration role:** Command-level hook surface.
- **Risks/notes:** None beyond API drift risk.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_draw.cpp`
- **Purpose:** Large command-validation module for indirect draw paths: `firstInstance`, draw count buffer checks, mesh indirect limits, and indexed indirect index-buffer OOB checks.
- **Key symbols/config:** `SharedDrawValidationResources` (dummy buffer), deferred `ValidationCmdCbState` queue + `FlushValidationCmds`, shader structs (`FirstInstanceValidationShader`, `CountBufferValidationShader`, `MeshValidationShader`, `DrawIndexedIndirectIndexBufferShader`, `SetupDrawCountDispatchIndirectShader`), settings gates (`validate_indirect_draws_buffers`, `validate_index_buffers`), robustness feature gates.
- **Dependencies:** `LastBound`, pipeline/feature state, GPU resource manager, state trackers, offline SPIR-V shaders, error subcode protocol.
- **Integration role:** Queues per-render-pass compute validation commands, then executes with restored compute pipeline state; attaches per-command error loggers with context-specific VUID selection.
- **Risks/notes:** Heavy synchronization and multiple barriers; correctness depends on stage/access masks and deferred execution ordering. Many CPU/GLSL layout contracts. Several early-return feature checks intentionally suppress validation (robustness, secondary CBs), creating known coverage gaps.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_draw.h`
- **Purpose:** Public interface for draw-related GPU-AV validation commands.
- **Key symbols:** `FlushValidationCmds`, templated/specialized `FirstInstance`, `FirstInstanceValidationVuidSelector`, `CountBuffer`, `DrawMeshIndirect`, `DrawIndexedIndirectIndexBuffer`.
- **Integration role:** Defines modular entry points used by command interceptors.
- **Risks/notes:** `vuid` lifetime note is important: callers must pass static strings.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_ray_tracing.cpp`
- **Purpose:** GPU-side validation for ray tracing commands: indirect trace rays, TLAS build reference validity/overlap checks, BLAS geometry/index/AABB/transform consistency and update-time invariants.
- **Key symbols/config:** `TraceRaysValidationShader`, `BuildAccelerationStructuresValidationShader`, `BLASValidationShader`, `MemcmpShader`, helper `DummyBLAS`, settings `validate_indirect_trace_rays_buffers` and `validate_acceleration_structures_builds`, optional consistency mode `ray_tracing_buffers_consistency`.
- **Dependencies:** RT helpers (`rt::GetGeometry`), AS state trackers, device-address→buffer lookup, string-format helpers, profiling macros, pre-submission callback mechanism for runtime snapshots.
- **Integration role:** Mixes immediate validation dispatches with submission-time data capture (`on_pre_cb_submission_functions`) to validate dynamic AS address tables and memory overlap cases that need execution-time truth.
- **Risks/notes:** Very complex lifetime/sync path (host-written buffers, device-local copies, barriers, address snapshots). Multiple `assert(false)` paths imply defensive assumptions; failures here likely signal internal layer bugs. Requires strict ABI sync with shader push-data/error payload formats.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_ray_tracing.h`
- **Purpose:** Declarations for ray tracing validation entry points.
- **Key symbols:** `TraceRaysIndirect`, `TLAS`, `BLAS`.
- **Integration role:** Surface for GPU-AV command hooks on RT commands.
- **Risks/notes:** Must stay signature-compatible with cpp and caller sites.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_validation_cmd_common.cpp`
- **Purpose:** Shared infrastructure for binding validation resources: error-logging descriptor set, dynamic offsets (command/error indices), push constants, and per-command descriptor updates.
- **Key symbols/config:** `internal::BindErrorLoggingDescSet`, `BindShaderResourcesHelper`, `BindShaderPushConstantsHelper`, `ValidationCommandsGpuavState`, `ValidationCommandsCbState`, descriptor bindings `kBindingDiag*`.
- **Dependencies:** `Validator`, `CommandBufferSubState`, descriptor-set manager, global indices buffer/alignment, shader constants namespaces.
- **Integration role:** Central glue used by all validation command modules to standardize how compute validators receive diagnostics buffers and per-command indices.
- **Risks/notes:** Dynamic-offset math depends on `indices_buffer_alignment_` and bounded indices count; misalignment would corrupt attribution. Push constants silently skipped for `<4` bytes (intentional for empty structs).

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/validation_cmd/gpuav_validation_cmd_common.h`
- **Purpose:** Templated front-end for binding shader resources/push constants plus state object declarations used across validation command modules.
- **Key symbols:** `BindShaderResources<T>`, `BindShaderPushConstants<T>`, `ValidationCommandsGpuavState`, `ValidationCommandsCbState`.
- **Dependencies:** `gpuav_validation_pipeline.h`, state trackers, Vulkan descriptor types.
- **Integration role:** Enforces a uniform shader-resource contract (`GetDescriptorWrites`, `push_constants`) for all validation shaders.
- **Risks/notes:** Template assumes each `ShaderResources` has `push_constants` and descriptor writer method; compile-time coupling is strong but intentional for consistency.

