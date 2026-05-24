# Research: sources/graphics/vulkan-loader/loader/loader.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-loader/loader/loader.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-loader/loader/loader.c/chunk-4c4fd912425d-00001-of-00002_research.md` |
| 2 | 262144-396893 | `Docs/researches/chunks/sources/graphics/vulkan-loader/loader/loader.c/chunk-4c4fd912425d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4c4fd912425d-00001-of-00002`

## `sources/graphics/vulkan-loader/loader/loader.c` (chunk `0-262144`, partial file)

### Purpose
Core implementation file for Vulkan loader runtime behavior. In this chunk, it primarily handles:
- Global loader state/lifecycle init/shutdown.
- ICD and layer discovery from manifests, env vars, and direct-driver loading extensions.
- JSON manifest parsing/validation for both drivers and layers.
- Layer/meta-layer activation logic and filtering.
- Dispatch plumbing (`vkGet*ProcAddr` terminators, instance/device chain setup).

### Important symbols and configuration
- Global state:
  - `struct loader_struct loader`
  - `loader_lock`, `loader_preload_icd_lock`
  - `preloaded_icds`
  - `loader_disable_dynamic_library_unloading`
- Version helpers:
  - `loader_make_version`, `loader_make_full_version`, `loader_combine_version`, `loader_check_version_meets_required`
- Path/file helpers:
  - `normalize_path`, `combine_manifest_directory_and_library_path`, `loader_get_data_files`
- Layer/ICD parsing + scan:
  - `loader_read_layer_json`, `loader_add_layer_properties`, `loader_parse_icd_manifest`, `loader_icd_scan`, `loader_scan_for_layers`, `loader_scan_for_implicit_layers`
- Dispatch/chain entrypoints:
  - `loader_gpa_instance_terminator`, `loader_gpdpa_instance_terminator`, `loader_gpa_device_terminator`
  - `loader_create_instance_chain`
  - `loader_create_device_chain` (chunk ends mid-function)

Key env/config knobs in this chunk include:
- `VK_LOADER_DISABLE_DYNAMIC_LIBRARY_UNLOADING`
- `VK_LOADER_DISABLE_INST_EXT_FILTER`
- Driver discovery/filtering vars (`VK_DRIVER_FILES`, `VK_ICD_FILENAMES`, `VK_DRIVERS_SELECT`, `VK_DRIVERS_DISABLE`, additive vars)
- Layer path/filter vars (`VK_IMPLICIT_LAYER_PATH`, `VK_EXPLICIT_LAYER_PATH`, `VK_LAYERS_ENABLE`, `VK_LAYERS_DISABLE`, override-layer paths)
- Direct driver loading extension: `VK_LUNARG_direct_driver_loading`

### Dependencies
- Internal modules: allocation, stack allocation, JSON (`cJSON` wrappers), environment/settings handling, logging, platform abstraction, WSI filtering, generated extension tables (`vk_loader_extensions.c`).
- Platform APIs:
  - POSIX/Unix (`opendir/readdir`, `realpath`, `dladdr`)
  - Windows (`LoadLibrary/GetProcAddress`, `GetFullPathNameA`, `GetModuleFileNameW`, DXGI hooks)
  - Apple bundle lookup (CoreFoundation).
- Vulkan loader/driver ABI negotiation:
  - `vk_icdNegotiateLoaderICDInterfaceVersion`
  - `vkNegotiateLoaderLayerInterfaceVersion`

### Integration role
This is the control center between:
- Application requests (`vkCreateInstance`, `vkCreateDevice`, GPA/GDPA calls),
- Layer stack construction/ordering (explicit, implicit, meta, override),
- Driver enumeration and compatibility filtering,
- Final dispatch setup to layers and ICDs.

It enforces backward compatibility policy while still supporting newer interfaces (e.g., ICD interface v7+ behaviors and direct-driver loading).

### Risks / sharp edges
- Ownership-heavy memory patterns: many “takes ownership” helpers; incorrect caller assumptions can leak/free wrong buffers.
- Complex fallback branches for ICD/layer interface versions; easy regression point when changing compatibility logic.
- Recursive meta-layer validation/expansion has cycle handling, but remains subtle.
- Global mutable state + locks; ordering mistakes can introduce race/deadlock bugs.
- Path normalization and manifest search are cross-platform and high-fragility.
- Some compatibility hacks intentionally violate strict spec-era expectations (documented in comments), so behavior may surprise strict consumers.

### Study notes
- Good trace path:
  1. `loader_initialize`  
  2. `loader_icd_scan` / `loader_scan_for_layers`  
  3. `loader_enable_instance_layers`  
  4. `loader_create_instance_chain`  
  5. `loader_layer_create_device` -> `loader_create_device_chain`
- For chunk continuation, inspect the next chunk to complete `loader_create_device_chain` and downstream device dispatch finalization paths.

### Chunk 2: `chunk-4c4fd912425d-00002-of-00002`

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
