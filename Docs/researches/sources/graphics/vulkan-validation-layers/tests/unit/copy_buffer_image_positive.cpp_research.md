# Research: sources/graphics/vulkan-validation-layers/tests/unit/copy_buffer_image_positive.cpp

Source group: `group-022113-78ed4029db3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/copy_buffer_image_positive.cpp`

- **Purpose:** Positive coverage for copy/blit validation boundaries across `vkCmdCopyImage`, `vkCmdCopyBufferToImage`, `vkCmdCopyImageToBuffer`, `vkCmdBlitImage`, including maintenance extensions and tricky format/layout cases that should be accepted.
- **Important symbols/config:** `PositiveCopyBufferImage`, `kSrcDstUsage`, `kSrcDstFeature`; heavy use of `VK_REMAINING_ARRAY_LAYERS`, compressed formats (BC1/2/3/6), multiplane formats, depth/stencil aspects, 1D/2D/3D and array↔3D compatibility, and extensions/features `maintenance5/8/9`, `copy_commands2`, `copy_memory_indirect`.
- **Dependencies:** Vulkan core copy commands; test harness (`VkLayerTest`, `vkt::Image/Buffer/DeviceMemory`, command buffer barriers); format capability probes (`FormatFeaturesAreSupported`, `IsImageFormatSupported`).
- **Integration role:** Guards against over-reporting in the copy/blit validator by pinning many legal edge cases, especially spec clarifications from linked Khronos issues and maintenance extension behavior changes.
- **Risks:** High fragility to spec/VUID interpretation drift; hardware-dependent skips may leave gaps; disabled overlap tests indicate unresolved portability/driver-behavior inconsistencies; many tests assume precise byte-equivalence rules for compressed/uncompressed mappings.
- **Study notes:** Track patterns by theme: remaining layers, compressed math, non-power-of-two mip/extents, depth-stencil and maintenance8, 2D-array↔3D transitions, indirect memory copy paths. The issue-linked tests are key breadcrumbs for why unusual extents/offsets are valid.

## `sources/graphics/vulkan-validation-layers/tests/unit/data_graph.cpp`

- **Purpose:** Negative validation suite for ARM Data Graph APIs, ensuring incorrect pipeline/session/dispatch/resource configurations trigger expected VUIDs.
- **Important symbols/config:** `NegativeDataGraph`; `vkt::dg::DataGraphPipelineHelper`; extensive `m_errorMonitor->SetDesiredError(...)`; setup helpers from `DataGraphTest` (`InitBasicDataGraph`, `CheckSessionMemory`, `InitSessionBindInfo`); many feature/extension gates (`VK_ARM_tensors`, `VK_ARM_data_graph`, descriptor buffer, protected memory, pipeline cache control, deferred host ops).
- **Dependencies:** Data graph test helpers (`data_graph_objects.h`), descriptor/pipeline helpers, pNext chain utilities, SPIR-V assembly tooling (`spvtools::SpirvTools`) for mutation-based shader tests.
- **Integration role:** Encodes validation contract for new ARM data-graph object model: pipeline creation semantics, shader/resource consistency with SPIR-V graph metadata, session memory lifecycle, protected-memory rules, queue capability rules, and dispatch preconditions.
- **Risks:** Dense VUID-coupled tests are brittle to spec renumbering/wording; some tests intentionally rely on multiple simultaneous errors and allowed-failure suppression; mock-ICD-only paths reduce real-driver coverage for certain array cases.
- **Study notes:** The file is effectively organized by lifecycle: create pipeline → query properties → create/bind session → dispatch → destroy, plus SPIR-V schema conformance checks (constants/resources). Following that flow helps map each VUID family.

## `sources/graphics/vulkan-validation-layers/tests/unit/data_graph_positive.cpp`

- **Purpose:** Positive baseline and shared utility implementations for Data Graph tests, validating successful creation/dispatch paths and legal variants.
- **Important symbols/config:** `PositiveDataGraph`; `DataGraphTest::InitBasicDataGraph`; shared constants (`IncorrectSpirvMessage`, `defaultConstantTensorDesc`); helpers `CheckSessionMemory`, `InitSessionBindInfo`, `DefaultDesc`, `DefaultConstantTensorDesc`, `GetConstant`.
- **Dependencies:** Same data-graph helper layer as negatives (`data_graph_objects.h`), Vulkan 1.4 + ARM tensor/data-graph features, optional descriptor-buffer and protected-memory capabilities.
- **Integration role:** Provides canonical “known-good” setup reused conceptually by negative tests; validates core execution path (`ExecuteDataGraph`), pNext shader-module sourcing, multi-entrypoint behavior, and descriptor-buffer dispatch success.
- **Risks:** `InitSessionBindInfo` indexing uses `bind_point_reqs[req_i]` while iterating `i/j`, which is non-obvious and worth scrutiny for multi-bindpoint object ordering assumptions; protected-memory positive test is disabled, so that success path is currently unverified.
- **Study notes:** This file is the reference for minimal valid graph execution. Compare any negative case against `ExecuteDataGraph` to see which invariant was intentionally broken.

## `sources/graphics/vulkan-validation-layers/tests/unit/debug_descriptor.cpp`

- **Purpose:** GPU-AV debug-descriptor test coverage using non-semantic SPIR-V debug-descriptor instrumentation and descriptor-buffer binding paths.
- **Important symbols/config:** `NegativeDebugDescriptor::InitDebugDescriptor`; layer setting injection via `kDescriptorSettingCreateInfo` (`debug_descriptor = true`); embedded SPIR-V blobs (`spv_simple_*`, including early-return/all variants); `BufferBasic` test creates descriptor-buffer-backed compute pipeline and dispatch.
- **Dependencies:** GPU-assisted validation capability (`CanEnableGpuAV`), descriptor buffer extension + BDA, pipeline/descriptor helpers, non-semantic shader info extension.
- **Integration role:** Verifies runtime path where descriptor data is fetched from descriptor buffers and instrumented shader debug-descriptor ops execute under validation.
- **Risks:** Hardcoded SPIR-V binaries are difficult to maintain/audit; known `spirv-val` mismatch is explicitly suppressed (`08737`), which can mask unrelated SPIR-V issues; currently limited scenario coverage (`BufferBasic` only).
- **Study notes:** The static SPIR-V arrays encode different debug-descriptor call shapes; once GLSL/SPIR-V tooling lands, this file is a likely refactor target from binary blobs to generated artifacts.

