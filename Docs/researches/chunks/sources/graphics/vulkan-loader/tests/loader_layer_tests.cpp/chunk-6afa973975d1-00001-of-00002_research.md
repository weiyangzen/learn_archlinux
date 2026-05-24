### `sources/graphics/vulkan-loader/tests/loader_layer_tests.cpp` (CHUNK `00001/00002`)

**Purpose**
- Large Vulkan loader regression suite focused on layer discovery, enable/disable policy, ordering, duplicate resolution, meta-layer behavior, and extension/function exposure.
- Validates behavior through both API results and loader debug-log text.

**Important symbols and configuration**
- `FrameworkEnvironment`: test harness that builds synthetic ICD/layer manifests, folders, env-vars, and fake devices.
- `ManifestLayer`, `ManifestOptions`, `ManifestICD`, `ManifestDiscoveryType`: declarative manifest construction for explicit/implicit/override-path scenarios.
- `InstWrapper`, `DeviceWrapper`: instance/device lifecycle helpers with validation (`CheckCreate`) and query helpers.
- `EnvVarWrapper`: central for toggling runtime policy (`VK_INSTANCE_LAYERS`, `VK_LAYER_PATH`, `VK_IMPLICIT_LAYER_PATH`, `VK_LOADER_LAYERS_ENABLE`, `VK_LOADER_LAYERS_DISABLE`, `VK_ADD_LAYER_PATH`, `VK_ADD_IMPLICIT_LAYER_PATH`, plus per-layer enable/disable vars).
- `DebugUtilsLogger` + `FillDebugUtilsCreateDetails`: captures loader decisions; many assertions depend on exact log substrings.
- Helper utilities:
  - `CheckLogForLayerString(...)`
  - `contains(std::vector<VkExtensionProperties>...)`
  - `contains(std::vector<VkLayerProperties>...)`
- Constant: `lunarg_meta_layer_name = "VK_LAYER_LUNARG_override"` used for override meta-layer tests.
- Special filter tokens/patterns under test: wildcards (`*prefix`, `suffix*`, `*substr*`), `*`, `~all~`, `~implicit~`, `~explicit~`.

**Dependencies**
- Test infra headers: `test_environment.h`, `util/test_defines.h`, `util/get_executable_path.h`.
- GoogleTest-style assertions/macros.
- Vulkan loader ABI/contracts (pre-instance functions, layer extension exposure, proc-addr behavior).
- Test-layer binaries via constants like `TEST_LAYER_PATH_EXPORT_VERSION_2`, `TEST_LAYER_WRAP_OBJECTS_*`.

**Integration role in repository**
- Acts as policy contract for loader behavior when multiple layer control mechanisms interact.
- Covers critical precedence rules:
  - Per-layer enable/disable env vars.
  - Global filter env vars (enable vs disable precedence).
  - Explicit vs implicit matching behavior.
  - Meta-layer component validation/blacklist/override-path security semantics.
- Protects against regressions in extension advertisement and function-pointer availability across instance/device boundaries.

**Key risk areas observed**
- Log-string coupling is brittle: wording changes can fail tests without behavior change.
- Many ordering assertions rely on deterministic manifest search order/path precedence.
- Duplicate-layer name handling is highly sensitive; subtle path-order changes can flip expected winner.
- Security/elevation behavior for override paths is complex and easy to regress.
- Death tests and function-pointer nullability checks can be platform/runtime fragile.
- File is very large and repetitive; maintenance risk for inconsistent updates across similar test matrices.

**Study notes**
- Best read by thematic blocks:
  - Implicit layer env-var gating and pre-instance interception.
  - Global enable/disable filters and wildcard semantics.
  - Duplicate-name resolution across discovery paths.
  - Meta-layer and override-layer correctness/security.
  - Explicit-layer pre-instance restrictions.
  - Instance/device extension propagation and proc-addr visibility.
- A practical approach is to build a precedence table from tests (source of truth for loader policy).
- This chunk ends mid-test (`EnvironLayerEnableDisableExplicitLayer`), so final cases and later sections are in chunk `00002/00002`.
