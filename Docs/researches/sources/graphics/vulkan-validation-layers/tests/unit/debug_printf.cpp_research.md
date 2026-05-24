# Research: sources/graphics/vulkan-validation-layers/tests/unit/debug_printf.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/tests/unit/debug_printf.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/debug_printf.cpp/chunk-9958179722fa-00001-of-00002_research.md` |
| 2 | 262144-286508 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/debug_printf.cpp/chunk-9958179722fa-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9958179722fa-00001-of-00002`

### `sources/graphics/vulkan-validation-layers/tests/unit/debug_printf.cpp` (Chunk 1/2)

**Purpose**
- Large negative/behavioral unit-test suite validating `GL_EXT_debug_printf` handling in Vulkan Validation Layers (especially GPU-assisted validation instrumentation).
- Verifies both successful message capture and expected diagnostics for malformed format strings, unsupported setup, or instrumentation constraints.

**Important symbols and configuration**
- `DebugPrintfTests::InitDebugPrintfFramework(void* p_next, bool reserve_slot)`
- Enables `VK_VALIDATION_FEATURE_ENABLE_DEBUG_PRINTF_EXT` (and optionally `...RESERVE_BINDING_SLOT_EXT`), requires:
  - API >= Vulkan 1.1 (most tests)
  - `VK_KHR_shader_non_semantic_info`
  - `VK_EXT_validation_features`
- Core helpers:
  - `NegativeDebugPrintf::BasicComputeTest(shader, message)` for quick compute dispatch + expected info message.
  - `NegativeDebugPrintf::BasicFormattingTest(shader, warning)` for expected `"DEBUG-PRINTF-FORMATTING"` diagnostics.
- Common harness patterns:
  - `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`
  - `m_errorMonitor->SetDesiredInfo/SetDesiredWarning/SetDesiredError/SetDesiredFailureMsg`
  - `RETURN_IF_SKIP(InitFramework/InitState)` and capability gating (`CanEnableGpuAV`).

**Dependencies**
- Vulkan test framework helpers (`layer_validation_tests.h`, `pipeline_helper.h`, `shader_object_helper.h`, `descriptor_helper.h`, `buffer_helper.h`, `gpu_av_helper.h`).
- GLSL/SPIR-V compilation paths (`VkShaderObj`, raw SPIR-V ASM tests).
- Broad extension/feature coverage: mesh/task shaders (NV + EXT), shader objects, GPL, multi-draw, indirect draw/dispatch, descriptor indexing, push descriptors/templates, descriptor buffer, descriptor heap, device-generated commands, inline uniform blocks, scalar block layout, maintenance4/5, etc.

**Integration role in repo**
- Acts as cross-feature regression net for debug-printf instrumentation across:
  - Pipeline types: classic pipelines, GPL, shader objects.
  - Shader stages: compute, vertex, fragment, mesh/task.
  - Binding models: classic descriptor sets, descriptor buffer, descriptor heap, push descriptors, templates.
  - Command paths: direct/indirect/count/multi/draw-indexed/device-generated commands.
- Encodes expected runtime output formatting semantics (float/int/vector/pointer/64-bit formatting) and compatibility behavior.

**Risks / fragility points**
- Platform-dependent formatting behavior is explicitly present (`DISABLED_*` tests, Windows vs non-Windows `%a/%p/%lx` differences).
- Heavy string-literal matching can be brittle if message wording/format precision changes.
- Many tests depend on optional HW/driver features and are skip-heavy; pass coverage may vary significantly by CI environment.
- High complexity/length increases maintenance cost and chance of hidden coupling between setup patterns.
- Descriptor-slot exhaustion tests rely on instrumentation internals; warning text and behavior are sensitive to implementation changes.
- Chunk ends mid-test (`DeviceLocalHeap`), so this is not full-file coverage.

**Study notes**
- Read by thematic blocks rather than linearly:
  1. Baseline formatting correctness (`BasicComputeTest` cases).
  2. Format-error validation (`BasicFormattingTest` cases).
  3. Pipeline model variants (classic/GPL/shader-object).
  4. Descriptor model variants (classic/push/template/descriptor buffer/heap).
  5. Advanced execution paths (mesh/task, DGC, indirect/count/multi).
- Track where tests assert `Info` vs `Warning` vs `Error`; this captures intended policy boundaries, not just functionality.
- Keep an eye on disabled/TODO tests for known portability gaps and future stabilization targets.

### Chunk 2: `chunk-9958179722fa-00002-of-00002`

### Chunk Notes: `sources/graphics/vulkan-validation-layers/tests/unit/debug_printf.cpp` (bytes 262144-286508)

**Purpose**
- This chunk adds `NegativeDebugPrintf` tests that verify `debugPrintfEXT` output is still captured when using newer/complex execution paths:
  - `VK_EXT_descriptor_heap` with device-local heap-backed descriptors in compute, graphics, and mesh pipelines.
  - `VK_NV_cooperative_matrix2` callback-style operations (per-element, reduce, tensor decode) inside compute shaders.
- Each test asserts expected log text via `m_errorMonitor->SetDesiredInfo(...)` and `VerifyFound()`.

**Important Symbols / Configuration**
- Test cases:
  - `DeviceLocalHeapGraphics`
  - `DeviceLocalHeapMesh`
  - `CoopMat2PerElementOp`
  - `CoopMat2Reduce`
  - `CoopMat2LoadTensorDecode`
  - `CoopMat2LoadTensorDecodeWithView`
- Shared helper:
  - `NegativeDebugPrintf::CoopMat2CallbackTest(const char* shader_source, const char* message)`
- Descriptor-heap path key Vulkan objects/flags:
  - `VkPhysicalDeviceDescriptorHeapPropertiesEXT` for size/alignment/reserved-range constraints.
  - Heap buffer usage: `VK_BUFFER_USAGE_DESCRIPTOR_HEAP_BIT_EXT | VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT | VK_BUFFER_USAGE_TRANSFER_DST_BIT`.
  - Pipeline flag: `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`.
  - Descriptor write API: `vk::WriteResourceDescriptorsEXT`.
  - Heap bind API: `vk::CmdBindResourceHeapEXT`.
  - Sync: `vk::CmdPipelineBarrier2` with `VK_ACCESS_2_RESOURCE_HEAP_READ_BIT_EXT`.
- Shader-side checks:
  - Storage buffer fields `a`, `b`, `c`; compute/vertex/mesh write `c = a + b`; expect `"c == 20"`.
  - Cooperative matrix callback functions call `debugPrintfEXT(...)` inside callback bodies.

**Dependencies**
- Vulkan extensions/features explicitly required per test:
  - Descriptor heap path: `VK_EXT_DESCRIPTOR_HEAP_EXTENSION_NAME`, plus features like `descriptorHeap`, `bufferDeviceAddress`, `synchronization2`, and stage-specific features (`meshShader`, `taskShader`, etc.).
  - CoopMat path: `VK_KHR_COOPERATIVE_MATRIX_EXTENSION_NAME`, `VK_NV_COOPERATIVE_MATRIX_2_EXTENSION_NAME`, `VK_KHR_BUFFER_DEVICE_ADDRESS_EXTENSION_NAME`, plus cooperative-matrix and fp16/memory-model related features.
- Test framework helpers:
  - `vkt::Buffer`, `VkShaderObj`, `CreateComputePipelineHelper`, `CreatePipelineHelper`, `m_command_buffer`, `m_default_queue`, `m_errorMonitor`.

**Integration Role**
- Extends debug printf validation coverage into modern descriptor-heap and cooperative-matrix workflows, ensuring instrumentation/log capture survives non-legacy descriptor binding and callback-driven shader control flow.
- Serves as regression protection for validation-layer debug-print plumbing across compute, graphics, mesh, and advanced NV cooperative matrix intrinsics.

**Risks / Fragility**
- High feature/extension gating means these tests are frequently skipped on unsupported hardware/drivers.
- Descriptor heap setup is alignment/reserved-range sensitive; incorrect `Align(...)` or reserved offsets would silently break descriptor interpretation.
- Callback tests can over-print without guards; `atomicExchange`/shared flags are used to reduce nondeterministic duplicate lines.
- Device-local descriptor heap path relies on explicit copy + barrier correctness before bind/dispatch/draw.

**Study Notes**
- Reusable pattern here: host-write descriptor bytes into upload buffer, copy into device-local heap, barrier, bind heap, then execute pipeline with heap-mapped descriptor bindings.
- `layout = VK_NULL_HANDLE` with descriptor-heap-enabled pipeline is intentional in these tests and worth comparing against regular descriptor-set pipeline setup.
- Cooperative-matrix callback tests isolate behavior through one helper (`CoopMat2CallbackTest`), making it a key entry point for future additions.
