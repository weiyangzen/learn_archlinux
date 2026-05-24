# Research: sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/vertex_attribute_fetch_oob.cpp

Source group: `group-022036-e438be887ab8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/trace_ray.cpp`

**Purpose**  
Registers GPU-assisted validation handling for ray tracing/ray query instrumentation errors, and updates per-acceleration-structure GPU state via a small compute pipeline after AS builds.

**Important symbols/configuration**  
- `RegisterTraceRayValidation(...)` gates on `gpuav.gpuav_settings.shader_instrumentation.trace_ray`.  
- Error logger filters on `GetErrorGroup(error_record) == kErrorGroup_TraceRay`.  
- Large `switch` maps `kErrorSubCode_*` values to human-readable messages + precise Vulkan VUIDs (OpTraceRayKHR, OpRayQueryInitializeKHR, OpHitObjectTraceRayEXT, OpReportIntersectionKHR).  
- TLAS-not-built handling decodes descriptor indexing payload (`kInst_DescriptorIndexing_SetShift/IndexMask`) and resolves `(set,binding,index)` and AS handle from tracked descriptor state.  
- `AccelerationStructureGpuStateUpdateShader` wraps embedded offline SPIR-V (`setup_acceleration_structure_gpu_state_update_comp`).  
- `UpdateAccelerationStructureGpuState(...)` sets push constants (`gpu_state_ptr`, valid bit, build mode, AS type), dispatches `1x1x1`, and uses pre/post buffer memory barriers for shader read/write ordering.

**Dependencies**  
- Generated SPIR-V helpers (`string_SpvOpcode`, `string_SpvRayFlagsMask`, error header offsets/subcodes).  
- GPUAV core/state (`Validator`, `CommandBufferSubState`, shared resource cache, `valpipe::ComputePipeline`).  
- Descriptor state tracking (`DescriptorSetBindings`, `AccelerationStructureBinding`).  
- Vulkan command wrappers (`DispatchCmdBindPipeline`, `DispatchCmdPipelineBarrier`, `DispatchCmdDispatch`).

**Integration role**  
- Hooks into `cb.on_instrumentation_error_logger_register_functions` so GPU shader-side error records become API-facing validation messages.  
- Maintains GPU-side AS metadata consumed by instrumentation shaders, synchronized against all shader stages (plus ray tracing stage when enabled).

**Risks / caveats**  
- Float extraction via pointer reinterpret casts (`*(float*)...`) relies on layout/alignment assumptions (comment notes `std::bit_cast` unavailable pre-C++20).  
- TLAS-not-built diagnostics are skipped when descriptor-set tracking is unavailable (e.g., descriptor-buffer path), potentially dropping useful messages.  
- Correctness depends on strict consistency between shader-emitted record layout and host-side decode constants.

**Study notes**  
- Central place for runtime VUID coverage of ray-tracing operand validity.  
- Good file to trace end-to-end flow: shader instrumentation record -> host decode -> VUID emission -> optional descriptor/AS state enrichment.

---

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/vertex_attribute_fetch_oob.cpp`

**Purpose**  
Implements GPUAV checks for indexed-draw vertex/instance attribute fetch out-of-bounds by computing per-draw fetch limits and wiring them into instrumentation descriptors and error logging.

**Important symbols/configuration**  
- `VertexAttributeFetchLimit` stores limiting bound (`max_vertex_attributes_count`) plus binding/attribute context and optional instance divisor.  
- `GetVertexAttributeFetchLimits(...)`:
  - Reads active graphics pipeline state (or dynamic vertex input state via `CB_DYNAMIC_STATE_VERTEX_INPUT_EXT`).
  - Collects actually used vertex shader input locations from SPIR-V entry-point interface.
  - Computes fetchable attribute counts per binding/attribute from `effective_size`, `offset`, `stride`, format size, and divisor semantics.
  - Produces separate minima for `VK_VERTEX_INPUT_RATE_VERTEX` and `..._INSTANCE`.
- `RegisterVertexAttributeFetchOobValidation(...)` gates on `gpuav.gpuav_settings.shader_instrumentation.vertex_attribute_fetch_oob`.  
- Error logger accepts only `kErrorGroup_InstIndexedDraw` subcodes:
  - `kErrorSubCode_IndexedDraw_OOBVertexIndex`
  - `kErrorSubCode_IndexedDraw_OOBInstanceIndex`
- Maps draw command to matching VUID `*-02721` variant and emits detailed diagnostics (vertex binding info, attribute description, index buffer info).  
- Common descriptor update hook writes a 4x`uint32_t` host-coherent buffer (`[has_vertex,count_vertex,has_instance,count_instance]`) at `glsl::kBindingInstVertexAttributeFetchLimits`; non-indexed draws are pointed to `VertexAttributeFetchOff` bypass resource.

**Dependencies**  
- GPUAV state/resource systems (`Validator`, `CommandBufferSubState`, `gpu_resources_manager`, shared cache).  
- State tracker types (`LastBound`, `Pipeline`, `VertexBufferBinding`, `IndexBufferBinding`, shader entry-point metadata).  
- Utility helpers (`GetVertexInputFormatSize`, `IndexTypeByteSize`, Vulkan enum stringifiers).

**Integration role**  
- Bridges CPU-known draw/buffer layout constraints into shader instrumentation through a per-draw descriptor buffer.  
- Couples GPU-detected offending index back to concrete Vulkan state for actionable validation output.

**Risks / caveats**  
- Uses `uint32_t` for exported limits; very large `VkDeviceSize` counts are truncated.  
- If vertex buffers are missing/invalid, logic may skip entries and rely on prior validation state.  
- Shared `error_info` handoff across lambdas depends on registration/update timing discipline per draw.  
- Assertions assume indexed path has computed limits and bound index buffer; release builds won’t enforce.

**Study notes**  
- Key implementation pattern: precompute compact limits on CPU, feed shader instrumentation minimally, then reconstruct rich diagnostics on CPU when shader reports OOB.  
- Instance-divisor handling is explicitly surfaced, including alternate interpreted index in the message.

