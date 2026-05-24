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
