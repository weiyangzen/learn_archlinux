# Research: sources/gaming/wine/dlls/winevulkan/loader_thunks.h

Source group: `group-019760-1a81b237373d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winevulkan/Makefile.in`
- **Purpose**: Build definition for Wine’s Vulkan ICD module (`winevulkan.dll`) and its Unix side (`winevulkan.so`).
- **Important configuration/symbols**:
  - `MODULE = winevulkan.dll`, `UNIXLIB = winevulkan.so`, `IMPORTLIB = winevulkan`.
  - `IMPORTS = advapi32` (Win32 registry/service APIs used by loader registration code).
  - `UNIX_LIBS = -lwin32u $(PTHREAD_LIBS)` (bridge into Wine Unix layer + threading).
  - `VER_FILEDESCRIPTION_STR = "Wine Vulkan ICD"`.
  - `SOURCES`: `loader.c`, `loader_thunks.c`, `vulkan.c`, `vulkan_thunks.c`, `winevulkan.rc`.
- **Dependencies**: Wine build system conventions, Win32 import libs, Unix bridge libs.
- **Integration role**: Declares the compilation unit split between hand-written loader logic and generated thunk/dispatch code.
- **Risks**: Source list must stay in sync with generated files; missing/renamed generated files will break build.
- **Study notes**: This file is the map of module boundaries; it tells you where control-plane (`loader.c`) vs generated call-plane (`*_thunks*`) lives.

## `sources/gaming/wine/dlls/winevulkan/loader.c`
- **Purpose**: Core Vulkan ICD loader implementation for Wine; handles proc-address resolution, extension filtering, instance/device object wrapping, Unix-call bridging, and ICD registration.
- **Important symbols/configuration**:
  - `WINE_VULKAN_ICD_VERSION 4`: negotiated ICD interface version cap.
  - `vk_global_dispatch_table`: global Vulkan entrypoints available without instance.
  - `vkGetInstanceProcAddr`, `vkGetDeviceProcAddr`: central dispatch logic with extension-gated Win32-specific functions.
  - `get_device_proc_addr_instance_procs`: compatibility workaround toggled for `idTech` engine behavior.
  - `wine_vk_init_once()` + `UNIX_CALL(init, ...)`: one-time initialization into Unix backend.
  - `is_instance_extension_supported` / `is_device_extension_supported`: client-visible extension mask filtering.
  - `vkCreateInstance` / `vkCreateDevice`: allocate Wine-side wrapper objects with `VULKAN_ICD_MAGIC_VALUE`, call Unix backend, resize/retry instance physical-device array when needed.
  - Command pool/buffer lifetime helpers: `vkCreateCommandPool`, `vkDestroyCommandPool`, `vkAllocateCommandBuffers`, `vkFreeCommandBuffers` maintain local linked list bookkeeping.
  - Debug callback bridges: `call_vulkan_debug_report_callback`, `call_vulkan_debug_utils_callback` reconstruct callback payloads crossing boundary.
  - COM-style registration entrypoints: `DllRegisterServer`/`DllUnregisterServer` create/remove `winevulkan.json` and registry key under `HKLM\Software\Khronos\Vulkan\Drivers`.
- **Dependencies**:
  - Wine internals (`UNIX_CALL`, `__wine_init_unix_call`, `NtCallbackReturn`, `InitOnceExecuteOnce`, Wine debug macros/lists).
  - Vulkan loader/ABI types and extension structs.
  - Win32 APIs for DLL lifecycle, files, resources, registry.
- **Integration role**: Acts as Windows-facing ICD shim that translates/filters API surface and object lifetimes before delegating real execution to Unix-side Vulkan implementation.
- **Risks**:
  - Memory/lifetime complexity around wrapper allocation/free and command-buffer list maintenance.
  - Extension/proc resolution mismatches can cause hard-to-debug app incompatibility.
  - `idTech` workaround intentionally permits spec-undefined lookup behavior; future regressions possible.
  - Registration writes to system directory/HKLM and can fail due to permissions/environment.
- **Study notes**:
  - Read in flow order: init → proc address resolution → extension enumeration → object create/destroy paths.
  - Trace `UNIX_CALL(...)` pairs to corresponding thunk param structs for full cross-boundary behavior.
  - Compatibility behavior is explicit in comments; these comments are part of the design contract.

## `sources/gaming/wine/dlls/winevulkan/loader_thunks.h`
- **Purpose**: Auto-generated ABI contract for Wine Vulkan loader↔Unix bridge calls.
- **Important symbols/configuration**:
  - `enum unix_call`: numeric IDs for every bridged Vulkan operation plus init/availability probes.
  - Per-function `struct <vkFunction>_params`: marshaling layout for arguments, return values, handles, and alignment (`DECLSPEC_ALIGN(8)` for 64-bit-sensitive fields).
  - Header banner states generation from Khronos `vk.xml` and `video.xml`; manual edits are not intended.
- **Dependencies**:
  - Generated from upstream Vulkan registries (core + video extensions).
  - Consumed by thunk implementation files (`loader_thunks.c` and related dispatch code).
- **Integration role**: Defines stable wire-format between Windows-side ICD wrappers and Unix-side execution backend; effectively the RPC schema for Wine Vulkan calls.
- **Risks**:
  - Regeneration drift: if XML/spec updates and this header is stale, marshaling mismatches or missing entrypoints can occur.
  - ABI fragility: field ordering/alignment mistakes would break cross-boundary correctness.
  - Very large surface area increases maintenance/testing burden for extension churn.
- **Study notes**:
  - Treat this as generated interface, not business logic.
  - For behavior bugs, inspect paired thunk C implementation and caller wrappers in `loader.c`/`vulkan.c`.
  - The presence of many `KHR/EXT/NV/ARM/...` structs indicates wide extension coverage expectations.

