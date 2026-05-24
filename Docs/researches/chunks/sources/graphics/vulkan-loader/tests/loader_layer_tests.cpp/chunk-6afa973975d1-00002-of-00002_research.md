## CHUNK Notes: `sources/graphics/vulkan-loader/tests/loader_layer_tests.cpp` (chunk `...00002-of-00002`)

### Purpose
This chunk stress-tests Vulkan loader layer-resolution behavior, especially precedence between app-requested layers, environment filters, implicit/explicit/override manifests, and loader settings. It also validates layer-mediated mutation of physical device/device-group enumeration.

### Important symbols and configuration
- `FrameworkEnvironment`: test harness for synthetic ICDs, layers, manifests, loader settings, and debug capture.
- `InstWrapper` / `DeviceWrapper`: instance/device creation wrappers with expected-result checks (`CheckCreate(...)`) and query helpers.
- `EnvVarWrapper`: scoped env var mutation for precedence tests.
- Manifest builders:
  - `ManifestLayer::LayerDescription` (`set_name`, `set_lib_path`, `set_disable_environment`, `set_enable_environment`, `add_component_layer`, `add_blacklisted_layer`, `add_override_path`, `add_device_extension`)
  - `ManifestOptions` (`set_json_name`, `set_discovery_type(...)`)
- Loader env vars exercised:
  - `VK_INSTANCE_LAYERS`
  - `VK_LOADER_LAYERS_ENABLE`
  - `VK_LOADER_LAYERS_DISABLE`
  - `VK_LOADER_LAYERS_ALLOW`
  - `VK_LOADER_DISABLE_SELECT` (in one device-group test)
- Loader settings path:
  - `AppSpecificSettings` + `LoaderSettingsLayerConfiguration` with `control` in `{on, off, auto}` and `treat_as_implicit_manifest`.

### Dependencies visible in this chunk
- Vulkan API entrypoints and constants: `vkEnumeratePhysicalDevices`, `vkEnumeratePhysicalDeviceGroups`, `vkGetPhysicalDeviceProperties`, `VK_ERROR_LAYER_NOT_PRESENT`, `VK_ERROR_EXTENSION_NOT_PRESENT`, etc.
- GoogleTest macros (`TEST`, `ASSERT_*`, `EXPECT_*`).
- Test-layer binaries/macros such as `TEST_LAYER_PATH_EXPORT_VERSION_2`, `TEST_LAYER_WRAP_OBJECTS_3`.
- String/assert utilities: `string_eq`, `handle_assert_null`, `handle_assert_has_value`, debug log match helpers.

### Integration role
- Verifies loader policy contracts across multiple control planes:
  - App `create_info` layer requests.
  - Environment-based allow/enable/disable filters.
  - Per-layer conditional env controls (`enable_environment`, `disable_environment`).
  - Override/meta-layer composition behavior.
  - Loader settings file overrides (`on/off/auto`).
- Guards device-layer compatibility expectations:
  - Device-layer-only behavior should not inject unavailable extensions/functions unexpectedly.
  - Instance+device layer usage path validates expected function-pointer availability.
- Confirms loader can tolerate layer-driven topology changes:
  - Add/remove/reorder physical devices and groups while preserving correct `VK_INCOMPLETE` and count semantics.

### Key behavioral findings from tests in this chunk
- Disabling filters can suppress explicitly requested layers and produce `VK_ERROR_LAYER_NOT_PRESENT`.
- Missing entries in `VK_INSTANCE_LAYERS` log a warning but do not break loading of valid layers.
- Duplicate layer names in env vars are tolerated.
- Allow-filter tests assert `VK_LOADER_LAYERS_ALLOW` can override disable filtering for many scenarios.
- Layer-local `disable_environment` can still block implicit loading even when other global filters/settings attempt to enable it.
- Meta/override-layer interactions are explicitly tested for precedence and inclusion outcomes.

### Risks and edge cases highlighted
- Precedence complexity is high; regressions are likely when changing filter-order logic.
- Behavior differs between explicit vs implicit vs override/meta layers; easy to introduce inconsistent handling.
- Device-layer expectations are subtle (extensions/function pointers and error codes), so cross-path regressions may hide in only one creation mode.
- Physical-device/group mutation tests depend on exact counts and ordering assumptions, making them sensitive to platform-specific enumeration changes.

### Study notes
- Read these tests as a precedence matrix rather than isolated cases; many differ by one env var or `control` state.
- Debug-log assertions encode intended decision reasons (“forced enabled...”, “disabled because name matches filter...”) and are useful as behavioral spec.
- The `LayerPhysDeviceMod` block is effectively a contract test for loader enumeration robustness under layer-provided topology edits.
