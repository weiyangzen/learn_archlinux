## `sources/graphics/vulkan-loader/loader/loader.c` (chunk `262144-396893`)

### Purpose in this chunk
This chunk is the loader’s core “terminator-side” control path for:
- Validating requested layers/extensions.
- Creating per-ICD instances/devices with filtered extension sets.
- Enumerating and normalizing physical devices/groups across multiple ICDs.
- Applying loader settings and env-var based filtering/sorting.
- Bridging Vulkan API-version/extension mismatches (limited emulation/fallback logic).

### Important symbols and configuration
- Instance/device validation:
  - `loader_validate_layers`
  - `loader_validate_instance_extensions`
  - `loader_validate_device_extensions`
- Instance/device terminators:
  - `terminator_CreateInstance`
  - `terminator_DestroyInstance`
  - `terminator_CreateDevice`
- Physical device plumbing:
  - `setup_loader_term_phys_devs`
  - `setup_loader_tramp_phys_devs`
  - `terminator_EnumeratePhysicalDevices`
  - `unload_drivers_without_physical_devices`
- Physical device groups:
  - `terminator_EnumeratePhysicalDeviceGroups`
  - `setup_loader_tramp_phys_dev_groups`
- Settings/env filters:
  - `loader_apply_settings_device_configurations`
  - `loader_filter_enumerated_physical_device`
  - `loader_filter_enumerated_physical_device_groups`
  - `is_linux_sort_enabled` (`LOADER_ENABLE_LINUX_SORT`)
- Utility:
  - `vk_string_validate`
  - `terminator_EnumerateInstanceExtensionProperties`
  - `terminator_EnumerateInstanceLayerProperties`
  - `get_device_driver_id`

Key env/config toggles seen:
- `VK_LOADER_DISABLE_INST_EXT_FILTER`
- `ENABLED_LAYERS_ENV`
- `VK_LOADER_DISABLE_SELECT`
- Loader settings gates: `settings_active`, `layer_configurations_active`, `device_configurations_active`.

### Dependencies and interactions
- Heavy dependence on ICD dispatch tables (`icd_term->dispatch.*`), especially:
  - `CreateInstance`, `CreateDevice`
  - `EnumeratePhysicalDevices`, `EnumeratePhysicalDeviceGroups(_KHR)`
  - `Enumerate*ExtensionProperties`
  - `GetPhysicalDeviceProperties(2)(_KHR)`
- Uses loader-managed memory helpers:
  - `loader_stack_alloc` for transient buffers.
  - `loader_instance_heap_alloc/calloc/free` for persistent arrays.
- Uses loader list/scan helpers:
  - layer/ICD scanning, extension list merge/dedupe, enabled-extension bookkeeping.
- Uses platform-conditional paths:
  - Linux sorting (`LOADER_ENABLE_LINUX_SORT`).
  - Windows sorted adapter path.

### Integration role
This chunk is the “normalization boundary” between app-facing Vulkan handles and per-driver handles:
- Filters app requests per-ICD capabilities.
- Rewrites/restores `pNext` chains when translating device-group physical devices.
- Keeps stable loader wrapper objects across re-enumerations (important for handle identity/lifetime expectations).
- Aggregates multi-ICD device/group views and applies policy (settings/env filtering/order).

### Risks and edge cases
- Complex ownership/lifetime paths with partial-copy reuse are OOM-sensitive; code has explicit double-free avoidance, but maintenance risk is high.
- `pNext` mutation/restoration around `VkDeviceGroupDeviceCreateInfo` is delicate; early-return paths must preserve caller-visible consistency.
- Emulation path intentionally leaves unknown `pNext` structs in chain; ICDs intolerant of unknown structs may still fail.
- Extension/layer filtering behavior changes via env vars and settings can create hard-to-debug differences across environments.
- Potential logging defect: in missing-device warning path, `driver_uuid_str` appears generated from `current_deviceUUID` instead of `current_driverUUID` (observed in this chunk).
- Portability flag check uses `(flags & BIT) == 1`; correctness relies on bit value semantics.

### Study notes
- Trace `terminator_CreateInstance` and `terminator_CreateDevice` first; they explain most policy and compatibility behavior.
- Then follow `setup_loader_term_phys_devs` and `terminator_EnumeratePhysicalDeviceGroups` to understand multi-ICD aggregation and reuse strategy.
- Keep a map of “loader handle vs ICD handle” conversions; many functions are about preserving that boundary correctly.
- For debugging field issues, capture env vars + loader settings + enabled layers/extensions together; behavior is highly policy-driven.
