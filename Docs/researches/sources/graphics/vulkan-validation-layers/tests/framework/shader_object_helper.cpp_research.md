# Research: sources/graphics/vulkan-validation-layers/tests/framework/shader_object_helper.cpp

Source group: `group-022101-cb2bf156029b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/shader_helper.cpp`
- **Purpose:** Core shader compilation/creation helper for tests: GLSL/ASM/Slang source to SPIR-V, then to `VkShaderModule` and `VkPipelineShaderStageCreateInfo`.
- **Important symbols/config:** `ProcessConfigFile`, `FindLanguage`, `GlslangTargetEnv`, `GLSLtoSPV`, `ASMtoSPV`, `SlangToSPV`, `VkShaderObj::*`, `MakeSetAndBindingMapping`.
- **Dependencies:** glslang (`TShader`, `TProgram`, `GlslangToSpv`), SPIRV-Tools C API (`spvTextToBinaryWithOptions`), optional Slang (`VVL_USE_SLANG`), framework wrappers (`vkt::Device`, `vkt::ShaderModule`, `vku::InitStructHelper`), GTest macros.
- **Integration role:** Central test utility used by many framework/tests to build shaders quickly with consistent device-limit-aware resource settings and optional “try” creation path for negative tests.
- **Risks/quirks:** most compile helpers ignore returned `false` before module creation; invalid SPIR-V can flow into create calls intentionally but may reduce diagnostic clarity. `assert(false)` defaults in stage/env mapping can hard-stop debug builds for unexpected values. Slang path profile mapping is manual and can drift from Vulkan/SPIR-V support matrix.
- **Study notes:** `InitFromGLSLTry`/`InitFromASMTry` are the safer paths for expected-failure scenarios; `GetStageCreateInfo(update_pnext)` mutates `pNext` late to support per-pipeline chaining.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/shader_helper.h`
- **Purpose:** Public declarations for shader compilation helpers and `VkShaderObj` test wrapper.
- **Important symbols/config:** `SpvSourceType` (including `*_TRY` modes), conversion APIs, `VkShaderObj` constructor/options, static factories `CreateFromGLSL/ASM`.
- **Dependencies:** Vulkan headers, SPIRV-Tools enums, glslang headers, test render framework (`render.h`), and shared shader text snippets (`shader_templates.h`).
- **Integration role:** One-stop include for tests to access source snippets + compile/module helpers without pulling many files.
- **Risks/quirks:** comment notes naming conflict with `VK_EXT_shader_object`; long-term plan is move toward `vkt::ShaderModule`. Raw `const char*` lifetime is caller-owned.
- **Study notes:** constructor default source type is GLSL; `_TRY` types require explicit follow-up init functions returning `VkResult`.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/shader_object_helper.cpp`
- **Purpose:** Convenience builders for `VkShaderCreateInfoEXT` used by shader object extension tests.
- **Important symbols/config:** `SetNextStage`, `ShaderCreateInfo`, `ShaderCreateInfoNoNextStage`, `ShaderCreateInfoFlag`, `ShaderCreateInfoLink`.
- **Dependencies:** Vulkan shader object structs/enums, `vku::InitStructHelper`.
- **Integration role:** Reduces repetitive setup for `vkCreateShadersEXT` test cases and stage-linking combinations.
- **Risks/quirks:** `SetNextStage` has duplicate `VK_SHADER_STAGE_TASK_BIT_EXT` branch; second branch appears intended for NV task stage and is unreachable as written.
- **Study notes:** helpers assume SPIR-V code type and `"main"` entry point; explicit “no nextStage” variant is useful for negative validation coverage.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/shader_object_helper.h`
- **Purpose:** Declarations for shader object create-info helper functions.
- **Important symbols/config:** defaulted params for layouts/push constants/spec info; `SetNextStage` booleans for tess/geom path shaping.
- **Dependencies:** Vulkan core headers and STL vector.
- **Integration role:** Lightweight API surface for tests building `VkShaderCreateInfoEXT`.
- **Risks/quirks:** API defaults encourage minimal create infos; callers must override for realistic pipeline-interface validation.
- **Study notes:** `ShaderCreateInfoLink` defaults `next_stage=0`, so callers must set if validating link-stage behavior.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/shader_templates.h`
- **Purpose:** Central repository of reusable GLSL/SPIR-V text literals for many test scenarios.
- **Important symbols/config:** minimal per-stage GLSL snippets, mesh/task/ray tracing/tensor snippets, explicit SPIR-V assembly for tile-image extension capability tests.
- **Dependencies:** none beyond compiler string literal support; consumed by shader helpers/tests.
- **Integration role:** Standardizes shader inputs across tests, minimizing inline duplication and improving consistency.
- **Risks/quirks:** version/extension requirements are embedded in strings (e.g., mesh/ray tracing need Vulkan 1.2/SPIR-V 1.5+); misuse against lower env can fail at compile time.
- **Study notes:** includes both “valid minimal” and feature-specific edge cases; several symbols are `[[maybe_unused]]`, indicating selective usage across build configs.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/sync_helper.cpp`
- **Purpose:** Synchronization/barrier test utilities for queue-family ownership and barrier(1)/(2) paths.
- **Important symbols/config:** overloaded `DependencyInfo`, `BarrierQueueFamilyBase::{QueueFamilyObjs, Context}`, `BarrierQueueFamilyTestHelper`, `Barrier2QueueFamilyTestHelper`, `ValidOwnershipTransfer*`.
- **Dependencies:** Vulkan synchronization APIs (`CmdPipelineBarrier`, `CmdPipelineBarrier2KHR`), test wrappers (`vkt::Queue/CommandPool/CommandBuffer/Image/Buffer`), failure monitor from `VkLayerTest`.
- **Integration role:** Provides reusable harness to generate positive/negative synchronization patterns and verify expected validation messages.
- **Risks/quirks:** manual `new/delete` ownership in `QueueFamilyObjs` is fragile but intentional for older compiler compatibility. Helper uses KHR barrier2 entry points (commented limitation) which may diverge from Vulkan 1.3 core-path testing.
- **Study notes:** `Modifier` enables repeated record/submit patterns to stress validator state handling; `Context::Reset()` hard waits device then resets pools for deterministic reuse.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/sync_helper.h`
- **Purpose:** Public interface for synchronization test helpers and ownership-transfer utilities.
- **Important symbols/config:** `BarrierQueueFamilyBase`, `Modifier` enum, `kInvalidQueueFamily`, barrier helper structs and operator call overloads.
- **Dependencies:** `layer_validation_tests.h`, `containers/limits.h`, STL unordered_map.
- **Integration role:** Shared API used by sync validation tests to avoid re-implementing queue-family/barrier scaffolding.
- **Risks/quirks:** pointer-managed queue family objects require correct lifecycle via `Context`; misuse can leak or dereference invalid objects.
- **Study notes:** barrier helper `operator()` has overload for quick positive path (no expected error strings).

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/sync_val_tests.h`
- **Purpose:** Base fixture interface for sync validation tests with extra setup helpers (timeline semaphores, ray tracing, AS workflows).
- **Important symbols/config:** `VkSyncValTest` methods `InitSyncValFramework`, `InitSyncVal`, `InitTimelineSemaphore`, `InitRayTracing`, BLAS/TLAS builders, queue-pair helper.
- **Dependencies:** `VkLayerTest` base, pipeline helper, forward declarations for RT/AS wrapper types.
- **Integration role:** Centralizes advanced syncval test setup so individual tests stay focused on specific hazards.
- **Risks/quirks:** header only shows declarations; behavior and required feature/extension gates live in implementation not shown.
- **Study notes:** return types (`unique_ptr`, helper objects) imply resource-owning test utilities with explicit construction flows.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/test_common.h`
- **Purpose:** Shared low-level test common header (GTest + Vulkan helpers + portability macros).
- **Important symbols/config:** Xlib macro push/pop around GTest include, `RETURN_IF_SKIP`, `operator<<` for `VkResult`.
- **Dependencies:** Vulkan headers/util helper, GTest.
- **Integration role:** Included broadly to normalize test behavior and diagnostics across platforms.
- **Risks/quirks:** `RETURN_IF_SKIP` must wrap callable statements correctly; misuse can hide control-flow intent.
- **Study notes:** `VkResult` stream operator improves assertion output readability significantly in failing tests.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/test_framework.cpp`
- **Purpose:** Global test environment/bootstrap: env var validation, glslang lifecycle, Vulkan function pointer init, CLI arg parsing, optional Wayland setup utilities.
- **Important symbols/config:** `GetVkEnvironmentVariable`, `CheckAndSetEnvironmentVariables`, `TestEnvironment::{SetUp,TearDown}`, `VkTestFramework::InitArgs`, `WaylandContext`.
- **Dependencies:** filesystem, environment helpers (`GetEnvironment`/`SetEnvironment`), glslang process init/finalize, generated Vulkan function pointers.
- **Integration role:** Entry-point infrastructure ensuring tests run against sane loader/layer settings and initialized compiler/runtime state.
- **Risks/quirks:** process exits on invalid CLI/env combinations; strict JSON/path checks can terminate early in misconfigured dev/CI. Wayland path assumes minimal compositor/surface setup only.
- **Study notes:** if layer JSON not found, it auto-sets `VK_LAYER_PATH` to build path; this is key to local test reliability.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/test_framework.h`
- **Purpose:** Declarations for base test framework and global test environment.
- **Important symbols/config:** `VkTestFramework` static flags (`m_print_vu`, `m_syncval_disable_core`, `m_gpuav_disable_core`, `m_phys_device_index`), `TEST_DESCRIPTION`, optional `WaylandContext`.
- **Dependencies:** SPIRV-Tools header, `test_common.h`, platform headers (`windows.h`, Wayland headers when enabled).
- **Integration role:** Shared base class for all tests and command-line-controlled behavior toggles.
- **Risks/quirks:** static global options affect all tests in process; ordering/arg parsing errors can change suite-wide behavior.
- **Study notes:** includes Android global window pointer behind platform guard.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/thread_helper.cpp`
- **Purpose:** Threading stress helpers and timeout coordination for multithreaded validation tests.
- **Important symbols/config:** `ThreadTimeoutHelper::{WaitForThreads, OnThreadDone}`, thread worker functions `AddToCommandBuffer`, `UpdateDescriptor`, `ReleaseNullFence`.
- **Dependencies:** Vulkan function wrappers, threading primitives (`mutex`, `condition_variable`, atomics), `GTEST_IS_THREADSAFE` compile guard.
- **Integration role:** Helps tests avoid hangs and generate high-iteration concurrent API traffic to expose race/regression issues.
- **Risks/quirks:** fixed large loop counts are stress-oriented and may impact runtime; bailout flag must be managed correctly to stop workers promptly.
- **Study notes:** `ReleaseNullFence` intentionally calls destroy on `VK_NULL_HANDLE` repeatedly as robustness/no-op validation path.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/thread_helper.h`
- **Purpose:** Interface for thread timeout guard pattern and multithreaded helper data/functions.
- **Important symbols/config:** RAII `ThreadTimeoutHelper::Guard`, `ThreadGuard()` copy-elision note, `ThreadTestData`.
- **Dependencies:** `layer_validation_tests.h`, standard threading/atomic types (via included headers transitively).
- **Integration role:** Provides reusable anti-hang pattern for tests spawning workers, with deterministic timeout failure behavior.
- **Risks/quirks:** correctness assumes each worker creates exactly one `Guard`; missing guard or early ownership mistakes will cause false timeout/hang reports.
- **Study notes:** comments clearly document intended test usage and why RAII is relied on for thread completion tracking.

