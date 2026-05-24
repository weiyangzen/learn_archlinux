## CHUNK Notes — `sources/graphics/vulkan-loader/tests/loader_phys_dev_inst_ext_tests.cpp` (bytes 0–262144)

### Purpose
This chunk is a large conformance-style test suite for Vulkan loader behavior around **instance extensions that operate on physical devices**.  
It verifies function-pointer exposure, call routing, and fallback/emulation behavior across combinations of:
- instance extension enabled/disabled,
- ICD API version (1.0 vs 1.1),
- per-device extension support,
- implicit layer that alters reported API version.

### Important symbols / configuration
- Test scaffolding:
  - `FrameworkEnvironment`, `InstWrapper`, `DebugUtilsWrapper`, `CreateDebugUtilsMessenger`
  - `ManifestICD`, `ManifestLayer`, `Extension`
- Core setup constants/patterns:
  - `TEST_ICD_PATH_VERSION_2_EXPORT_ICD_GPDPA`
  - `VK_API_VERSION_1_0`, `VK_API_VERSION_1_1`
  - frequent extension toggles via `instance.create_info.add_extension(s)`
- Reusable random-data helpers:
  - `FillInRandomICDInfo`, `FillInRandomDeviceProps`, `FillInRandomFeatures`
  - `FillInRandomFormatProperties`, `FillInRandomImageFormatData`, `FillInRandomMemoryData`
  - `FillInRandomQueueFamilyData`, `FillInRandomSparseImageFormatData`
  - external-capability helpers (`FillInRandomExtMemoryData`, `FillInRandomExtSemData`, `FillInRandomExtFenceData`)
  - surface/display helpers (`FillInRandomSurfaceCapsData`, `FillInRandomSurfaceFormatsData`, `FillInRandomDisplayPropData`, etc.)
- Repeated test matrix archetypes per API:
  - `...NoSupport`
  - `...NoICDSupport`
  - `...InstanceAndICDSupport`
  - `...Simple` (including “app forgot 1.1/ext” + layer-upgrade path)
  - `...InstanceSupports11`
  - `...Mixed` (4 ICDs, 7 physical devices)

### Dependencies
- Depends on Vulkan loader test harness (`test_environment.h`) and mock ICD/layer infrastructure.
- Uses Vulkan KHR/core entrypoints and structure types heavily.
- Uses debug utils logging to assert fallback path markers (`"Emulating call in ICD"`).

### Integration role
This file is a regression net for loader dispatch behavior across many extension families:
- `VK_KHR_get_physical_device_properties2` related calls,
- external memory/semaphore/fence capability queries,
- surface capabilities/formats v2 paths (with headless surface),
- display and display-properties2 families (this chunk ends mid-section).

It ensures loader behavior remains stable when mixing legacy ICDs and newer instance/core expectations.

### Risks / weak spots
- Heavy use of `rand()` can reduce reproducibility/debuggability if failures occur.
- Highly repetitive copy/paste test bodies increase maintenance cost and typo risk.
- Some “Mixed” tests identify backing mock device by matching property tuples; random collisions are unlikely but theoretically possible.
- Several tests appear to rely on permissive mock validation of `sType`/struct equality semantics; strict real-world validation differences could be masked.

### Study notes
- The most valuable pattern is the **fallback validation via debug log** plus value-equivalence checks against legacy APIs.
- “Mixed” tests encode loader policy for unsupported ICDs:
  - sometimes zeroed structs/count=0,
  - sometimes explicit errors (e.g., display mode create path).
- This chunk is only partial (ends during `GetDispPlaneCaps2KHRInstanceAndICDSupport`), so final display-properties2 coverage continues in the next chunk.
