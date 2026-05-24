# Research: sources/graphics/vulkan-loader/loader/wsi.h

Source group: `group-021919-6c93d231292d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/loader/wsi.c`

**Purpose**
- Implements Vulkan loader WSI handling: surface creation/destruction, swapchain/display entrypoints, and trampoline/terminator split across many instance/device extensions.
- Bridges app-facing `VkSurfaceKHR` handles to ICD-specific surfaces, including lazy per-ICD surface creation.

**Important symbols/configuration**
- `ICD_VER_SUPPORTS_ICD_SURFACE_KHR` (`3`): gate for ICDs that can consume loader-managed wrapped surfaces.
- `wsi_unwrap_icd_surface(...)`: core unwrapping/lazy-create path; dispatches platform-specific `Create*Surface*` based on `VkIcdSurface.base.platform`.
- `wsi_unsupported_instance_extension(...)`: compile-time filtering of WSI extensions absent from current build flags.
- Surface lifecycle helpers:
  - `allocate_icd_surface_struct(...)`
  - `copy_surface_create_info(...)` (whitelisted `sType` chain copy)
  - `cleanup_surface_creation(...)`
- Emulation paths for newer APIs when ICD only has older entrypoints:
  - `terminator_Get*...2KHR` variants
  - `emulate_VK_KHR_surface_maintenance1(...)`
- `wsi_swapchain_instance_gpa(...)`: name-to-function resolver with extension/build gating.
- Heavy compile-time platform gating (`VK_USE_PLATFORM_*`) controls which APIs/surface unions exist.

**Dependencies**
- Vulkan ICD ABI/types (`<vulkan/vk_icd.h>`), loader internals (`loader.h`, `allocation.h`, `log.h`, `stack_allocation.h`, `vk_loader_platform.h`, `wsi.h`).
- Internal objects/dispatch tables: `loader_instance`, `loader_icd_term`, `loader_physical_device_term`, `loader_device`, global `loader_lock`.

**Integration role**
- Central compatibility layer between app/layers and heterogeneous ICD capabilities.
- Preserves behavior for old ICD interfaces while enabling modern extensions through emulation and pNext handling.
- Ensures extension enablement checks happen in loader terminators before ICD calls.

**Risks / review hotspots**
- High branch/feature-flag complexity; easy for platform-specific regressions.
- `copy_surface_create_info` rejects unknown `pNext` structs (`VK_ERROR_EXTENSION_NOT_PRESENT`), so new extension structs require explicit plumbing.
- Emulation paths may silently ignore unknown `pNext` output structures (warn + partial fill).
- Several unsupported-driver paths return `VK_SUCCESS` with zeroed outputs; can hide capability/config mistakes.
- Inconsistency worth auditing: `terminator_CreateAndroidSurfaceKHR` checks `khr_display` instead of `khr_android_surface`.
- Condition in `terminator_CreateSharedSwapchainsKHR` (`if (NULL != icd_term->surface_list.list) ... "No VkSurfaceKHR objects were created"`) looks suspicious and should be validated.

**Study notes**
- Pattern repeats: trampoline validates unwrap/dispatch access; terminator enforces extension contracts + ICD fallback/emulation.
- For adding a new WSI platform: update `VkIcdSurface` union, create terminator/trampoline pair, add unwrapping switch case, GPA exposure, and build-flag guards.

---

## `sources/graphics/vulkan-loader/loader/wsi.h`

**Purpose**
- Public/internal header for loader WSI module: surface wrapper struct definition and terminator/helper declarations.

**Important symbols/configuration**
- `VkIcdSurface`:
  - Union of platform-specific `VkIcdSurface*` structs plus `display` and `headless`.
  - ABI-preserving layout for old ICD interface behavior (drivers dereference `VkSurfaceKHR` as surface struct).
  - Metadata fields: `base_size`, `platform_size`, `non_platform_offset`, `entire_size`, `surface_index`.
  - Allocation callback snapshot (`callbacks_valid`, `callbacks`) and full copied create-info chain (`create_info`).
- Declares `wsi_unwrap_icd_surface`, `wsi_swapchain_instance_gpa`, `wsi_unsupported_instance_extension`.
- Declares all WSI/display/swapchain terminators, gated by `VK_USE_PLATFORM_*` macros.

**Dependencies**
- `loader_common.h` (core loader types/macros/platform typedefs).
- Compile-time platform macro set must match C implementation to avoid missing declarations.

**Integration role**
- Contract surface between WSI implementation and broader loader dispatch/terminator registration.
- Encodes the ABI and feature matrix expectations used by `wsi.c`.

**Risks / study notes**
- Struct layout and conditional union members are ABI-sensitive; careless edits can break old ICD interoperability.
- Header and `wsi.c` must stay synchronized for platform guards and function prototypes.
- `create_info` chain strategy implies future extension support requires header/API updates plus `copy_surface_create_info` whitelist changes.

