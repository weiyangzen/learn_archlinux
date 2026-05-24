# Research: sources/graphics/vulkan-validation-layers/tests/framework/cooperative_matrix_helper.cpp

Source group: `group-022098-1e6384693f45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/framework/CMakeLists.txt`
- **Purpose:** Builds `vk_test_framework` static library used by Vulkan validation tests.
- **Important symbols/config:** `add_library(vk_test_framework STATIC ...)`; per-platform sources (`apple_wsi.mm` on Apple); generated `config_$<CONFIG>.h`; `CONFIG_HEADER_FILE` compile definition; optional `VVL_USE_SLANG`.
- **Dependencies:** `VkLayer_utils`, `glslang::SPIRV`, `SPIRV-Tools-static`, `SPIRV-Headers`, `GTest`, optional X11/XCB/Wayland pkg-config targets, optional `slang::slang`.
- **Integration role:** Central aggregation point for all framework helpers; controls include paths and warning suppressions across compilers.
- **Risks:** Typo-like generator expression `WAYlAND_CLIENT` (lowercase `l`) may break optional Wayland linking; broad warning suppressions can hide real issues; config header is build-config-specific.
- **Study notes:** Understand generated-header flow (`file(GENERATE)` + compile definition) and optional runtime handling for Slang on Win/non-Win.

## `sources/graphics/vulkan-validation-layers/tests/framework/android_hardware_buffer.h`
- **Purpose:** Android-only helpers for `AHardwareBuffer` interop in tests.
- **Important symbols/config:** custom AHB constants; `SetAllocationInfoImportAHB`; RAII wrapper `vkt::AHB`.
- **Dependencies:** `utils/android_ndk_types.h`, Vulkan Android buffer property structs/functions, `vkt::Device`.
- **Integration role:** Used by AHB import/export validation tests to allocate AHBs and derive Vulkan memory selection.
- **Risks:** Relies on non-public AOSP constants; `SetAllocationInfoImportAHB` assumes suitable `DEVICE_LOCAL` type exists; no explicit error checking after `AHardwareBuffer_allocate`.
- **Study notes:** Trace how `ahb_props.memoryTypeBits` intersects physical memory types in negative/positive import tests.

## `sources/graphics/vulkan-validation-layers/tests/framework/apple_wsi.h`
- **Purpose:** Declares helper for Metal surface creation info.
- **Important symbols/config:** `vkt::CreateMetalSurfaceInfoEXT()`.
- **Dependencies:** Vulkan headers with `VkMetalSurfaceCreateInfoEXT`.
- **Integration role:** Small platform abstraction used by macOS/iOS WSI tests.
- **Risks:** Header is minimal; correctness depends entirely on `.mm` implementation.
- **Study notes:** Pair with Apple-only CMake source inclusion and QuartzCore linkage.

## `sources/graphics/vulkan-validation-layers/tests/framework/apple_wsi.mm`
- **Purpose:** Implements Metal layer-backed surface create info helper.
- **Important symbols/config:** returns `VkMetalSurfaceCreateInfoEXT` with `info.pLayer = [CAMetalLayer layer]`.
- **Dependencies:** Objective-C++ runtime, QuartzCore (`CAMetalLayer`), `vku::InitStructHelper`.
- **Integration role:** Enables tests to build valid `VK_EXT_metal_surface` inputs without GLFW/window system.
- **Risks:** Lifetime/ownership of autoreleased layer object must remain valid for API usage expectations.
- **Study notes:** Based on GLFW MoltenVK path; useful reference for minimal Metal WSI bootstrapping.

## `sources/graphics/vulkan-validation-layers/tests/framework/binding.cpp`
- **Purpose:** Main implementation of Vulkan RAII/test wrappers (`Instance`, `Device`, `Buffer`, `Image`, `CommandBuffer`, etc.).
- **Important symbols/config:** `NON_DISPATCHABLE_HANDLE_INIT/DTOR` macros; queue submit helpers (`Submit`/`Submit2` variants); resource helpers (`Buffer`, `Image`, `Tensor`, `DataGraphPipelineSession`, `Swapchain`, `Surface`).
- **Dependencies:** Vulkan core + many extensions, generated function pointers, `vku` helpers, SPIRV tools, GTest assertions.
- **Integration role:** Foundation layer all framework/test helpers build on; normalizes object lifecycle, convenience APIs, and “allow validation-fail result” behavior for negative tests.
- **Risks:** Very large multi-responsibility file; many paths assert and may abort early; extension-function fallback complexity (`KHR` vs core) can hide unsupported-path bugs; wrappers sometimes accept validation errors by design, which can mask accidental misuse outside negative tests.
- **Study notes:** Read by subsystem: device/queues, sync primitives, memory+resources, pipelines/shaders, command recording, swapchain/surface; pay attention to methods that intentionally permit `VK_ERROR_VALIDATION_FAILED_EXT`.

## `sources/graphics/vulkan-validation-layers/tests/framework/binding.h`
- **Purpose:** Public API for framework Vulkan wrapper classes and utility structs.
- **Important symbols/config:** `internal::Handle`, `internal::NonDispHandle`; object wrappers (`Device`, `Queue`, `Buffer`, `Image`, `Pipeline`, etc.); sync structs (`Wait`, `Signal`, timeline variants); constants (`no_fence`, `no_semaphore`, `no_cmd`).
- **Dependencies:** generated Vulkan function pointers, container helpers, `test_common.h`.
- **Integration role:** Primary interface consumed throughout tests; establishes consistent wrapper semantics and convenience constructors.
- **Risks:** Heavy header with many inline helpers increases compile coupling; move-only semantics require careful ownership use in tests.
- **Study notes:** Map declarations here to behavior in `binding.cpp`; especially queue capability discovery and descriptor write helper overloads.

## `sources/graphics/vulkan-validation-layers/tests/framework/buffer_helper.h`
- **Purpose:** Tiny templated constructors for common host-visible buffers.
- **Important symbols/config:** `VertexBuffer`, `IndexBuffer`, `IndirectBuffer` templates.
- **Dependencies:** `vkt::Buffer` + memory map/unmap from binding layer.
- **Integration role:** Reduces repetitive test setup for vertex/index/indirect data uploads.
- **Risks:** Assumes mapped memory is writable and size matches vector; no explicit flush/invalidate for non-coherent cases (indirect path uses coherent, others only host-visible).
- **Study notes:** Compare memory property choices with stricter correctness requirements in platform-specific drivers.

## `sources/graphics/vulkan-validation-layers/tests/framework/config.h.in`
- **Purpose:** Template for generated per-config framework build-path header.
- **Important symbols/config:** `VALIDATION_LAYERS_BUILD_PATH "$<TARGET_FILE_DIR:vvl>"`.
- **Dependencies:** CMake `file(GENERATE)` from framework CMakeLists.
- **Integration role:** Lets tests locate built validation layer binaries/artifacts at runtime.
- **Risks:** Path is generator-expression dependent; wrong target naming or install layout changes can break runtime discovery.
- **Study notes:** Track where `CONFIG_HEADER_FILE` macro is included and consumed.

## `sources/graphics/vulkan-validation-layers/tests/framework/cooperative_matrix_helper.cpp`
- **Purpose:** Implements helper logic for cooperative matrix capability/property checks.
- **Important symbols/config:** constructor queries `VkCooperativeMatrixPropertiesKHR` and optional NV flexible-dim properties; validation helpers (`SupportsStage`, `HasValidProperty`, `HasSupportedMatrixUse`, component type checks, GLSL type mapping).
- **Dependencies:** Vulkan cooperative matrix extensions, SPIR-V enums (`spv::CooperativeMatrixUse*`), `VkLayerTest`.
- **Integration role:** Centralizes feature/property predicates for cooperative-matrix test gating and expectation building.
- **Risks:** Logic assumes queried properties are complete/consistent; GLSL type mapping returns `"unknown"` for unsupported enums; flexible-dimension matching uses modulus checks that may miss edge constraints beyond granularity.
- **Study notes:** Useful for deriving skip conditions and constructing portable matrix test parameters.

## `sources/graphics/vulkan-validation-layers/tests/framework/cooperative_matrix_helper.h`
- **Purpose:** Declares cooperative-matrix helper state and query APIs.
- **Important symbols/config:** `CooperativeMatrixHelper` with stored property vectors and predicate methods.
- **Dependencies:** Vulkan core types and forward-declared `VkLayerTest`.
- **Integration role:** Lightweight interface for tests needing cooperative matrix capability checks.
- **Risks:** Public mutable vectors could be modified externally, affecting assumptions.
- **Study notes:** Treat as cache object tied to one `VkLayerTest`/physical device snapshot.

## `sources/graphics/vulkan-validation-layers/tests/framework/data_graph_objects.cpp`
- **Purpose:** Implements helpers for creating ARM Data Graph pipelines, tensors, resources, and test SPIR-V snippets.
- **Important symbols/config:** `DataGraphPipelineHelper` methods; SPIR-V string generators (`GetSpirv*`); `CreateShaderModule` using `spvtools::SpirvTools::Assemble`; tensor/resource initialization and descriptor layout setup.
- **Dependencies:** `binding.h`, `descriptor_helper.h`, SPIRV-Tools, Vulkan ARM graph/tensor extensions, pNext utilities.
- **Integration role:** Provides reusable end-to-end setup for data-graph validation tests (basic, array, runtime-array, multi-entry, modifiable shader cases).
- **Risks:** Runtime SPIR-V assembly failures become hard test failures; large embedded SPIR-V strings are brittle; helper currently notes TODO to replace manual assembly path.
- **Study notes:** Key place for crafting targeted malformed/variant graph shaders through `ModifiableShaderParameters`.

## `sources/graphics/vulkan-validation-layers/tests/framework/data_graph_objects.h`
- **Purpose:** Declares Data Graph test helper types and orchestration class.
- **Important symbols/config:** `GraphVariant`, `TensorType`, `HelperParameters`, `ModifiableShaderParameters`, `DataGraphPipelineHelper`, templated `OneshotTest`.
- **Dependencies:** `binding.h`, `descriptor_helper.h`, ARM tensor/data graph Vulkan types.
- **Integration role:** High-level API for concise data-graph pipeline validation tests with configurable shader source/resources.
- **Risks:** Many internals are public (mutable pipeline/resource fields), enabling misuse by tests; default params may hide required explicitness for edge-case scenarios.
- **Study notes:** `OneshotTest` pattern is key for one-off error expectation flows.

## `sources/graphics/vulkan-validation-layers/tests/framework/descriptor_helper.cpp`
- **Purpose:** Implements one-off descriptor set builders and descriptor-buffer helper constructors.
- **Important symbols/config:** `OneOffDescriptorSet`, `OneOffDescriptorIndexingSet`, write helpers (`WriteDescriptor*`), `UpdateDescriptorSets`, `vkt::DescriptorGetInfo`.
- **Dependencies:** Vulkan descriptor APIs/extensions, `binding.h`, `vku::InitStructHelper`.
- **Integration role:** Shared utility for quick descriptor pool/layout/set setup in tests, including indexing and tensor/AS descriptors.
- **Risks:** Constructor paths may silently leave partially initialized object if Vulkan calls fail; pointer-stability workaround depends on `resource_infos`/`descriptor_writes` staying aligned.
- **Study notes:** The deferred pointer binding in `UpdateDescriptorSets()` is important to avoid invalidation bugs during vector growth.

## `sources/graphics/vulkan-validation-layers/tests/framework/descriptor_helper.h`
- **Purpose:** Declares descriptor helper classes for test setup and descriptor-buffer get-info packing.
- **Important symbols/config:** `OneOffDescriptorSet::ResourceInfo`; `OneOffDescriptorIndexingSet::Binding`; `vkt::DescriptorGetInfo`.
- **Dependencies:** Vulkan core/utility headers and `layer_validation_tests.h`.
- **Integration role:** Frequently used test scaffolding API for descriptor writes across many descriptor types, including ARM tensor descriptors.
- **Risks:** Public mutable fields expose internal state; lifecycle of stored optional structs must outlive write/update calls.
- **Study notes:** Understand which write helper uses `pNext` vs direct `p*Info` fields (tensor/accel struct go via `pNext`).

## `sources/graphics/vulkan-validation-layers/tests/framework/error_monitor.cpp`
- **Purpose:** Implements validation message interception, expectation matching, and assertion logic for tests.
- **Important symbols/config:** debug utils callback (`DebugCallback`), severity/type mapping, `ErrorMonitor` expectation APIs (`SetDesiredFailureMsg`, regex variants, `VerifyFound`, `VerifyNotFound`, `Finish`), `VuidAndMessage` matching.
- **Dependencies:** Vulkan debug utils, generated function pointers/object type names, GTest, regex, Android logging (optional).
- **Integration role:** Core negative-test oracle; ensures expected VUID/message behavior and flags unexpected validation output.
- **Risks:** Regex matching can be expensive/flaky across message wording drift; matching on substrings may over/under-catch; stateful monitor requires strict reset/finish discipline.
- **Study notes:** Distinguish success mode (`ExpectSuccess`) from explicit desired-message mode; callback formats both JSON and human-readable messages, which affects match strings.

