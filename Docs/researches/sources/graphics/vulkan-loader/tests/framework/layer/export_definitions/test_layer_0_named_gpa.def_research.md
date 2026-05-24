# Research: sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/test_layer_0_named_gpa.def

Source group: `group-021948-39a4da29d401`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/test_layer_0.def`
- **Purpose**: Windows module-definition file for a test layer representing an older/basic export surface (“export version 0”).
- **Important symbols/configuration**:
  - `LIBRARY test_layer_export_version_0`
  - Exports classic layer entrypoints: layer/extension enumeration + `vkGetInstanceProcAddr`/`vkGetDeviceProcAddr`.
- **Dependencies**:
  - Windows linker behavior for `.def` exports.
  - Matching C symbols implemented in the corresponding test layer source.
- **Integration role**:
  - Baseline test artifact for loader behavior when a layer exposes only the common legacy entrypoints.
- **Risks**:
  - Any symbol name mismatch breaks dynamic loading on Windows.
  - Export set may not satisfy tests expecting newer interface negotiation.
- **Study notes**:
  - Treat as the “control” export profile to compare against v1/v2 files.

## `sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/test_layer_0_named_gpa.def`
- **Purpose**: Variant of export version 0 using non-standardly named GPA/GDPA symbols.
- **Important symbols/configuration**:
  - `test_layer_GetInstanceProcAddr`
  - `test_layer_GetDeviceProcAddr`
  - Standard enumerate exports still present.
- **Dependencies**:
  - Test harness/manifest logic must know these alternate names; loader won’t discover them by Vulkan canonical names alone unless explicitly configured.
- **Integration role**:
  - Validates loader/test framework handling of explicitly named function entrypoints.
- **Risks**:
  - Misconfigured manifests cause unresolved layer function discovery.
- **Study notes**:
  - Compare with `test_layer_0.def` to isolate symbol-name resolution behavior.

## `sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/test_layer_1.def`
- **Purpose**: Export profile for “version 1” test behavior.
- **Important symbols/configuration**:
  - Same base exports as version 0 plus `test_override_vkGetInstanceProcAddr`.
- **Dependencies**:
  - Corresponding implementation must provide override hook.
- **Integration role**:
  - Exercises code paths where instance proc-addr resolution is overridden/intercepted.
- **Risks**:
  - Override semantics can mask baseline loader behavior if reused outside targeted tests.
- **Study notes**:
  - Key delta from v0 is the explicit override export.

## `sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/test_layer_2.def`
- **Purpose**: Richer/newer export profile (“version 2”) including loader-layer interface negotiation and pre-instance hooks.
- **Important symbols/configuration**:
  - Adds `vk_layerGetPhysicalDeviceProcAddr`
  - Adds `vkNegotiateLoaderLayerInterfaceVersion`
  - Adds pre-instance test hooks:
    - `test_preinst_vkEnumerateInstanceLayerProperties`
    - `test_preinst_vkEnumerateInstanceExtensionProperties`
    - `test_preinst_vkEnumerateInstanceVersion`
  - Includes `test_override_vkGetInstanceProcAddr`.
- **Dependencies**:
  - Loader support for negotiated layer interface.
  - Source implementation for all test-prefixed hooks.
- **Integration role**:
  - Primary artifact for testing modern loader-layer negotiation and pre-instance dispatch paths.
- **Risks**:
  - Negotiation/version mismatch can fail layer initialization.
  - Larger export surface increases chance of stale/missing symbol drift.
- **Study notes**:
  - This is the most feature-complete test export file in this set.

## `sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/test_layer_base.def`
- **Purpose**: Minimal/base export profile.
- **Important symbols/configuration**:
  - Only enumeration exports; no `vkGetInstanceProcAddr`/`vkGetDeviceProcAddr`.
- **Dependencies**:
  - Loader behavior for minimal/partial layer exports.
- **Integration role**:
  - Used to validate fallback/error handling with intentionally limited layer capability.
- **Risks**:
  - Not usable as a normal functional layer in flows requiring proc-addr dispatch.
- **Study notes**:
  - Useful negative/edge-case baseline.

## `sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/wrap_objects.def`
- **Purpose**: Export profile for object-wrapping layer tests.
- **Important symbols/configuration**:
  - Includes `vkGetInstanceProcAddr`, `vkGetDeviceProcAddr`
  - Includes instance/device extension enumeration
  - Includes `vk_layerGetPhysicalDeviceProcAddr` and `vkNegotiateLoaderLayerInterfaceVersion`
  - Notably omits `vkEnumerateDeviceLayerProperties`.
- **Dependencies**:
  - Wrapper-layer implementation and negotiated interface path.
- **Integration role**:
  - Supports tests that wrap/interpose Vulkan objects with modern loader-layer handshake.
- **Risks**:
  - Omitted exports can fail tests if assumptions differ across platforms/configs.
- **Study notes**:
  - Compare with `test_layer_2.def`: similar modern interface exports, different test focus.

## `sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/wrap_objects_1.def`
- **Purpose**: First named variant of wrap-objects export profile.
- **Important symbols/configuration**:
  - Export list matches `wrap_objects.def`; library name changes to `test_layer_wrap_objects_1`.
- **Dependencies**:
  - Separate binary/manifest identity for stacking/multi-layer scenarios.
- **Integration role**:
  - Enables tests requiring multiple distinguishable wrapping layers.
- **Risks**:
  - Drift between variants can create hard-to-trace test inconsistencies.
- **Study notes**:
  - Functionally same export surface as base wrap-objects file.

## `sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/wrap_objects_2.def`
- **Purpose**: Second named variant of wrap-objects layer exports.
- **Important symbols/configuration**:
  - Same exported symbols as `_1`; `LIBRARY test_layer_wrap_objects_2`.
- **Dependencies**:
  - Distinct artifact naming for multi-layer ordering/interposition tests.
- **Integration role**:
  - Used alongside other wrap variants to test chain behavior.
- **Risks**:
  - Copy-maintained files can diverge accidentally over time.
- **Study notes**:
  - Verify manifests/layer names align with this library token.

## `sources/graphics/vulkan-loader/tests/framework/layer/export_definitions/wrap_objects_3.def`
- **Purpose**: Third named variant of wrap-objects layer exports.
- **Important symbols/configuration**:
  - Same symbol set; `LIBRARY test_layer_wrap_objects_3`.
- **Dependencies**:
  - Same as other wrap-object variants; identity primarily via library name.
- **Integration role**:
  - Expands multi-layer chain test coverage (ordering, dispatch chaining, object wrapping depth).
- **Risks**:
  - Maintenance duplication; symbol parity across `_1/_2/_3` should be monitored.
- **Study notes**:
  - All wrap-object `.def` variants appear intentionally isomorphic except library identifier.

