# Research: sources/graphics/vulkan-validation-layers/tests/device_profiles/min_core.json

Source group: `group-022097-2d0ce35a1dbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/device_profiles/max_core.json`

- **Purpose**: Defines a synthetic “maximum core” Vulkan device profile (`VP_MAX_CORE`) for tests, targeting API `1.4.304`, with broad feature/property enablement to exercise upper-bound validation paths.
- **Important symbols/config**:
  - Profile metadata: `$schema` (`profiles-0.8.0-latest.json`), `VP_MAX_CORE`, `capabilities: ["device"]`.
  - Feature blocks cover core + promoted feature structs (`VkPhysicalDeviceFeatures`, `Vulkan11/12/13/14Features`, and many extension-era feature structs) mostly set to `true`.
  - Property blocks include aggressive/high limits (many near `4294967000`), full sample-count support up to `VK_SAMPLE_COUNT_64_BIT`, large descriptor limits, wide subgroup/IDP capabilities.
  - Queue model: one family with `GRAPHICS|COMPUTE|TRANSFER`, `queueCount: 8`.
- **Dependencies**:
  - Khronos Vulkan Profiles JSON schema compatibility.
  - Vulkan validation/device-profile test harness that consumes this schema and maps keys to Vulkan struct chains.
- **Integration role**:
  - Acts as the “stress/high-capability” fixture paired with min profile, enabling tests for feature/property gating, limit checks, and compatibility logic across Vulkan versions.
- **Risks**:
  - Hardcoded schema/API versions can drift from tooling/spec updates.
  - Repeated values across promoted + legacy struct sections can become inconsistent during edits.
  - Very large sentinel-like numeric limits may hide edge bugs if tests assume realistic hardware ranges.
- **Study notes**:
  - Treat this as a contract for “everything-on” behavior.
  - Compare against `min_core.json` to understand which validation paths are expected to flip by capability.
  - Focus review on consistency between `VkPhysicalDeviceVulkanXX*` and corresponding legacy/extension property-feature structs.

### `sources/graphics/vulkan-validation-layers/tests/device_profiles/min_core.json`

- **Purpose**: Defines a synthetic “minimum core” Vulkan device profile (`VP_MIN_CORE`) for tests, targeting API `1.0.266`, with optional features mostly disabled and conservative limits.
- **Important symbols/config**:
  - Profile metadata: `$schema` (`profiles-0.8.0-latest.json`), `VP_MIN_CORE`, `capabilities: ["device"]`.
  - Only `VkPhysicalDeviceFeatures` is present in `features`, with optional toggles set `false`.
  - `VkPhysicalDeviceProperties.limits` reflects baseline-ish constraints: low descriptor counts, one viewport, no geometry/tessellation capacities, limited sample-count support.
  - Queue model: single universal family, `queueCount: 1`, reduced `timestampValidBits: 16`.
- **Dependencies**:
  - Same Vulkan Profiles schema and consuming test harness expectations as max profile.
- **Integration role**:
  - Serves as the “floor-capability” fixture for negative/guard-path validation, complementing max profile for boundary testing.
- **Risks**:
  - If Vulkan baseline expectations in tests evolve, this profile may under-spec or mismatch required minima.
  - Sparse/disabled optional capabilities can accidentally invalidate tests that now assume post-1.0 behavior.
- **Study notes**:
  - Use as reference for strict fallback behavior.
  - Diffing min vs max is the fastest way to map which checks are intended to be capability-conditional.
  - Keep API version (`1.0.266`) in mind when interpreting absence of later-version feature/property structs.

