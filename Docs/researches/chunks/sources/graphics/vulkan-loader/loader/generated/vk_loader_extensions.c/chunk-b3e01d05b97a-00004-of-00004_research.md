## `sources/graphics/vulkan-loader/loader/generated/vk_loader_extensions.c` (chunk `...00004-of-00004`)

### Purpose
This chunk is the tail of generated Vulkan loader extension plumbing. It does four main things:
1. Finishes a large name-based dispatch resolver (`if (!strcmp("vk...", name)) { *addr = ...; return true; }`) for many device/instance extension commands.
2. Populates instance extension enable flags via `fill_out_enabled_instance_extensions(...)`.
3. Defines `get_extension_device_proc_terminator(...)` for device commands that must be wrapped by loader terminators.
4. Defines static loader metadata tables: `instance_disp` (instance terminator dispatch table) and `LOADER_INSTANCE_EXTENSIONS` (allowed instance extension names list).

### Important symbols / configuration
- Function-pointer resolution pattern:
  - `*addr = (void *)SomeFunction; return true;`
  - Returns `false` if no name matched.
- Conditional compilation gates:
  - Platform macros: `VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_ANDROID_KHR`, `VK_USE_PLATFORM_FUCHSIA`, `VK_USE_PLATFORM_METAL_EXT`, `VK_USE_PLATFORM_OHOS`, `VK_USE_PLATFORM_UBM_SEC`, etc.
  - Beta API gate: `VK_ENABLE_BETA_EXTENSIONS`.
- Runtime extension enable checks for selected entries:
  - Example pattern: `ptr_instance->enabled_extensions.ext_acquire_drm_display == 1 ? fn : NULL`
  - Similar gating for `ohos_surface`, `sec_ubm_surface`.
- `fill_out_enabled_instance_extensions(...)`:
  - Maps extension name strings to bit/flag fields in `loader_instance_extension_enable_list`.
- `get_extension_device_proc_terminator(...)`:
  - Handles only `vk*` names (`name[0]=='v' && name[1]=='k'`), strips prefix, then checks known wrapped commands.
  - Uses `dev->driver_extensions.*_enabled` to decide if terminator function should be exposed.
- `instance_disp`:
  - Static `VkLayerInstanceDispatchTable` mapping core/extension instance calls to `terminator_*` functions.
- `LOADER_INSTANCE_EXTENSIONS`:
  - Null-terminated whitelist of instance extensions the loader reports/permits.

### Dependencies
- C runtime: `strcmp`.
- Vulkan types/macros: `PFN_vkVoidFunction`, `VkLayerInstanceDispatchTable`, `VK_*_EXTENSION_NAME`.
- Loader internals:
  - `struct loader_device` (`driver_extensions` flags),
  - `struct loader_instance_extension_enable_list`,
  - terminator function implementations (`terminator_*`),
  - extension command stubs/wrappers referenced in `*addr` assignments.

### Integration role
This file is generated glue between:
- Vulkan extension string APIs (`vkGet*ProcAddr` behavior),
- loader runtime feature/extension state,
- and actual callable function pointers/terminators.
It is central to correct extension discoverability and call routing across platforms and optional features.

### Risks / maintenance concerns
- Generation drift risk: if Vulkan XML/spec changes but generated code isn’t refreshed, mappings can become incomplete or incorrect.
- Gating inconsistency risk: some commands are compile-time gated, some runtime gated; wrong gate choice can expose unavailable commands or hide valid ones.
- Silent NULL exposure: gated entries return `true` with `*addr = NULL` in some paths; callers must handle this correctly.
- Linear `strcmp` chain is large; correctness is prioritized over lookup speed, but it increases audit complexity.
- Cross-platform fragility: build macro set must match target platform capabilities.

### Study notes
- Read this chunk as part of a generated dispatch pipeline, not hand-authored logic.
- To debug missing extension entry points, inspect in order:
  1. compile-time macro gate,
  2. runtime enabled flag population (`fill_out_enabled_instance_extensions`),
  3. dispatch resolver entry,
  4. terminator table (`get_extension_device_proc_terminator` / `instance_disp`),
  5. whitelist filtering (`LOADER_INSTANCE_EXTENSIONS`).
