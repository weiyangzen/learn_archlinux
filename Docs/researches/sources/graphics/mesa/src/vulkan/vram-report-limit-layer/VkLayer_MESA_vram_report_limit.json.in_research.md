# Research: sources/graphics/mesa/src/vulkan/vram-report-limit-layer/VkLayer_MESA_vram_report_limit.json.in

Source group: `group-021844-72898adaa062`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/vulkan/vram-report-limit-layer/.clang-format`
- **Purpose**: Local formatting policy for this layer directory, inheriting parent style with a few overrides.
- **Important configuration**:
  - `BasedOnStyle: InheritParentConfig`
  - `ColumnLimit: 80`
  - `AlignConsecutiveBitFields: Consecutive`
  - `BreakStringLiterals: false`
- **Dependencies**: Relies on parent `.clang-format` for all unspecified rules.
- **Integration role**: Keeps style consistent with Mesa while allowing tighter control for this component.
- **Risks**: Minimal runtime impact; only developer tooling/formatting drift risk if parent config changes.
- **Study notes**: Useful to understand why long string literals and bitfield declarations may appear formatted differently than neighboring modules.

## `sources/graphics/mesa/src/vulkan/vram-report-limit-layer/VkLayer_MESA_vram_report_limit.json.in`
- **Purpose**: Vulkan explicit-layer manifest template for `VK_LAYER_MESA_vram_report_limit`.
- **Important symbols/configuration**:
  - Layer name/type: `VK_LAYER_MESA_vram_report_limit`, `GLOBAL`
  - Loader hook: `vkNegotiateLoaderLayerInterfaceVersion`
  - API version declared: `1.4.303`
  - Runtime settings exposed:
    - `VK_VRAM_REPORT_LIMIT_DEVICE_ID` (`vendorID:deviceID` string selector)
    - `VK_VRAM_REPORT_LIMIT_HEAP_SIZE` (integer MiB override; `0` = no override)
  - `library_path` is substituted by Meson.
- **Dependencies**: Vulkan loader reads this manifest; Meson `configure_file` fills `@library_path@`.
- **Integration role**: Entry point that makes the shared object discoverable via `explicit_layer.d`.
- **Risks**:
  - Manifest/ABI drift if function names or API version become stale.
  - Misconfigured `library_path` breaks layer loading.
- **Study notes**: Settings schema maps directly to environment variable parsing in C source.

## `sources/graphics/mesa/src/vulkan/vram-report-limit-layer/meson.build`
- **Purpose**: Build/install definition for the VRAM report limit layer and manifest generation.
- **Important symbols/configuration**:
  - Builds shared library `VkLayer_MESA_vram_report_limit` from `vram_report_limit_layer.c`
  - Uses `gnu_symbol_visibility: 'hidden'`
  - Link hardening flags: `-Wl,-Bsymbolic-functions`, `-Wl,-z,relro`
  - Dependencies: `idep_vulkan_util`, `idep_mesautil`
  - Installs runtime manifest into `.../share/vulkan/explicit_layer.d`
  - Generates dev manifest with absolute `full_path()` and appends `VK_ADD_LAYER_PATH` in devenv.
- **Dependencies**: Mesa Meson infrastructure (`inc_*`, `no_override_init_args`, internal deps).
- **Integration role**: Connects source to deployable Vulkan layer artifact and development workflow.
- **Risks**:
  - Linux-centric `.so` naming/path assumptions.
  - If install paths differ from loader expectations, layer won’t be discoverable.
- **Study notes**: Dual-manifest pattern (runtime + dev) is key for local testing without install.

## `sources/graphics/mesa/src/vulkan/vram-report-limit-layer/vram_report_limit_layer.c`
- **Purpose**: Vulkan instance layer that overrides reported heap sizes (and scales memory budget) for selected physical devices.
- **Important symbols/configuration**:
  - Env vars:
    - `VK_VRAM_REPORT_LIMIT_HEAP_SIZE` (MiB; `0` means default/no change)
    - `VK_VRAM_REPORT_LIMIT_DEVICE_ID` (`vendor:device`)
  - Core state: `struct vram_report_limit_instance_data`
    - Dispatch tables (`vk_instance_dispatch_table`, `vk_physical_device_dispatch_table`)
    - `static_heap_size`
    - Active physical-device list with per-heap budget scale factors
  - Object mapping:
    - Global `hash_table_u64` from Vulkan handles to instance data
    - Guarded by `simple_mtx_t`
  - Hooks:
    - `CreateInstance`, `DestroyInstance`
    - `GetPhysicalDeviceMemoryProperties`
    - `GetPhysicalDeviceMemoryProperties2` (+ KHR alias)
    - `vkNegotiateLoaderLayerInterfaceVersion` advertises interface v2
- **Dependencies**:
  - Vulkan loader/layer ABI (`vk_layer.h`, `vkNegotiateLoaderLayerInterfaceVersion`)
  - Mesa util libs (`hash_table`, memory allocators, bit helpers, dispatch loaders, enum-to-string)
- **Integration role**:
  - Intercepts memory property queries after forwarding to underlying driver.
  - For selected device(s), sets heap sizes to static value and rescales `heapBudget` proportionally when budget struct is present.
  - Uses per-device ratios because same PCI IDs may still expose different heap layouts.
- **Risks**:
  - Global handle map lifecycle/threading correctness is critical; leaks/stale mappings would affect later calls.
  - Input validation logs “invalid or not set” together, which can be noisy/misleading in normal unset cases.
  - Potential off-by-one in heap loop condition: `if (i > memoryHeapCount) break;` likely intended `>=`.
  - Budget scaling assumes meaningful ratio for targeted heaps; extreme values may truncate via cast to `VkDeviceSize`.
- **Study notes**:
  - Read call chain around `vram_report_limit_tweak_memory_properties` to understand exact mutation points.
  - Track when active device set is empty: layer still loads but becomes pass-through except warnings.
  - `GetPhysicalDeviceMemoryProperties2` path is the richer path (budget-aware); older path only overwrites heap size.

