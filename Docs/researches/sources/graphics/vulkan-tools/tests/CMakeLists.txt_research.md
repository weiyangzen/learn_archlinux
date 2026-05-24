# Research: sources/graphics/vulkan-tools/tests/CMakeLists.txt

Source group: `group-021974-93f2544fabf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/vulkan-tools/tests/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-tools/tests/CMakeLists.txt)
- **Purpose:** Defines test build and discovery for Vulkan-Tools, with platform-specific behavior (Android, Windows, MinGW).
- **Important symbols/configuration:**  
  - `if (ANDROID)`: runs a symbol-export check for `ANativeActivity_onCreate` in `vkcube` via `nm`, then exits early.  
  - `if (MINGW) return()`: disables tests entirely on MinGW.  
  - `find_package(GTest REQUIRED CONFIG QUIET)` and `find_package(VulkanLoader CONFIG)`.  
  - Test target `vulkan_tools_tests` with `main.cpp`, `test_common.h`, `icd/mock_icd_tests.cpp`.  
  - Compile defs: `MOCK_ICD_JSON_MANIFEST_PATH`, optional `GIT_BRANCH_NAME`/`GIT_TAG_INFO`, Win32 Vulkan/platform macros.  
  - `gtest_discover_tests(vulkan_tools_tests DISCOVERY_TIMEOUT 100)`.
- **Dependencies:** CMake, GTest, Vulkan headers/loader targets, `VkICD_mock_icd` target, optional `nm` on Android.
- **Integration role:** Central wiring point connecting test sources, Vulkan loader artifacts, mock ICD manifest path, and CTest/GTest discovery.
- **Risks:**  
  - `VulkanLoader` is not marked `REQUIRED`; failure may surface later at link time.  
  - Android symbol test is skipped if `nm` is missing (coverage gap).  
  - MinGW has no test coverage.  
  - Hardcoded MSVC runtime choice may conflict with parent project CRT policy.
- **Study notes:** Understand where `VkICD_mock_icd` is declared and inspect `icd/mock_icd_tests.cpp` to see how `MOCK_ICD_JSON_MANIFEST_PATH` is consumed.

## [sources/graphics/vulkan-tools/tests/README.md](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-tools/tests/README.md)
- **Purpose:** Manual runbook for Android execution of `vkcube` and `vulkaninfo`.
- **Important symbols/configuration:**  
  - `vkcube`: install and launch APK package `com.example.VkCube/android.app.NativeActivity`.  
  - `vulkaninfo`: built via `scripts/android.py`, pushed to `/data/local/tmp`, run with `--json --output`.
- **Dependencies:** `adb`, Android device/debug bridge access, built artifacts under `build-android`, project script `scripts/android.py`.
- **Integration role:** Operational companion to tests/build; enables manual validation on Android where host-side automated tests differ.
- **Risks:** Package name/path assumptions may drift; commands are procedural and not CI-enforced.
- **Study notes:** Treat as environment recipe; verify command paths against current build layout before reuse.

## [sources/graphics/vulkan-tools/tests/main.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-tools/tests/main.cpp)
- **Purpose:** Custom GoogleTest entry point for the `vulkan_tools_tests` binary.
- **Important symbols/configuration:** `::testing::InitGoogleTest(&argc, argv);` and `RUN_ALL_TESTS();`.
- **Dependencies:** `gtest/gtest.h`; optional `<crtdbg.h>` include for Windows debug builds.
- **Integration role:** Provides executable `main` for CMake test target and test discovery.
- **Risks:** Minimal; custom `main` means any future global test init/teardown must be added here explicitly.
- **Study notes:** No test logic here; behavior is entirely in linked test translation units.

## [sources/graphics/vulkan-tools/tests/test_common.h](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-tools/tests/test_common.h)
- **Purpose:** Shared test header with common includes and cross-platform env-var helper.
- **Important symbols/configuration:** `set_environment_var(const char* name, const char* value)` uses `SetEnvironmentVariable` on Windows and `setenv(..., 1)` elsewhere.
- **Dependencies:** GTest, Vulkan C headers (`vulkan/vulkan.h`), platform headers (`windows.h` or POSIX `setenv` via `<stdlib.h>`).
- **Integration role:** Convenience layer likely reused by test files (including mock ICD tests) for environment-driven Vulkan loader behavior.
- **Risks:** Return semantics differ by platform (`BOOL` vs POSIX `0/-1`) though both exposed as `int`; callers must not assume identical conventions beyond success/failure.
- **Study notes:** Check calling sites to confirm success checks are portable and to identify which env vars drive test scenarios.

