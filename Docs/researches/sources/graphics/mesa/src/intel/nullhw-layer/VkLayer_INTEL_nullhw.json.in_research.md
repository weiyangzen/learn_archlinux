# Research: sources/graphics/mesa/src/intel/nullhw-layer/VkLayer_INTEL_nullhw.json.in

Source group: `group-021542-d116e52fe5c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/nullhw-layer/README`
- Purpose: documents this as a Vulkan layer that disables rendering/compute work (null hardware mode).
- Important symbols/configuration: activation via `VK_LOADER_LAYERS_ENABLE=VK_LAYER_INTEL_nullhw` before launching an app.
- Dependencies: relies on Vulkan loader honoring explicit layer enable env vars.
- Integration role: user/operator entry point; tells how to opt-in at runtime without app code changes.
- Risks: no caveats documented (scope, expected side effects, compatibility), so users may enable it unintentionally in normal runs.
- Study notes: confirms the layer is intended as a runtime diagnostic/testing tool, not a driver default.

## `sources/graphics/mesa/src/intel/nullhw-layer/VkLayer_INTEL_nullhw.json.in`
- Purpose: Vulkan layer manifest template consumed by build/install.
- Important symbols/configuration:  
  - `name`: `VK_LAYER_INTEL_nullhw`  
  - `type`: `GLOBAL`  
  - `library_path`: `@library_path@` (Meson-substituted)  
  - `api_version`: `1.1.73`  
  - `implementation_version`: `1`  
  - `description`: `INTEL NULL HW`
- Dependencies: Vulkan loader manifest schema `1.0.0`; Meson `configure_file` substitution.
- Integration role: binds loader-visible layer identity to the built shared object path.
- Risks: hard-coded `api_version` may age relative to newer loader/runtime stacks; wrong substituted `library_path` breaks layer loading.
- Study notes: `.in` form indicates both install-time and dev-time manifests are produced from one source.

## `sources/graphics/mesa/src/intel/nullhw-layer/intel_nullhw.c`
- Purpose: implements a Vulkan explicit layer that intercepts instance/device creation and enables Intel null-hardware override on created queues.
- Important symbols/configuration:
  - Data structs: `instance_data`, `device_data` with dispatch tables and handles.
  - Global object map: `vk_object_to_data` + `vk_object_to_data_mutex`; helpers `map_object`, `find_object_data`, `unmap_object`.
  - Loader chain parsing: `get_instance_chain_info`, `get_device_chain_info`.
  - Hooked entrypoints: `nullhw_CreateInstance`, `nullhw_DestroyInstance`, `nullhw_CreateDevice`, `nullhw_DestroyDevice`.
  - Queue override path: `device_override_queues` -> `override_queue` -> records `CmdSetPerformanceOverrideINTEL(...NULL_HARDWARE...)`, submits, waits idle.
  - Proc dispatch exports: `vkGetInstanceProcAddr`, `vkGetDeviceProcAddr`, `find_ptr`, `name_to_funcptr_map`.
  - Extension forcing: injects `VK_INTEL_performance_query` into device create extensions if missing.
- Dependencies:
  - Vulkan headers/layer ABI: `vulkan.h`, `vk_layer.h`.
  - Mesa util/runtime: hash table, mutex, macros, debug, dispatch-table loaders, enum-to-string utilities.
  - Intel extension command `CmdSetPerformanceOverrideINTEL`.
- Integration role:
  - Sits in Vulkan layer chain and forwards most calls to next layer/ICD via loaded dispatch tables.
  - Performs one-time-per-queue command submission during device init to enable null hardware behavior.
  - Maintains per-object layer state for dispatch routing.
- Risks:
  - Error handling is mostly log-only via `VK_CHECK`; failures in override path do not fail `vkCreateDevice`, so nullhw may be silently inactive.
  - `vkGetInstanceProcAddr` does not guard `instance == NULL` before dereferencing mapped data for non-hooked names; potential null dereference path.
  - Global map lifetime is never explicitly torn down; minor leak acceptable for process lifetime but notable.
  - Forcing `VK_INTEL_performance_query` can make device creation fail on unsupported stacks.
  - Override path does queue submit + `QueueWaitIdle` during device creation, which can affect startup cost and ordering expectations.
- Study notes:
  - This is a classic Vulkan layer trampoline/terminator pattern with minimal hooks and heavy reliance on loader `pNext` link-info contracts.
  - The core behavior is not “dropping draw calls in layer code”; it asks driver/extension to switch to null-hardware mode.

## `sources/graphics/mesa/src/intel/nullhw-layer/meson.build`
- Purpose: builds and installs the nullhw Vulkan layer shared library and manifests.
- Important symbols/configuration:
  - Target: shared library `VkLayer_INTEL_nullhw` from `intel_nullhw.c`.
  - Dependencies: `idep_vulkan_util`, `idep_mesautil`, `vulkan_wsi_deps`, `dep_dl`.
  - Link hardening/symbol behavior: `-Wl,-Bsymbolic-functions`, `-Wl,-z,relro`.
  - Manifest generation:
    - Installed manifest with `library_path = libVkLayer_INTEL_nullhw.so` to `.../vulkan/explicit_layer.d`.
    - Dev manifest `*_dev.json` with absolute full build path.
  - Dev environment wiring: appends `VK_ADD_LAYER_PATH` with current build dir.
- Dependencies: Meson configure/install flow and Vulkan loader’s explicit layer discovery dirs.
- Integration role: connects source to runtime-discoverable layer artifacts for both installed and in-build testing.
- Risks:
  - Runtime depends on correct loader search paths and installed `datadir`.
  - SONAME/path mismatches would break manifest->library resolution.
- Study notes:
  - Dual-manifest approach is useful: packaged runtime path plus direct build-tree testing without install.

