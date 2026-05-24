### CHUNK: [sources/graphics/vulkan-loader/loader/generated/vk_loader_extensions.c](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-loader/loader/generated/vk_loader_extensions.c) (bytes 0–262144)

**Purpose**
- Generated Vulkan loader glue that builds and serves instance/device dispatch tables.
- Resolves core + extension function pointers from ICD (`vkGetInstanceProcAddr`/`vkGetDeviceProcAddr`) and exposes lookup functions used by trampolines/layers/terminators.
- Provides fallback error behavior for unresolved device extension calls.

**Important symbols / configuration**
- `vkDevExtError`: default stub for unknown device extension slots; logs and returns `VK_ERROR_EXTENSION_NOT_PRESENT`.
- `loader_icd_init_entries`: populates per-ICD instance dispatch; uses:
  - `LOOKUP_REQUIRED_GIPA` for mandatory Vulkan 1.0 entrypoints (fails init if missing).
  - `LOOKUP_GIPA` for optional/core-newer/extension entrypoints.
- `loader_init_device_dispatch_table`: initializes core device dispatch table and seeds unknown ext slots with `vkDevExtError`; enforces `DEVICE_DISP_TABLE_MAGIC_NUMBER`.
- `loader_init_device_extension_dispatch_table`: fills extension device table (very large surface area; includes KHR/EXT/NV/ARM/etc.).
- `loader_init_instance_core_dispatch_table` and `loader_init_instance_extension_dispatch_table`: instance-side equivalents.
- `init_extension_device_proc_terminator_dispatch`: builds terminator-specific function table based on enabled driver extensions.
- `loader_lookup_device_dispatch_table`: string-based resolver with API-version gates via `dev->should_ignore_device_commands_from_newer_version` and computed `api_version`.
- `loader_lookup_instance_dispatch_table` (partial in this chunk): string-based instance resolver.
- Compile-time guards: many `VK_USE_PLATFORM_*` and `VK_ENABLE_BETA_EXTENSIONS` blocks control symbol availability per platform/build.
- Runtime extension gates: e.g., `dev->layer_extensions.ext_debug_utils_enabled`, `dev->driver_extensions.khr_swapchain_enabled`.

**Dependencies**
- Internal loader headers: `loader.h`, `vk_loader_extensions.h`, `wsi.h`, `debug_utils.h`, `extension_manual.h`.
- Vulkan ICD header: `<vulkan/vk_icd.h>`.
- C runtime: `stdio.h`, `stdlib.h`, `string.h`.

**Integration role**
- This file is a core dispatch nexus between app-facing loader trampolines and ICD/layer implementations.
- It normalizes how Vulkan commands are exposed regardless of API version/extension/platform, and feeds both normal dispatch and terminator paths.
- Generator-driven structure implies upstream spec/registry updates flow here through `loader_extension_generator.py`.

**Risks**
- Generated-code drift risk: if generator logic or header structs change out of sync, dispatch fields/lookup names can silently misalign.
- Large linear `strcmp` lookup chains may add overhead for frequent symbol queries.
- Mixed compile-time and runtime gating can produce subtle null dispatch behavior if extension enable-state is inconsistent.
- `abort()` on bad dispatch magic is hard-fail behavior (diagnostically useful, operationally abrupt).
- Required 1.0 entrypoint absence causes ICD init failure; expected but important for compatibility debugging.

**Study notes**
- Treat this as generated truth; edits should target generator/templates, not this file.
- When debugging missing command behavior, trace three stages:
  1. init (`loader_icd_init_entries` / `loader_init_*dispatch_table`),
  2. enable flags (`layer_extensions` / `driver_extensions`),
  3. lookup path (`loader_lookup_*_dispatch_table` + API-version guard).
- Core vs extension aliasing (e.g., 1.x core and `KHR` variants) is intentionally duplicated; verify both callsites and enable conditions.
