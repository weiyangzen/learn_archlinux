### `sources/graphics/vulkan-loader/tests/loader_phys_dev_inst_ext_tests.cpp` (chunk `chunk-c75c1c571c4f-00002-of-00002`)

**Purpose**
- This chunk stress-tests Vulkan loader dispatch behavior for **instance/physical-device extension functions** across mixed ICD capabilities.
- It verifies correct outcomes for:
  - `VK_KHR_get_display_properties2` (`vkGetDisplayPlaneCapabilities2KHR`)
  - `VK_EXT_acquire_drm_display` (`vkAcquireDrmDisplayEXT`, `vkGetDrmDisplayEXT`)
  - Cross-ICD heterogeneity in instance extensions vs per-physical-device extensions.

**Important symbols and configuration**
- Test cases:
  - `GetDispPlaneCaps2KHRMixed`
  - `AcquireDrmDisplayEXTNoSupport`, `AcquireDrmDisplayEXTNoICDSupport`, `AcquireDrmDisplayEXTInstanceAndICDSupport`, `AcquireDrmDisplayEXTMixed`
  - `GetDrmDisplayEXTNoSupport`, `GetDrmDisplayEXTNoICDSupport`, `GetDrmDisplayEXTInstanceAndICDSupport`, `GetDrmDisplayEXTMixed`
  - `DifferentInstanceExtensions`
  - `DifferentPhysicalDeviceExtensions`
- Repeated mixed topology setup:
  - 4 ICDs, device counts `{3,1,2,1}`, total 7 physical devices.
  - ICD 1 intentionally lacks newer API/extension support; others partially support target extensions.
- Key harness objects/helpers:
  - `FrameworkEnvironment`, `ManifestICD`, `InstWrapper`, `DebugUtilsLogger`
  - `FillInRandomICDInfo`, `FillInRandomDeviceProps`, `GenerateRandomDisplayPlaneCaps`, `GenerateRandomDisplays`
- Assertions check:
  - function pointer availability via `instance.load(...)`
  - `vkEnumeratePhysicalDevices` count/stability
  - return code behavior (`VK_SUCCESS` vs `VK_ERROR_EXTENSION_NOT_PRESENT`)
  - value forwarding consistency (`caps == caps2`, returned display handle matches seeded display).

**Dependencies**
- GoogleTest (`TEST`, `ASSERT_EQ`, `ASSERT_NE`, `ASSERT_GT`, `ASSERT_DEATH`, `ASSERT_FALSE`).
- Vulkan core + extension entry points and extension-name constants.
- Loader test framework abstractions (fake ICD manifests/devices and dispatch plumbing).

**Integration role**
- Acts as regression coverage for loader logic that must:
  - expose instance-level entry points when globally valid,
  - route calls to the ICD associated with a `VkPhysicalDevice`,
  - handle unsupported extension paths safely (error/null/death depending on function class and expectations),
  - avoid crashes for instance-extension functions even when only some physical devices effectively support behavior.

**Risks and edge cases highlighted**
- Device-to-ICD matching in mixed tests uses property tuple equality (API version/deviceID/type/driver/vendor); collisions are unlikely but theoretically possible with randomized fixtures.
- `ASSERT_DEATH` behavior can be platform/toolchain sensitive; these tests assume strict crash semantics for unsupported physical-device extension calls.
- Comments and behavior distinguish “no ICD support” from “ICD mix support”; subtle return-code expectations (`VK_ERROR_EXTENSION_NOT_PRESENT`) are easy to regress.
- This chunk begins mid-function (starts at `...isplayPlaneCapabilitiesKHR caps{}`), so one preceding test body is incomplete in this view.

**Study notes**
- Reuse pattern: matrix-based ICD/device capability modeling is central to validating loader dispatch correctness.
- Important conceptual split:
  - **Instance extensions**: entry points may be callable across all devices without crashing.
  - **Physical-device extensions**: calling unsupported-device paths is expected to fail hard in this test harness.
- Good reference chunk for understanding how the Vulkan loader test suite encodes mixed-driver interoperability guarantees.
