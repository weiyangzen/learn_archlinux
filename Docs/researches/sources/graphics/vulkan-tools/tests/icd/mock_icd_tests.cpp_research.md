# Research: sources/graphics/vulkan-tools/tests/icd/mock_icd_tests.cpp

Source group: `group-021975-ab266f75ea58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-tools/tests/icd/mock_icd_tests.cpp`

### Purpose
Comprehensive GoogleTest coverage for the Vulkan loader + mock ICD path. It validates that a mock driver exposes stable, expected behavior across core init/lifecycle APIs, KHR/EXT/NV extension entrypoints, property queries, memory requirements, surface/swapchain paths, and a set of negative video-profile cases.

### Important Symbols / Configuration
- `setup_mock_icd_env_vars()`
  - Sets `VK_DRIVER_FILES=MOCK_ICD_JSON_MANIFEST_PATH` to force loader -> mock ICD.
  - Sets `VK_LOADER_LAYERS_DISABLE=~all~` to prevent layer interference.
- Fixture `class MockICD : public ::testing::Test`
  - `SetUp()` creates `VkInstance`, enumerates one `VkPhysicalDevice`, creates `VkDevice`, fetches queue.
  - `TearDown()` destroys device/instance.
- Helper `create_surface(...)`
  - Uses `vkCreateDisplayPlaneSurfaceKHR` for surface-based tests.
- High-value test groups:
  - Initialization/enumeration (`vkEnumerate*`, `vkCreate*`, queue family checks).
  - Memory/features/properties (`vkGetPhysicalDevice*`, `*2` variants, pNext-chain coverage).
  - Resource lifecycle (`BufferOperations`, `ImageOperations`, `SwapchainLifeCycle`).
  - Dynamic proc lookup (`vkGetDeviceProcAddr`, `vkGetInstanceProcAddr`) for many extensions.

### Dependencies
- `test_common.h` (provides env-var helper + test macros/context symbols).
- Vulkan headers/types/functions (`Vk*`, `VK_*` constants, function pointer typedefs).
- GoogleTest (`TEST_F`, `ASSERT_*`).
- Build-time metadata macros in assertions: `GIT_BRANCH_NAME`, `GIT_TAG_INFO`.
- Platform conditional path: `#if defined(WIN32)` for Win32 fence handle test.

### Integration Role
Acts as a contract test for mock ICD behavior used by Vulkan tools/loader tests:
- Verifies loader dispatch and extension function resolution.
- Validates canonical “known values” returned by mock ICD for capabilities/properties.
- Guards regression in query semantics (`count-then-fetch`, `*2` APIs, pNext propagation).
- Provides deterministic cross-feature smoke coverage without real GPU dependency.

### Risks / Fragility
- Very strict literal assertions (bitmasks, sizes, IDs, strings, queue flags): small mock ICD spec changes can cause broad test breakage.
- Heavy reliance on environment variables; polluted CI environment could invalidate assumptions.
- Some structs are zero-initialized without explicit `sType` in tests; if implementation becomes stricter, failures may appear.
- Extension availability is assumed in many dynamic-proc tests; mock ICD capability matrix changes will cascade failures.
- Platform variance: Win32-only branch and FD-based handle tests may behave differently across environments.

### Study Notes
- This file is effectively the expected-output ledger for mock ICD; read alongside mock ICD implementation to understand intended return values.
- The `vkGetPhysicalDeviceProperties2` test is especially useful: long pNext chain validates multi-struct property fill behavior.
- Negative-path video tests intentionally expect `VK_ERROR_VIDEO_PROFILE_CODEC_NOT_SUPPORTED_KHR`, showing unsupported codec handling is part of contract.
- Queue family/property and memory-requirement checks reveal the mock’s synthetic hardware model (counts, flags, heaps/types).

