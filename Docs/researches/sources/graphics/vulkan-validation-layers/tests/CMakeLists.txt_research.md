# Research: sources/graphics/vulkan-validation-layers/tests/CMakeLists.txt

Source group: `group-022092-6b9cf9742f39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/CMakeLists.txt`

**Purpose**
- Defines how the Validation Layers test suite is built, linked, installed, and (optionally) auto-discovered by GoogleTest.
- Acts as the central manifest for the `vk_layer_validation_tests` target, including a very large set of unit test translation units.

**Important symbols / configuration**
- `SLANG_INSTALL_DIR`: gates Slang package discovery and per-target Slang setup/install (`configure_slang_for_target`, `install_slang_with_target`).
- `ANDROID` and `VVL_MOCK_ANDROID`: switch between desktop executable vs Android module, and allow mock Android-on-desktop test wiring.
- `VVL_SKIP_GTEST_DISCOVERY`: disables `gtest_discover_tests(...)` for cross-compile scenarios where host cannot execute target binary.
- Target names: `vk_layer_validation_tests`, dependency on `vvl`, link to `vk_test_framework`.

**Dependencies**
- Build-system: CMake + GoogleTest module (`include(GoogleTest)`).
- Internal targets/subdirs: `framework`, `stress`, `undefined`, `layers`, `icd`; plus `VkLayer_utils` mutations in mock Android mode.
- Runtime/packaging: Windows runtime DLL install via `$<TARGET_RUNTIME_DLLS:...>`.

**Integration role**
- Sits at the test root and orchestrates all test categories by source inclusion (`unit/*`, plus `vvl_utils/*` helpers).
- Bridges platform-specific paths: desktop, Android APK path (`add_subdirectory(android)`), and mock Android emulation path.
- Ensures IDE/source tree grouping via `source_group(...)`, helpful for large multi-file test maintenance.

**Risks / maintenance concerns**
- High churn/merge-conflict risk: single giant `target_sources(...)` list is a hotspot.
- Fragility from conditional paths: `VVL_MOCK_ANDROID` mutates shared `VkLayer_utils` compile defs/includes, which can affect unrelated builds if misused.
- Cross-compile CI instability if `gtest_discover_tests` is not disabled appropriately.
- Potential hidden dependency on custom Slang helper macros/functions defined elsewhere.

**Study notes**
- Treat this file as the authoritative test inventory and platform gate map.
- When adding tests, confirm source inclusion, platform expectations, and whether discovery/install behavior must change.
- For Android-related failures, inspect the `VVL_MOCK_ANDROID` branch and `tests/android/mock/README.md` coupling first.

---

## `sources/graphics/vulkan-validation-layers/tests/README.md`

**Purpose**
- Operational guide for building/running Validation Layer tests across Linux, Windows, Android, and macOS.
- Documents test philosophy (negative vs positive) and environment-layer setup patterns.

**Important symbols / configuration**
- Build flag: `-D BUILD_TESTS=ON`.
- Core env vars: `VK_LAYER_PATH`, `VK_DRIVER_FILES`, `VK_INSTANCE_LAYERS`, `LD_LIBRARY_PATH`.
- Implicit-layer control: `VK_LOADER_LAYERS_DISABLE` (example with OBS layer).
- Profiles/Test ICD flow vars: `VK_KHRONOS_PROFILES_*` set for capability simulation and logging behavior.

**Dependencies**
- GoogleTest runner arguments (`--gtest_filter`, device-index options).
- External components for advanced coverage: Vulkan SDK Profiles layer, VVL Test ICD (`tests/icd/VVL_Test_ICD.json`), optional MoltenVK on macOS.
- Android tooling: `adb`, APK install/start/logcat workflow.

**Integration role**
- Connects developer/CI execution habits to the CMake-defined test binary and auxiliary layers/drivers.
- Explains layer ordering constraints (validation before profiles) critical to realistic test behavior.
- Clarifies when Validation Layers tests are appropriate vs when Vulkan CTS is a better fit.

**Risks / gotchas**
- Layer ordering and path composition errors can silently invalidate test intent.
- Implicit layers can alter expected messages and cause false failures if not disabled.
- Mock/Test ICD use can mask real-driver behaviors; some tests must skip under mock conditions (`IsPlatformMockICD()` + `GTEST_SKIP()`).
- Documentation typos/ageing commands may require local verification (`android-intent.category.LAUNCH` appears likely typo-like).

**Study notes**
- Use this file as runbook, not as normative API behavior reference.
- For reproducible CI-like runs, prefer the documented Test ICD + Profiles setup and lock env vars explicitly.
- When debugging flaky tests, first diff environment variables and active layers rather than test code.

