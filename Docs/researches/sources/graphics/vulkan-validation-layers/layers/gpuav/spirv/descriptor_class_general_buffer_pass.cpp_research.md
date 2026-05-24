# Research: sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/descriptor_class_general_buffer_pass.cpp

Source group: `group-022042-d567198b221c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/CMakeLists.txt`
- **Purpose:** Defines static library `gpu_av_spirv` and wires all SPIR-V pass/framework sources plus generated artifacts.
- **Important symbols/config:** `gpu_av_spirv`; `VVL_ENABLE_TRACY`; compiler-specific warning suppressions; MinGW workaround; generated `gpuav_offline_spirv.{h,cpp}`.
- **Dependencies:** `SPIRV-Headers::SPIRV-Headers`, `VkLayer_utils`, optional `TracyClient`, Python3 interpreter, `scripts/generate_spirv.py`.
- **Integration role:** Build-time hub for GPU-AV SPIR-V instrumentation; ensures shader-source changes regenerate embedded offline SPIR-V payloads.
- **Risks:** Heavy reliance on generated files and correct `VVL_SOURCE_DIR/API_TYPE`; warning suppressions may hide real issues; MinGW-specific fragility noted in comments.
- **Study notes:** Track `vvl_gpu_av_shaders_spirv` custom target and `add_dependencies(gpu_av_spirv ...)` when debugging stale generated code.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/README.md`
- **Purpose:** Documents common 3-step pass workflow.
- **Important symbols/config:** `Run`, `Pass::InjectFunctionCheck`, `Pass::InjectConditionalFunctionCheck`, `Pass::CreateFunctionCall`.
- **Dependencies:** Assumes shared `Pass` infrastructure for CFG splitting/ID fixups.
- **Integration role:** Conceptual contract followed by most passes in this directory.
- **Risks:** If a pass deviates from this lifecycle, CFG correctness and argument plumbing can break.
- **Study notes:** Use as baseline when reading any `RequiresInstrumentation` + `CreateFunctionCall` pair.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/buffer_device_address_pass.cpp`
- **Purpose:** Instruments PhysicalStorageBuffer pointer accesses (load/store/atomics) with range/alignment checks.
- **Important symbols/config:** `kOfflineModule`; link functions `inst_buffer_device_address_range` and `_align`; `InstructionMeta`; safe vs unsafe mode paths; `block_struct_range_map_` optimization.
- **Dependencies:** `Pass`, `Module`, `TypeManager`, SPIR-V ops, generated offline SPIR-V, `gpuav_error_header` payload bit fields.
- **Integration role:** Sets `module_.use_bda_` and `module_.need_log_error_`; injects calls (conditional in safe mode) so later `LogErrorPass` can report violations.
- **Risks:** Unsafe-mode struct range coalescing may miss edge patterns if static analysis fails; loop-header injection is skipped; relies on valid `Aligned` memory operand interpretation.
- **Study notes:** Compare behavior differences for `safe_mode` and inspect `FindOffsetInStruct` callsites for optimization correctness.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/buffer_device_address_pass.h`
- **Purpose:** Declares BDA instrumentation pass API and metadata/state.
- **Important symbols/config:** `InstructionMeta` (pointer, alignment, access size, struct flag), `Range`, `function_range_id_`, `function_align_id_`.
- **Dependencies:** `Pass`, `Function`, `Instruction`, `vvl` containers.
- **Integration role:** Encapsulates per-block dedup/range-merge data for cpp implementation.
- **Risks:** Range tracking keyed by struct id can be sensitive to mixed access patterns.
- **Study notes:** Header comments clearly describe optimization intent; read with cpp pre-pass loop.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/cooperative_matrix.h`
- **Purpose:** Represents cooperative matrix access metadata used by passes.
- **Important symbols/config:** `CooperativeMatrixAccess` fields (`rows`, `columns`, `stride_id/value`, `is_row_major`, `is_load`) and `Size()` calculation.
- **Dependencies:** `Type` forward declaration.
- **Integration role:** Shared struct for passes needing robust bounds for `OpCooperativeMatrix*KHR`.
- **Risks:** `Size()` returns 0 for dynamic stride, forcing conservative handling.
- **Study notes:** Useful when tracing `DescriptorClassGeneralBufferPass` coop-mat path.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/debug_descriptor_pass.cpp`
- **Purpose:** Early scaffold for `NonSemantic.DebugDescriptor` instrumentation.
- **Important symbols/config:** Extension import detection (`"NonSemantic.DebugDescriptor"`), placeholder encodings/constants, `binding_slot_`.
- **Dependencies:** `Module`, `Pass`, SPIR-V `OpExtInst` parsing.
- **Integration role:** Currently only detects target instructions and increments instrumentation count; function call body is stubbed.
- **Risks:** Feature appears incomplete (`CreateFunctionCall`/`Validate` effectively no-op), so expected debug-descriptor behavior is not implemented here yet.
- **Study notes:** Treat as WIP; verify downstream code doesn’t assume real payload writes from this pass.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/debug_descriptor_pass.h`
- **Purpose:** Declares debug-descriptor pass structure.
- **Important symbols/config:** `InstructionMeta {target_instruction, dump_all}`, `binding_slot_`, `ext_import_id_`.
- **Dependencies:** `Pass` base.
- **Integration role:** Provides API shape for future implementation.
- **Risks:** Comment typo (`DebugDebug`) and stub methods hint unfinished status.
- **Study notes:** Check future commits for actual descriptor dump function linking.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/debug_printf_pass.cpp`
- **Purpose:** Instruments `NonSemantic.DebugPrintf` calls, validates format strings, and emits buffer-write helper functions.
- **Important symbols/config:** `GetLinkFunctionId(argument_count)` map; `CreateFunctionParams` type lowering/packing rules; `CreateDescriptorSet`; `CreateBufferWriteFunction`; non-semantic stripping path.
- **Dependencies:** SPIR-V grammar helper, `gpuav_error_header`, device feature flags (`shaderInt64`), module type/constant/variable builders.
- **Integration role:** Converts printf extinsts to internal function calls, creates SSBO output protocol, optionally removes non-semantic instructions for unsupported environments.
- **Risks:** Complex formatting parser/typing path; many warning/error branches; hack around dangling `block.function_` after function-list growth indicates lifecycle fragility.
- **Study notes:** Key for debugging shader-side logs; verify argument expansion and bitmask semantics (double/signed8/signed16) match host-side decoder.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/debug_printf_pass.h`
- **Purpose:** Declares debug printf instrumentation pass and helper metadata.
- **Important symbols/config:** `ParamMeta` masks and expanded count; `function_id_map_`; external sink `internal_only_debug_printf_`.
- **Dependencies:** `Pass`, `interface.h` (`InternalOnlyDebugPrintf`).
- **Integration role:** Defines API boundary for printf conversion and buffer function generation.
- **Risks:** `function_id_map_` keyed by parameter count requires strict deterministic packing logic.
- **Study notes:** Read alongside cpp `CreateFunctionParams` to understand host-decoding contract.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/descriptor_class_general_buffer_pass.cpp`
- **Purpose:** Adds OOB checks for non-bindless uniform/storage buffers (and coop-mat buffer accesses).
- **Important symbols/config:** Offline functions `inst_descriptor_class_general_buffer` and `_coop_mat`; robustness feature gates (`robustBufferAccess`, `cooperativeMatrixRobustBufferAccess`); unsafe-mode highest-offset dedup.
- **Dependencies:** `module_.interface_.instrumentation_dsl` LUT, `TypeManager`, access-chain walking, coop-matrix helper.
- **Integration role:** Emits descriptor set/index/offset/binding-layout-aware checks and marks `need_log_error_`.
- **Risks:** Offset analysis may return 0 (unknown) causing less dedup; descriptor set limit hard-clamped by `kDebugInputBindlessMaxDescSets`.
- **Study notes:** Performance-sensitive: warns when instrumentation count > 75; unsafe mode intentionally trades precision for speed.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/descriptor_class_general_buffer_pass.h`
- **Purpose:** Declares general-buffer descriptor pass state and metadata.
- **Important symbols/config:** `InstructionMeta` includes descriptor ids, access-chain list, computed `access_offset`, `CooperativeMatrixAccess`.
- **Dependencies:** `Pass` and coop-matrix type.
- **Integration role:** Stores analysis results needed for injection and block-level dedup.
- **Risks:** Metadata coupling to access-chain conventions can break on exotic SPIR-V forms.
- **Study notes:** Comments describe `front/back` access-chain semantics clearly; useful for parser debugging.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/descriptor_class_texel_buffer_pass.cpp`
- **Purpose:** Instruments texel-buffer image fetch/read/write operations for OOB checks.
- **Important symbols/config:** Offline function `inst_descriptor_class_texel_buffer`; supports `OpImageFetch/Write/Read`; descriptor index extraction from variable/access-chain; TODO for image operands offsets.
- **Dependencies:** Module descriptor-layout LUT, SPIR-V image opcode helpers.
- **Integration role:** Injects descriptor bounds calls for `DimBuffer` images and marks `need_log_error_`.
- **Risks:** Explicitly skips depth/arrayed/ms and complex image operands; unsupported paths silently uninstrumented.
- **Study notes:** Similar structure to general-buffer pass but image-centric; compare `RequiresInstrumentation` logic.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/descriptor_class_texel_buffer_pass.h`
- **Purpose:** Declares texel-buffer pass interface/metadata.
- **Important symbols/config:** `InstructionMeta` tracks image/load/access-chain/variable and descriptor set/binding/index.
- **Dependencies:** `Pass`.
- **Integration role:** Carries resolved descriptor context into function-call injection.
- **Risks:** Minimal metadata for complex image modes (consistent with current cpp TODO limitations).
- **Study notes:** Good entry point before diving into image operand handling gaps.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/descriptor_indexing_oob_pass.cpp`
- **Purpose:** Instruments descriptor indexing validity (OOB/uninitialized) across buffer/image/sampler access patterns.
- **Important symbols/config:** Offline functions for non-bindless, bindless, and bindless combined image-sampler; `copy_object_map_` workaround for `OpSampledImage` block rule; safe-mode conditional CFG injection.
- **Dependencies:** Descriptor layout LUT, hash utilities, duplicate trackers, push-constant alias handling, SPIR-V image/buffer opcode analysis.
- **Integration role:** Central descriptor-index guard pass; emits bool checks and may combine image/sampler validity via `OpLogicalAnd`.
- **Risks:** High complexity and many opcode-specific branches; comments acknowledge workaround and TODO cleanup; behavior differs significantly safe vs unsafe.
- **Study notes:** Critical pass to study with CFG helpers (`InjectFunctionPre/Post`) and duplicate suppression logic.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/descriptor_indexing_oob_pass.h`
- **Purpose:** Declares descriptor-indexing OOB pass state.
- **Important symbols/config:** `InstructionMeta` includes optional sampler mirror fields and `is_combined_image_sampler`; link IDs for 3 function variants.
- **Dependencies:** `Pass`, `vvl` hash/set maps.
- **Integration role:** Maintains per-block/per-id dedup and copy-object bookkeeping across instrumentation.
- **Risks:** Duplicate tracking keyed by IDs can be sensitive to aliasing transforms.
- **Study notes:** Header comments clarify non-bindless dedup intent.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/function_basic_block.cpp`
- **Purpose:** Implements mutable SPIR-V function/basic-block containers and instruction insertion utilities.
- **Important symbols/config:** `BasicBlock::CreateInstruction`, injectable range helpers, `Function::InsertNewBlock`, `ReplaceAllUsesWith`, function-level `inst_map_`.
- **Dependencies:** `Module` id allocator, SPIR-V opcode enums, instruction type from state tracker.
- **Integration role:** Core editing substrate used by all passes for safe in-place instruction/block mutation.
- **Risks:** Iterator/index correctness is critical; replacing uses assumes non-`OpVariable`; insertion strategy depends on stable block/function ownership.
- **Study notes:** Understand this file before debugging pass-side CFG corruption.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/function_basic_block.h`
- **Purpose:** Declares in-memory IR containers (`Function`, `BasicBlock`) for instrumentation.
- **Important symbols/config:** `InstructionList` (vector), `BasicBlockList` (list), `function_` backpointer, merge/branch metadata, `called_from_target_`.
- **Dependencies:** `spirv::Instruction`, `vvl` containers.
- **Integration role:** Defines data model balancing locality (instructions) and CFG mutability (block list).
- **Risks:** Manual metadata upkeep for loop/selection/branch targets can drift after edits if not maintained.
- **Study notes:** Comments explain why vector/list split was chosen; useful performance/context rationale.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/interface.h`
- **Purpose:** Defines boundary structs between runtime GPU-AV state and SPIR-V instrumentation library.
- **Important symbols/config:** `BindingLayout`, `InstrumentationDescriptorSetLayouts`, `InstrumentationInterface`, `DeviceSettings`, `InternalOnlyDebugPrintf`.
- **Dependencies:** Vulkan core types, descriptor mode enum, `Location`.
- **Integration role:** Input contract for module creation/instrumentation decisions and output-buffer conventions.
- **Risks:** Incorrect population of descriptor LUT or device settings directly skews instrumentation correctness/perf.
- **Study notes:** This is the best high-level place to map runtime config -> pass behavior.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/link.h`
- **Purpose:** Defines offline-linking metadata structures and link flags.
- **Important symbols/config:** `LinkFlags` (`ZeroInitializeUintPrivateVariables`, `UseErrorPayloadVariable`, `SharedMemoryDataRace`), `OfflineModule`, `OfflineFunction`, `LinkInfo`.
- **Dependencies:** None beyond STL and integer types.
- **Integration role:** Enables passes to reference precompiled instrumentation shaders and request link-time rewrites.
- **Risks:** Flag semantics are subtle; wrong flag usage can miswire private/shared variables.
- **Study notes:** Read before `Module::LinkFunctions` to understand offline SPIR-V import pipeline.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/log_error_pass.cpp`
- **Purpose:** Injects final error-report function calls near shader exits and initializes shared error payload state.
- **Important symbols/config:** Offline function `inst_log_error`; `ClearErrorPayloadVariable`; exit detection (`OpReturn`, `OpReturnValue`, `OpEmitMeshTasksEXT`).
- **Dependencies:** `Module`, `TypeManager`, generated offline SPIR-V.
- **Integration role:** Terminal reporting stage gated by `module_.need_log_error_` usage in earlier passes.
- **Risks:** Exit detection is heuristic (comment acknowledges kill/terminate complexity); entrypoint assumptions may miss multi-entry interactions.
- **Study notes:** Key to understand end-to-end error path from check failure to output logging.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/log_error_pass.h`
- **Purpose:** Declares log-error pass API and internal state.
- **Important symbols/config:** `error_payload_variable_clear_`, `link_function_id_`, helper methods for payload clear and exit-call insertion.
- **Dependencies:** `Pass`.
- **Integration role:** Encapsulates final reporting pass.
- **Risks:** Depends on correct creation/reuse of payload variable across linked modules.
- **Study notes:** Pair with cpp to track payload struct schema.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/mesh_shading_pass.cpp`
- **Purpose:** Instruments mesh/task-shader-specific constraints (`OpSetMeshOutputsEXT`, task payload usage checks).
- **Important symbols/config:** Offline functions `inst_set_mesh_output` and `inst_task_payload_always`; stage gate `VK_SHADER_STAGE_MESH_BIT_EXT`; `guard_all_task_payloads_`.
- **Dependencies:** Execution modes (`OutputVertices`, `OutputPrimitivesEXT`), task payload variable discovery in `TypeManager`, common pass CFG injection.
- **Integration role:** Specialized validation pass integrated into same safe/unsafe conditional injection pipeline.
- **Risks:** Loop-header injection skipped; task-payload guard behavior depends on `has_task_shader` and may over-instrument intentionally.
- **Study notes:** Useful for mesh pipeline edge-case diagnostics (especially missing task shader scenarios).

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/mesh_shading_pass.h`
- **Purpose:** Declares mesh shading pass metadata and link IDs.
- **Important symbols/config:** `FunctionNames` enum, output mode ids, `guard_all_task_payloads_`.
- **Dependencies:** `Pass`.
- **Integration role:** Holds function-selection and per-module state for mesh instrumentation.
- **Risks:** Assumes only two linked helper functions; extension growth would require enum/state updates.
- **Study notes:** Clear map between enum values and offline function table order.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/module.cpp`
- **Purpose:** Core parser/mutator/serializer for SPIR-V module plus offline function linking and post-processing.
- **Important symbols/config:** Constructor parses full module sections; entrypoint targeting; spec-constant freeze/fold; function call graph reachability (`called_from_target_`); `LinkFunctions`; `PostProcess`.
- **Dependencies:** `TypeManager`, `Function/BasicBlock` containers, grammar helpers, shader constants, logging/reporting, device features.
- **Integration role:** Central “brain” used by all passes; owns IDs, sections, link imports, and final binary emission.
- **Risks:** Very high complexity; many compatibility hacks (SPIR-V 1.0 adjustments, built-in dedup, linkage stripping); subtle ID remapping bugs would be catastrophic.
- **Study notes:** Most critical file for architectural understanding. Focus on: parse layout, ID mapping in `LinkFunctions`, and `PostProcess` capability/memory-model adjustments.

## FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/module.h`
- **Purpose:** Declares `Module` state and APIs for parsing, mutation, linking, and output.
- **Important symbols/config:** Sectioned instruction lists mirroring SPIR-V logical layout; `TakeNextId`; `link_infos_`; runtime config handles (`settings_`, `interface_`, `enabled_features_`); error payload/shared shadow ids.
- **Dependencies:** `link.h`, `interface.h`, `function_basic_block.h`, `type_manager.h`.
- **Integration role:** Top-level context shared by passes and type system.
- **Risks:** Public mutable members demand disciplined pass usage; invariants mostly enforced by convention.
- **Study notes:** Read with `module.cpp` and `pass.h` to understand lifecycle: parse -> pass instrumentation -> link -> post-process -> serialize.

