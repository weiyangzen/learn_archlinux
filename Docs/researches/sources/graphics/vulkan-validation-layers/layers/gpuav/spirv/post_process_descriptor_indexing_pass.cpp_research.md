# Research: sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/post_process_descriptor_indexing_pass.cpp

Source group: `group-022043-026c3d787ff5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/pass.cpp`
- Purpose: Implements the shared `Pass` execution wrapper and most low-level SPIR-V instrumentation utilities used by multiple GPU-AV passes.
- Important symbols/configuration: `Pass::Run`, `GetStageInfo`, `FindTypeByteSize`, `GetLastByte`, `FindOffsetInStruct`, `InjectFunctionPre/Post`, `MaxInstrumentationsCountReached`, `ControlFlow`, `FunctionDuplicateTracker`, `DescriptroIndexPushConstantAccess`.
- Dependencies: `Module`, `TypeManager`, `Function/BasicBlock/Instruction` IR helpers, SPIR-V enums/opcodes, cooperative-matrix helpers, offline link metadata.
- Integration role: Central glue layer for all derived passes; computes stage payloads, byte ranges, conversion ops, CFG splitting for safe-mode instrumentation, and deferred function-link requests.
- Risks: Many paths rely on assumptions/assertions (decorations present, constant indices, supported shader stages); iterator recovery is delicate after block mutation; matrix/struct sizing has known TODO-grade edge cases.
- Study notes: This file defines the pass authoring “contract”; understanding `InjectFunctionPre/Post` and access-chain byte math is key to reading every specialized pass.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/pass.h`
- Purpose: Declares the base `Pass` API and reusable helper structs for conditional injection and duplicate suppression.
- Important symbols/configuration: `InjectConditionalData`, `kNullOffline`, abstract methods `Name/Instrument/PrintDebugInfo`, `debug_disable_loops_`, `link_info_`, `DescriptroIndexPushConstantAccess`, `BlockDuplicateTracker`, `FunctionDuplicateTracker`.
- Dependencies: `cooperative_matrix.h`, `function_basic_block.h`, `link.h`, custom containers.
- Integration role: Defines shared mechanics and state expected by all concrete instrumentation passes.
- Risks: Typoed struct name (`Descriptro...`) is now API surface; `debug_disable_loops_` is hardcoded false and may hide experimental behavior if toggled locally.
- Study notes: Read this before any concrete pass to understand what helpers are inherited versus pass-specific logic.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/post_process_descriptor_indexing_pass.cpp`
- Purpose: Injects post-process descriptor-index validation calls around descriptor-backed accesses (buffer/image/cooperative-matrix relevant opcodes).
- Important symbols/configuration: `kOfflineModule`, `kOfflineFunction`, `RequiresInstrumentation`, `CreateFunctionCall`, hash-based dedupe (`Hash32`), `module.use_bda_ = true`.
- Dependencies: `Pass` helpers (`CastToUint32`, decoration lookup, link-function caching), descriptor layout LUT in `module_.interface_.instrumentation_dsl`.
- Integration role: Emits `inst_post_process_descriptor_index` calls with set/binding/index/layout/variable/instruction-position metadata for runtime validation/logging.
- Risks: Heuristic instruction tracing may miss uncommon IR forms; image-path handling excludes some opcodes (`OpImageTexelPointer`, `OpImage`); assumes descriptor LUT coverage for referenced set/binding.
- Study notes: The push-constant alias tracker is an optimization to avoid duplicate instrumentation for semantically same descriptor index loads.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/post_process_descriptor_indexing_pass.h`
- Purpose: Declares descriptor-indexing post-process pass class and its per-instruction metadata.
- Important symbols/configuration: `InstructionMeta` (`descriptor_set`, `descriptor_binding`, `descriptor_index_id`, `variable_id`), `link_function_id_`.
- Dependencies: Inherits all generic pass machinery from `Pass`.
- Integration role: Narrow pass interface specialized for descriptor-index checking.
- Risks: Metadata is minimal and assumes later call construction can always recover required context.
- Study notes: Header is straightforward; real complexity is entirely in `.cpp`.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/sanitizer_pass.cpp`
- Purpose: Instruments undefined/suspicious shader behaviors (divide-by-zero, bad `ImageGather` component, problematic GLSL std450 ops, cooperative-matrix alignment).
- Important symbols/configuration: subcode-function table `kOfflineFunctions`, check builders (`DivideByZeroCheck`, `PowCheck`, `Atan2Check`, `FminmaxCheck`), `CreateFunctionCall`, `safe_mode` path using CFG splitting.
- Dependencies: `Pass` control-flow helpers, `TypeManager` constants/types, GLSL.std.450 import detection, cooperative-matrix helpers.
- Integration role: Adds sanitizer runtime calls and, in some cases, rewrites unsafe operands (e.g., `OpImageGather` component) to safe fallback values.
- Risks: `IsConstantZero` composite handling appears permissive (returns true when a component is zero, not necessarily all), which can misclassify constants; loop-header skipping leaves blind spots; many paths rely on asserts.
- Study notes: This pass mixes pure reporting and behavior-altering remediation, so downstream behavior depends on `safe_mode` and `skip_safe_mode`.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/sanitizer_pass.h`
- Purpose: Declares sanitizer pass interfaces, metadata, and helper return struct for dual-operand checks.
- Important symbols/configuration: `InstructionMeta` (`sub_code`, `skip_safe_mode`, `constant_value`, `component_size`), `BoolResultXY`, `link_function_ids_`, `glsl_std450_id_`.
- Dependencies: `gpuav_error_codes.h` and `Pass`.
- Integration role: Encodes sanitizer sub-feature routing to specific linked offline functions.
- Risks: Subcode-indexed function ID array requires enum/function-table consistency.
- Study notes: Good map for which sanitizer checks are currently implemented versus comments listing broader future goals.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/shared_memory_data_race_pass.cpp`
- Purpose: Instruments compute-shader workgroup-memory accesses with shadow-memory tracking to detect data races.
- Important symbols/configuration: offline functions (`inst_init_shadow`, `inst_do_store/load/atomic/coopmat_*`), `GetWorkgroupSize`, slot mapping `slot_start_`, `num_slots_`, shadow variable creation.
- Dependencies: Compute-stage/SPIR-V capability gating, `TypeManager` scalar-element accounting, access-chain walk and index arithmetic, `Pass` link and conversion helpers.
- Integration role: Inserts init call at entry, reinits at qualifying `OpControlBarrier`, and wraps each shared-memory load/store/atomic/cooperative-matrix operation with runtime tracking calls.
- Risks: Unsupported/early-exit cases (`WorkgroupMemoryExplicitLayoutKHR`, large workgroup, memory-size budget) silently disable feature; indexing math assumes analyzable access-chain patterns; loop-header injection intentionally skipped.
- Study notes: Key design is scalar-slot normalization of composite shared-memory objects; cooperative-matrix paths add extra argument derivation complexity.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/shared_memory_data_race_pass.h`
- Purpose: Declares shared-memory race pass and metadata needed to emit runtime calls.
- Important symbols/configuration: `InstructionMeta` (`function_idx`, `access_chain_idx_id`, `start`, `num_elements`, `variable_idx`), function enum (`INIT_SHADOW`...`DO_COOPMAT_STORE`), `slot_start_`, `work_group_size_id_`.
- Dependencies: `Pass`, custom hash containers, Vulkan headers.
- Integration role: Defines compact state exchanged between analysis (`RequiresInstrumentation`) and call emission.
- Risks: Enum/function-table order coupling is strict.
- Study notes: Header comments clearly document slot layout strategy for multiple workgroup variables.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/spec_constant.cpp`
- Purpose: Resolves specialization constants to concrete constants and performs constant folding for supported `OpSpecConstantOp` expressions.
- Important symbols/configuration: `Module::SetSpecConstantValue`, `EvaluateArithmetic`, `ConstantFold*` helpers (`VectorShuffle`, `CompositeExtract`, `CompositeInsert`), `Module::ConstantFold`.
- Dependencies: `TypeManager` constant/type creation and lookup, Vulkan specialization map entries, SPIR-V opcode semantics.
- Integration role: Normalizes spec-constant state before instrumentation so later passes can reason over stable constant values/types.
- Risks: Folding support is intentionally partial (e.g., struct result unsupported); many invalid states guarded by asserts only; arithmetic corner-case correctness depends on manual opcode emulation.
- Study notes: This is effectively a small interpreter for constant-expression subset; useful to inspect when instrumentation depends on “known constant” checks.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/trace_ray_pass.cpp`
- Purpose: Instruments ray tracing and ray query instructions with runtime validation calls (TLAS validity, trace params, SBT index, hit object args, report-intersection data).
- Important symbols/configuration: per-check builders (`Get*FunctionCallInstructions`), `AddFunctionCall`, safe-mode multi-check conjunction via `OpLogicalAnd`.
- Dependencies: Descriptor metadata/layout LUT for TLAS path, `Pass` cast/link/CFG helpers, pipeline flags and limits from `module_.interface_`.
- Integration role: Adds validation function calls around `OpTraceRayKHR`, `OpRayQueryInitializeKHR`, hit object opcodes, and `OpReportIntersectionKHR`.
- Risks: TLAS descriptor analysis currently constrained to classic descriptor mode and non-runtime-array patterns; unsupported forms are skipped; safe-mode path mutates CFG and can increase complexity.
- Study notes: The pass can emit multiple checks for a single opcode, then combine results when conditional execution is required.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/trace_ray_pass.h`
- Purpose: Declares ray-tracing instrumentation pass and helper method signatures for each validation family.
- Important symbols/configuration: six cached link-function IDs for different validation routines.
- Dependencies: `Pass`, `vector`.
- Integration role: Organizes ray-tracing checks into modular call-construction helpers.
- Risks: Call argument ordering must stay aligned with offline shader function signatures.
- Study notes: Small header; argument-shape details live in `.cpp`.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/type_manager.cpp`
- Purpose: Implements SPIR-V type/constant/variable interning, lookup, creation, lightweight metadata extraction, and size/count utilities.
- Important symbols/configuration: `Type::Meta`, `AddType/AddConstant/AddVariable`, `GetType*`, `GetConstant*`, `GetTypeBytesSize`, `FindChildType`, `GetNumScalarElements`, explicit-layout handling.
- Dependencies: `Module` ID allocator and instruction storage, SPIR-V grammar/type enums.
- Integration role: Foundational service consumed by all passes for canonical type/constants, operand conversions, and structural introspection.
- Risks: Some sizing assumptions are strict (pointer size fixed to 8, runtime-array unsupported in `GetTypeBytesSize`); explicit-layout dedupe logic is intentionally limited; many invariants enforced via asserts.
- Study notes: Understanding this file is essential for interpreting how passes synthesize new SPIR-V without duplicating too many definitions.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/type_manager.h`
- Purpose: Declares the type-system model (`Type`, `Constant`, `Variable`) and `TypeManager` API used by instrumentation and linking code.
- Important symbols/configuration: `ConstantOperation`, `IsSpecConstant`, type/category caches, untyped-variable tracking, struct-size and undef tracking.
- Dependencies: shader instruction wrapper, SPIR-V helper enums, custom containers.
- Integration role: Public contract for querying and constructing type/value entities during module transformation.
- Risks: API permits creation paths that rely on caller discipline for consistency (e.g., explicit-layout controls, result ID ownership).
- Study notes: Header comments explain naming conventions (`Find`/`Get`/`Create`) that clarify side effects across codebase.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/vertex_attribute_fetch_oob_pass.cpp`
- Purpose: Vertex-stage pass that injects a single runtime check call for vertex attribute fetch out-of-bounds validation.
- Important symbols/configuration: stage gate (`VK_SHADER_STAGE_VERTEX_BIT`), entry-point input scan, `GetStageInfo`, offline function `inst_vertex_attribute_fetch_oob`, `instrumentation_performed`.
- Dependencies: `Pass` stage-info construction, entry-point interface metadata, offline SPIR-V instrumentation blob.
- Integration role: Hooks early in entry-point first block to pass stage/context payload into runtime OOB validator.
- Risks: Operates only for vertex entry point and assumes target entry function exists/reachable; if no input variables listed, pass exits silently by design.
- Study notes: Minimal pass; most heavy lifting (stage payload composition) is delegated to base `Pass`.

### `sources/graphics/vulkan-validation-layers/layers/gpuav/spirv/vertex_attribute_fetch_oob_pass.h`
- Purpose: Declares vertex OOB instrumentation pass and host-side helper buffer (`VertexAttributeFetchOff`) used to disable checks for non-indexed draws.
- Important symbols/configuration: `VertexAttributeFetchOff::buffer/valid`, small 4-`uint32_t` storage buffer init, `link_function_id_`.
- Dependencies: Vulkan/VMA buffer wrappers (`vko::Buffer`), validator context, `Pass`.
- Integration role: Bridges runtime-side control buffer setup with shader-side validation logic.
- Risks: Buffer creation failure leaves feature disabled; helper hardcodes specific control-word semantics.
- Study notes: This header includes both instrumentation pass and runtime resource utility, so it spans shader and host integration boundaries.

