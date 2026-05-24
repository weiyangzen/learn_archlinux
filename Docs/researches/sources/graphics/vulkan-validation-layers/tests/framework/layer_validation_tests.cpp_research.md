# Research: sources/graphics/vulkan-validation-layers/tests/framework/layer_validation_tests.cpp

Source group: `group-022099-d7a02d56047e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/framework/error_monitor.h`
- **Purpose:** Central test-side log/assertion harness for Vulkan validation messages; lets tests declare expected failures/warnings/info and verify they were (or were not) observed.
- **Important symbols/config:** `ErrorMonitor`, `SetDesiredFailureMsg*`, `SetDesiredError*`, `SetAllowedFailureMsg`, `SetUnexpectedError`, `ExpectSuccess`, `VerifyFound`, `Finish`; internal `VuidAndMessage` supports exact-string and regex matching, plus optional “undesired regex” guard.
- **Dependencies:** Vulkan debug utils/report flags/types, `error_message/log_message_type.h`, STL threading (`std::mutex`, `std::atomic`), string/vector containers.
- **Integration role:** Used by nearly all negative/validation tests to gate pass/fail behavior around emitted VUIDs and message text.
- **Risks:** String/regex-based matching is brittle to message wording changes; `SetUnexpectedError` is explicitly marked stopgap and can hide regressions if overused; concurrency correctness depends on disciplined lock usage.
- **Study notes:** Understand lifecycle (`CreateCallback`/`DestroyCallback`/`Reset`), success mode (`ExpectSuccess` + `VerifyNotFound` path), and how `desired_messages_`/`undesired_messages_` interact.

## `sources/graphics/vulkan-validation-layers/tests/framework/external_memory_sync.cpp`
- **Purpose:** Utility implementations for querying external memory/fence/semaphore handle compatibility and feature support for test setup.
- **Important symbols/config:** `IgnoreHandleTypeError`, `GetCompatibleHandleTypes` overloads, `FindSupportedExternal*HandleTypes`, `HandleTypeNeedsDedicatedAllocation`, `SemaphoreExportImportSupported`.
- **Dependencies:** Vulkan physical-device query APIs, `vku::InitStructHelper`, generated flag enumerations (`AllVkExternal*FlagBits`), `IterateFlags`.
- **Integration role:** Provides reusable capability probes so tests can pick valid/invalid handle types deterministically and tolerate known parameter-VUID noise during unsupported-handle probing.
- **Risks:** Comments note intentional triggering of `*-handleType-parameter` VUIDs; missing/incorrect allowlist maintenance can cause flaky failures; portability differences across OS/driver handle types are significant.
- **Study notes:** Focus on feature-bit filtering logic (`(features & requested) == requested`) and differences between buffer/image query paths (including `GetPhysicalDeviceImageFormatProperties2` failure handling).

## `sources/graphics/vulkan-validation-layers/tests/framework/external_memory_sync.h`
- **Purpose:** Public declarations for external memory/sync probing helpers used by tests.
- **Important symbols/config:** Function overload set mirrors `.cpp` for compatibility queries, supported-type discovery, dedicated-allocation checks, and semaphore export/import feasibility.
- **Dependencies:** Generated Vulkan function pointer header, forward declaration of `ErrorMonitor`, Vulkan types from included generated headers.
- **Integration role:** Stable interface for external-memory/sync tests (including platform-specific handle workflows in derived test classes).
- **Risks:** API surface is broad and overload-heavy; misuse of buffer/image variants or feature-flag semantics can silently select wrong test preconditions.
- **Study notes:** Map each helper to its query target (buffer/image/fence/semaphore) before using in new tests.

## `sources/graphics/vulkan-validation-layers/tests/framework/feature_requirements.cpp`
- **Purpose:** Implements feature requirement aggregation for tests, including required vs optional feature enablement.
- **Important symbols/config:** `FeatureRequirements`, `AddRequiredFeature`, `AddOptionalFeature`, `AddFeature`, `AnyRequiredFeatureDisabled`, `UpdateEnabledFeatures`.
- **Dependencies:** Generated `pnext_chain_extraction` and feature helper machinery (`vkt::Feature`, `vkt::AddFeature`), `vku::InitStructHelper`, `vvl::PnextChainFree`.
- **Integration role:** Bridges high-level feature enums to concrete `VkPhysicalDeviceFeatures2`/pNext bits, then prepares enabled-feature structures for device creation.
- **Risks:** Large `switch` mapping must stay synchronized with enum/helper generation; omissions/default-path mistakes can misreport availability; memory lifecycle of dynamically built pNext chains is manual.
- **Study notes:** Key design is dual tracking (`queried_phys_dev_features_` and `enabled_phys_dev_features_`) so optional features mirror queried support while required are forced on.

## `sources/graphics/vulkan-validation-layers/tests/framework/feature_requirements.h`
- **Purpose:** Declares a small stateful helper to collect, query, and materialize feature requirements for tests.
- **Important symbols/config:** Accessors `GetQueriedFeatures*` / `GetEnabledFeatures*`, `HasFeatures2`, required/optional feature vectors of paired pointers (`FeatureInfo`).
- **Dependencies:** `generated/feature_requirements_helper.h`, Vulkan core headers, STL vector.
- **Integration role:** Consumed by test initialization paths needing conditional skip/enable decisions from one centralized feature-request object.
- **Risks:** Pointer-based `FeatureAndName` bookkeeping requires correct ownership/lifetime of underlying feature structs; mutating enabled features is deferred (via `UpdateEnabledFeatures`) and could surprise callers expecting immutable snapshots.
- **Study notes:** Use `AnyRequiredFeatureDisabled()` before init/execute to skip cleanly with actionable feature name.

## `sources/graphics/vulkan-validation-layers/tests/framework/gpu_av_helper.h`
- **Purpose:** Single template gatekeeper deciding if GPU-Assisted Validation can be enabled on current environment.
- **Important symbols/config:** `CanEnableGpuAV(Test&)`; hard requirements: Vulkan 1.1+, `fragmentStoresAndAtomics`, `vertexPipelineStoresAndAtomics`, `timelineSemaphore`, `bufferDeviceAddress`, non-MockICD.
- **Dependencies:** `vku::InitStructHelper`, `GetPhysicalDeviceFeatures2`, test interface methods (`DeviceValidationVersion`, `IsPlatformMockICD`).
- **Integration role:** Early capability filter to prevent unsupported devices from producing false failures in GPU-AV test suites.
- **Risks:** Uses `printf` diagnostics only; requirement policy is strict and may exclude borderline-valid configurations; correctness depends on test type exposing expected methods.
- **Study notes:** This is a preflight guard, not a dynamic fallback path; failing here should generally translate to test skip.

## `sources/graphics/vulkan-validation-layers/tests/framework/layer_validation_tests.cpp`
- **Purpose:** Core implementation of shared Vulkan test framework behaviors plus executable entrypoint glue (desktop + Android paths).
- **Important symbols/config:** Format support helpers, creation test helpers (`Create*Test`), render-pass test wrappers, API-version targeting (`SetTargetApiVersion`, `DeviceValidationVersion`), profile-layer loader overloads, `main`, Android `android_main`, `ThrowListener`.
- **Dependencies:** GTest, Vulkan utility/helpers, platform conditionals (Android/Win32/Wayland/etc.), conversion utility for render-pass v1→v2.
- **Integration role:** Central runtime scaffold for nearly all validation tests: initialization, extension/layer selection, capability probing, negative-test boilerplate, and process-level test runner behavior.
- **Risks:** Heavy platform-conditional logic increases maintenance complexity; helper assumptions (e.g., format iteration bounds, assertions on guaranteed formats) can fail on unusual environments; entrypoint behavior differs by build flags (`VVL_TESTS_USE_CUSTOM_TEST_FRAMEWORK`).
- **Study notes:** High-value areas: API version fallback to KHR entrypoints, device profile layer dynamic loading, and standardized negative-test patterns using `Monitor()`.

## `sources/graphics/vulkan-validation-layers/tests/framework/layer_validation_tests.h`
- **Purpose:** Primary framework header defining `VkLayerTest` base and extensive derived test fixtures/utilities used across the test suite.
- **Important symbols/config:** `VkLayerTest`, helper templates (`GetPhysicalDeviceFeatures2`, proc loaders), many specialized fixture classes (`GpuAV*`, `RayTracingTest`, `Descriptor*`, `DynamicRenderingTest`, etc.), utility functions and constants (`OBJECT_LAYER_NAME`, disable message limit setting).
- **Dependencies:** Vulkan headers/utilities, internal framework headers (`binding`, `render`, `descriptor/shader` via downstream includes), optional sanitizer and platform headers.
- **Integration role:** Contract surface for writing tests: shared init routines, extension management, helper methods, and domain-specific fixture subclasses.
- **Risks:** Very broad header can increase compile coupling; many derived fixtures imply deep inheritance interactions; conditional macros/sanitizer logic can vary behavior across toolchains.
- **Study notes:** For new tests, start from the most specific fixture class rather than raw `VkLayerTest`; leverage built-in creation helpers and proc-loader templates.

## `sources/graphics/vulkan-validation-layers/tests/framework/pipeline_helper.cpp`
- **Purpose:** Implements lightweight helpers for constructing graphics/compute pipelines (including graphics pipeline libraries) in tests with minimal boilerplate.
- **Important symbols/config:** `CreatePipelineHelper`, `CreateComputePipelineHelper`, `LateBindPipelineInfo`, `AddDynamicState`, `Init*LibInfo`, `Create*Pipeline`, `vkt::SimpleGPL`.
- **Dependencies:** Vulkan pipeline APIs, shader helpers (`VkShaderObj`, embedded minimal GLSL), descriptor helper (`OneOffDescriptorSet`), framework test context (`VkLayerTest`).
- **Integration role:** Standard mechanism for both positive and negative pipeline-creation tests; enables quick mutation of selected create-info fields while auto-filling sane defaults.
- **Risks:** Intentionally minimal error checking can mask setup mistakes; mutable “late bind” behavior means order-of-operations matters; pipeline cache recreated per call may affect performance assumptions in stress tests.
- **Study notes:** Understand default states loaded in constructor, then overridden by test lambdas; GPL helpers split stages into independent library pipelines before linking.

## `sources/graphics/vulkan-validation-layers/tests/framework/pipeline_helper.h`
- **Purpose:** Declarations and inline convenience wrappers for graphics/compute pipeline test helpers.
- **Important symbols/config:** `OneshotTest` templated helpers (graphics and compute), mutable public create-info members for direct test manipulation, `DefaultColorBlendAttachmentState`, `vkt::GraphicsPipelineLibraryStage`, `vkt::SimpleGPL`.
- **Dependencies:** `layer_validation_tests.h`, `descriptor_helper.h`, `shader_helper.h`, STL containers/optional.
- **Integration role:** Frequently included utility interface for concise per-test pipeline setup and expected-error verification via monitor integration.
- **Risks:** Public mutable state encourages fast editing but weak invariants; template overloads can hide type/ownership mistakes until compile-time diagnostics.
- **Study notes:** `OneshotTest` pattern is key: mutate helper, register expected errors, create pipeline, verify monitor.

## `sources/graphics/vulkan-validation-layers/tests/framework/ray_tracing_helper_nv.cpp`
- **Purpose:** Legacy NV ray tracing pipeline helper implementation for tests using `VK_NV_ray_tracing`.
- **Important symbols/config:** `nv::rt::RayTracingPipelineHelper`, shader group initialization, descriptor layout init (`*_NV` and KHR variant), shader text setup, `CreateNVRayTracingPipeline`, `AddLibrary`, geometry setup helper for acceleration structure tests.
- **Dependencies:** Vulkan NV/KHR ray tracing structs and function pointers, shader/descriptor helpers, test framework device/context.
- **Integration role:** Supports older NV-extension-specific tests and compatibility paths; prepares minimal raygen/closest-hit/miss pipeline and test geometry buffers.
- **Risks:** Marked legacy/deprecated in companion header; mixed NV/KHR fields increase confusion risk; hardcoded shader assumptions and recursion depth defaults may not suit all cases.
- **Study notes:** Distinguish NV creation path (`vkCreateRayTracingPipelinesNV`) from KHR-related members that are only partially wired for interop/testing scenarios.

## `sources/graphics/vulkan-validation-layers/tests/framework/ray_tracing_helper_nv.h`
- **Purpose:** Public interface for deprecated NV ray tracing test helper and legacy acceleration-structure geometry utility.
- **Important symbols/config:** `RayTracingPipelineHelper` members (`rp_ci_`, `rp_ci_KHR_`, shader/group vectors, library list), `OneshotTest` and `OneshotPositiveTest`.
- **Dependencies:** Core test framework + descriptor/shader helpers; Vulkan NV/KHR ray tracing types.
- **Integration role:** Legacy convenience layer for old NV extension tests where newer `vkt::rt::Pipeline` is not used.
- **Risks:** Explicitly deprecated; continuing new usage increases technical debt and divergence from current ray tracing test framework.
- **Study notes:** Prefer migrating/new work to `vkt::rt::Pipeline`; treat this helper as compatibility-only unless constrained by NV-specific legacy coverage.

