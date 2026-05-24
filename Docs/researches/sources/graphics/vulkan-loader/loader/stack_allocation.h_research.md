# Research: sources/graphics/vulkan-loader/loader/stack_allocation.h

Source group: `group-021916-06b54b39455c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/loader/settings.c`
- **Purpose**: Implements loader settings lifecycle for `vk_loader_settings.json`: discovery, JSON parsing, in-memory config state, global-state synchronization, layer/driver/device policy application, and logging behavior.
- **Important symbols/config**:
  - Global state: `global_loader_settings_lock`, `global_loader_settings`.
  - Parse/cleanup: `get_loader_settings`, `free_loader_settings`, `parse_layer_configurations`, `parse_additional_drivers`, `parse_device_configurations`.
  - Layer control semantics: `LOADER_SETTINGS_LAYER_CONTROL_*`, including sentinel `LOADER_SETTINGS_LAYER_UNORDERED_LAYER_LOCATION`.
  - Runtime integration hooks: `get_settings_layers`, `combine_settings_layers_with_regular_layers`, `enable_correct_layers_from_settings`, `loader_settings_get_additional_driver_files`, `loader_settings_should_use_driver_environment_variables`.
  - Platform path resolution: `get_unix_settings_path` (Unix), `windows_get_loader_settings_file_path` (Windows).
- **Dependencies**:
  - JSON: `cJSON`, loader JSON helpers (`loader_get_json`, `loader_parse_json_string*`, etc.).
  - Memory/thread/platform: `allocation.h`, `loader_instance_heap_*`, `loader_platform_thread_*`, file/env APIs.
  - Layer/driver plumbing from core loader (`loader_add_layer_properties`, `loader_add_meta_layer`, filters/env handling).
- **Integration role**:
  - Sits between static loader behavior and per-process/per-app policy from settings.
  - Determines effective layer ordering/enabling and additional ICD manifests before normal discovery flow completes.
  - Controls debug logging mask and can suppress default driver env-var selection when device configs are active.
- **Risks / notable quirks**:
  - `parse_additional_drivers` allocates with `sizeof(loader_settings_layer_configuration)` instead of driver struct size; likely over-allocation, usually harmless but suspicious and maintenance-risky.
  - Non-OOM parse failures for sections are often tolerated by caller (`get_loader_settings` only escalates OOM for some steps), so invalid config parts may fail quietly.
  - `should_skip_logging_global_messages` semantics appear inverted vs header comment wording.
  - Equality-check comment in `check_if_settings_are_equal` says “return true” for nulls, code returns `false`.
  - Global settings lock discipline is split across helper functions; call-site misuse could deadlock or read unlocked state.
- **Study notes**:
  - Trace full call chain from global entrypoints into `update_global_loader_settings` and `get_settings_layers`.
  - Verify schema expectations for `settings` vs `settings_array`, `app_keys`, and sentinel layer location behavior.
  - Review tests around partial-invalid settings and duplicate layer elimination logic.

## `sources/graphics/vulkan-loader/loader/settings.h`
- **Purpose**: Public contract for loader settings subsystem types and APIs.
- **Important symbols/config**:
  - Core enums/structs: `loader_settings_layer_control`, `loader_settings_*_configuration`, `loader_settings`.
  - Key API surface: `get_loader_settings`, `update_global_loader_settings`, `get_settings_layers`, `combine_settings_layers_with_regular_layers`, `enable_correct_layers_from_settings`, driver env-var gating.
  - Constant: `LOADER_SETTINGS_UNKNOWN_LAYERS_LOCATION`.
- **Dependencies**:
  - Vulkan core types (`vulkan_core.h`) and loader logging/platform abstractions.
- **Integration role**:
  - Defines how other loader modules query and apply settings-derived behavior.
- **Risks / quirks**:
  - `#define LOADER_SETTINGS_MAX_NAME_SIZE 256U;` includes a trailing semicolon, making macro use error-prone.
  - Some comments are stale/ambiguous relative to implementation behavior.
- **Study notes**:
  - Keep this header aligned with settings.c behavior; comment/API drift already exists.

## `sources/graphics/vulkan-loader/loader/stack_allocation.h`
- **Purpose**: Cross-platform macro wrapper for stack allocation (`alloca`/`_alloca`).
- **Important symbols/config**:
  - `loader_stack_alloc(size)` maps to platform-specific stack allocator.
  - Compile-time branching on `COMMON_UNIX_PLATFORMS`, `_WIN32`, `HAVE_ALLOCA_H`.
- **Dependencies**:
  - Platform config from `vk_loader_platform.h`; libc headers (`alloca.h`, `malloc.h`, `stdlib.h`).
- **Integration role**:
  - Used by hot-path emulation code (e.g., terminators) for temporary arrays without heap overhead.
- **Risks**:
  - Stack exhaustion risk for large/count-controlled allocations.
  - Fallback path only warns if unsupported platform; no safe heap fallback here.
- **Study notes**:
  - Audit caller-controlled allocation sizes where `loader_stack_alloc` is used.

## `sources/graphics/vulkan-loader/loader/terminator.c`
- **Purpose**: Implements Vulkan loader “terminator” dispatch functions, mostly pass-through to ICD dispatch table, plus emulation for newer APIs when ICD lacks newer entrypoints.
- **Important symbols/config**:
  - Terminators for physical-device queries (`terminator_GetPhysicalDevice*` variants).
  - Emulation selection pattern:
    - Prefer core 1.1+ function if app API supports.
    - Else use `KHR` alias if extension enabled.
    - Else emulate with 1.0 calls and conservative defaults/log warnings.
  - Uses `loader_stack_alloc` for temporary arrays in emulation (`QueueFamilyProperties2`, `SparseImageFormatProperties2`).
- **Dependencies**:
  - Loader core structs: `loader_physical_device_term`, `loader_icd_term`, dispatch tables, enabled extension flags.
  - Logging subsystem for diagnostics and emulation notices.
- **Integration role**:
  - Boundary between loader-layer chain and ICD; preserves API behavior across mixed driver capabilities.
  - Critical compatibility layer for older ICDs under newer app/API usage.
- **Risks / quirks**:
  - Emulation often ignores/zeros unsupported `pNext` structures; functionally safe but may surprise apps expecting richer data.
  - Potential stack-size risk from `loader_stack_alloc` with large property counts.
  - Visible snippet includes a suspicious allocation size expression in sparse format emulation (`sizeof(VkSparseImageMemoryRequirements)` for a `VkSparseImageFormatProperties*` buffer); merits direct code audit.
- **Study notes**:
  - Verify each emulation path against Vulkan spec-required behavior for unknown `pNext` handling and return codes.
  - Focus on count-query two-call patterns and memory sizing in stack allocations.

