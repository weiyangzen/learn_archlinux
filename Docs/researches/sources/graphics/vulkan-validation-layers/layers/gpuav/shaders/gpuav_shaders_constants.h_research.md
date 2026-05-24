# Research: sources/graphics/vulkan-validation-layers/layers/gpuav/shaders/gpuav_shaders_constants.h

Source group: `group-022038-dc9b67917355`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/shaders/README.md`
- **Purpose**: Documents how GPU-AV shader sources in this directory are compiled to SPIR-V and then emitted as generated headers consumed by validation-layer code.
- **Important symbols/config**:
  - `scripts/generate_spirv.py` is the canonical generator.
  - Optional `--glslang` override for custom `glslangValidator`.
  - `--shader` allows single-shader regeneration.
  - Naming rule: files prefixed `inst_` are treated as instrumented and built with `--no-link`, then post-linked via `spirv-link`.
- **Dependencies**:
  - `glslangValidator` binary.
  - `spirv-link` for instrumented shader path.
  - Build metadata updates in both `CMake` and `BUILD.gn`.
- **Integration role**: Connects handwritten GLSL instrumentation/validation shaders to generated C/C++ headers in `layers/vulkan/generated`, which are then compiled into GPU-AV runtime.
- **Risks**:
  - Forgetting to update both build systems causes CI/build failures.
  - Misnaming shaders (especially missing `inst_` convention) can silently change generation/link behavior.
- **Study notes**:
  - Treat this file as process contract; pair it with `generate_spirv.py` and generated header diffs when debugging shader-gen issues.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/shaders/gpuav_error_codes.h`
- **Purpose**: Shared numeric taxonomy of GPU-AV error groups/subcodes and normalized shader-stage IDs used by both GLSL instrumentation and host-side decoding.
- **Important symbols/config**:
  - `kErrorGroup_*` values identify instrumentation domains (descriptor indexing, BDA, pre-draw/dispatch/trace, sanitizer, mesh shading, etc.).
  - `kExecutionModel_*` provides compact stage normalization with `kExecutionModel_Unknown` fallback.
  - `kErrorSubCode_*` families map concrete failure types per domain (ray tracing, sanitizer, shared-memory race, indexed draw, pre-copy/pre-build AS, etc.).
- **Dependencies**:
  - Included from GLSL (no `#pragma once`) and C++.
  - Must remain consistent with shader-side emitters and CPU-side VUID/error mapping logic.
- **Integration role**: Central ABI for “what error happened” across GPU-written error records and validation-layer reporting.
- **Risks**:
  - Numeric drift or reuse breaks decode/reporting correctness.
  - Comments indicate slot limits (e.g., error-group packing); exceeding ranges requires coordinated header/packing changes.
- **Study notes**:
  - Best read grouped by domain; then trace where each group/subcode is emitted in shaders and translated to messages/VUIDs in host code.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/shaders/gpuav_error_header.h`
- **Purpose**: Defines binary layout/bit-packing of GPU-AV error records written by shaders and parsed on CPU.
- **Important symbols/config**:
  - Header offsets: `kHeader_*` (`size`, packed shader/group/subcode, packed stage+instruction, stage info words, packed action/logger id).
  - Packing constants: `kErrorSubCode_Shift/Mask`, `kErrorGroup_Shift/Mask`, `kStageId_Shift/Mask`, `kInstructionId_Mask`, `kActionId_Shift/Mask`.
  - Record sizing: `kErrorRecordSize`, `kErrorRecordCounts`, `kErrorBufferByteSize`, `kErrorBufferDataLength`.
  - Helper decode funcs (C++): `GetErrorGroup`, `GetSubError`.
- **Dependencies**:
  - Includes `gpuav_error_codes.h`.
  - Relies on shader writers and host readers agreeing on exact bit layout and word offsets.
- **Integration role**: ABI contract for the GPU error buffer; all instrumentation logging and post-processing depends on these constants.
- **Risks**:
  - Any offset/bitfield change is high-risk and requires synchronized shader + host updates.
  - Hardcoded capacity (`4096` records) is arbitrary; overflow behavior and memory cost need validation under stress.
- **Study notes**:
  - Keep a quick diagram of the three packed dwords; most decode bugs come from field-width assumptions or stale masks.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/shaders/gpuav_shaders_constants.h`
- **Purpose**: Defines shared runtime/instrumentation constants: descriptor bindings, magic link-time placeholders, input-buffer formats, and specialized encodings.
- **Important symbols/config**:
  - Instrumentation limits/IDs: `kMaxErrorsPerCmd`, `kLinkShaderId`, `kInstErrorBufferLengthId`.
  - Descriptor set/binding contract: `kInstDefaultDescriptorSet`, `kBindingInst*`, `kTotalBindings`, diagnostic bindings.
  - Bindless/BDA formats: `kDebugInputBindlessMaxDescSets`, `kNullDescriptor`, descriptor-type tags (`k*Desc`), `kDebugInputBuffAddr*` offsets.
  - Post-process metadata packing: `kPostProcessMeta*`.
  - Shared-memory race shadow-word encoding constants: `kSharedMemoryDataRace_*`.
- **Dependencies**:
  - Consumed by GLSL and C++ (namespace-enabled in C++).
  - Coupled to runtime descriptor-set layout, generated instrumentation, and post-process decode logic.
- **Integration role**: Defines the “wire format” and binding topology between GPU-AV shaders and host orchestration code.
- **Risks**:
  - Binding index mismatch with pipeline layout causes silent validation malfunction.
  - Bit-packing assumptions (e.g., action index width, thread/id bit widths) can fail on edge-scale workloads if limits evolve.
- **Study notes**:
  - Audit this file whenever adding a new instrumentation feature: reserve binding slots, define payload format, and verify host decode path in lockstep.

