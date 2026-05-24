# Research: sources/graphics/vulkan-validation-layers/tests/undefined/core_undefined.cpp

Source group: `group-022106-c697ad23a4aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/undefined/CMakeLists.txt`

- **Purpose**
  - Defines and installs a dedicated undefined-behavior test executable: `vk_layer_validation_undefined`.
  - Registers its GoogleTest cases for discovery/execution when supported.

- **Important symbols/configuration**
  - `if (ANDROID) return()`: skips building this target on Android (comment says only `vk_layer_validation_tests` is loaded in APK flow).
  - `target_sources(... core_undefined.cpp)`: single source file currently in this test binary.
  - `add_dependencies(... vvl)` and `target_link_libraries(... vk_test_framework)`: explicit build/link dependencies.
  - `RUNTIME_OUTPUT_DIRECTORY "$<TARGET_FILE_DIR:vk_layer_validation_tests>"`: colocates this binary with the main test executable output dir.
  - Optional Slang hooks: `configure_slang_for_target` / `install_slang_with_target` gated by `SLANG_INSTALL_DIR`.
  - `gtest_discover_tests(... DISCOVERY_TIMEOUT 100)` gated by `NOT VVL_SKIP_GTEST_DISCOVERY` for cross-compile safety.

- **Dependencies**
  - Internal targets/macros: `vvl`, `vk_test_framework`, Slang helper CMake functions.
  - `GoogleTest` CMake module for dynamic test discovery.
  - Platform-specific runtime DLL install path on Windows using `$<TARGET_RUNTIME_DLLS:...>`.

- **Integration role**
  - Adds a separate test shard for “undefined” scenarios instead of merging into the main test binary.
  - Keeps packaging/install parity with other test executables, including runtime deps and optional shader tooling.

- **Risks**
  - Android early return means coverage gap on that platform by design.
  - GTest discovery can fail in cross-compile contexts unless `VVL_SKIP_GTEST_DISCOVERY` is set.
  - Typo in comment (`currenlty`) is harmless but signals minor maintenance rough edge.

- **Study notes**
  - If adding more undefined tests, this is the target to extend via `target_sources`.
  - If CI cross-compiles, verify discovery behavior and env var handling explicitly.

---

## `sources/graphics/vulkan-validation-layers/tests/undefined/core_undefined.cpp`

- **Purpose**
  - Adds regression tests for crash-prone/undefined paths reported in upstream issues:
    - invalid pipeline layout binding at draw time (`#6621`)
    - fence retirement on already-signaled fence resubmission (`#11531`)

- **Important symbols/configuration**
  - Test fixture: `class UndefinedCore : public VkLayerTest`.
  - `TEST_F(UndefinedCore, BindInvalidPipelineLayout)`:
    - Builds descriptor set with binding `0`, but fragment shader uses binding `1`.
    - Allows expected pipeline-create VUID (`...layout-07988`) to still obtain a handle.
    - Binds pipeline + descriptor set and expects draw-time validation error `VUID-vkCmdDraw-None-08114`.
    - Skips if driver refuses to create invalid pipeline handle.
  - `TEST_F(UndefinedCore, RetireSignaledFence)`:
    - Submits with fence, waits (fence signaled), then submits again without reset.
    - Allows `VUID-vkQueueSubmit-fence-00063`.
    - Regression intent: avoid crash from double-setting `std::promise` during fence retirement.

- **Dependencies**
  - Vulkan API/types (`<vulkan/vulkan_core.h>`, `vk::Cmd*` wrappers).
  - VVL test framework and helpers:
    - `layer_validation_tests.h`
    - `descriptor_helper.h`
    - `pipeline_helper.h`
    - `shader_helper.h`
  - Test utilities/abstractions: `vkt::Buffer`, `vkt::Fence`, `OneOffDescriptorSet`, `CreatePipelineHelper`, `VkShaderObj`, `m_errorMonitor`.

- **Integration role**
  - Serves as a focused regression suite for previously reported undefined/crash behavior.
  - Validates robustness of validation-layer bookkeeping and error handling around intentionally invalid usage.

- **Risks**
  - Invalid pipeline creation can crash some drivers (explicitly noted); test mitigates by skipping when handle creation fails.
  - Uses “allowed failure” VUIDs to drive deeper paths; if validation behavior changes, test expectations may become brittle.
  - Relies on nuanced sequencing (`Submit`/`Wait`) that can be sensitive to backend/runtime differences.

- **Study notes**
  - These are negative-path stability tests, not correctness of valid app behavior.
  - The second test documents a specific lifecycle invariant: fence-associated async state must be reinitialized on enqueue.

