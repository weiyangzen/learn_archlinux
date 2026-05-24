# Research: sources/gaming/wine/libs/vkd3d/include/vkd3d_shader.h

Source group: `group-020256-0e2f1f17e0c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/vkd3d/include/vkd3d.h`

- **Purpose**: Public C API for `libvkd3d` (D3D12-on-Vulkan runtime layer): instance/device creation, D3D12↔Vulkan interop handles, root-signature helpers, queue interop, and image-backed resource creation.
- **Important symbols / configuration**
  - Chained-struct pattern via `type` + `next` (`vkd3d_instance_create_info`, `vkd3d_device_create_info`, etc.).
  - Version pinning with `enum vkd3d_api_version` and `vkd3d_application_info.api_version`.
  - Required vs optional Vulkan extensions split:
    - Required: `instance_extensions`, `device_extensions`.
    - Optional via chained structs: `vkd3d_optional_instance_extensions_info`, `vkd3d_optional_device_extensions_info`.
  - Queue interop lifecycle: `vkd3d_acquire_vk_queue()` / `vkd3d_release_vk_queue()` + `vkd3d_queue_signal_on_cpu()` ordering contract.
  - Resource import policy in `vkd3d_image_resource_create_info` with `VKD3D_RESOURCE_*_TRANSITION` flags and `present_state` semantics.
- **Dependencies**
  - Includes `vkd3d_types.h`; optionally Win32/D3D12 headers and Vulkan header (`wine/vulkan.h`).
  - Uses COM/D3D types (`ID3D12Device`, `IUnknown`, `ID3DBlob`, `HRESULT`, `LUID`) and Vulkan objects (`VkInstance`, `VkDevice`, `VkQueue`, etc.).
- **Integration role**
  - Core bridge layer consumed by apps/compat layers that need native D3D12 interface while accessing underlying Vulkan objects.
  - Supports both static link and dynamic loading via `PFN_vkd3d_*` typedef set.
- **Risks**
  - Misconfigured chain (`type`, `next`) silently breaks feature activation.
  - Queue lock is non-reentrant; misuse can deadlock/stall submission order.
  - `VKD3D_VULKAN_DEVICE` environment override can invalidate expected adapter selection.
  - Wrong `present_state` mapping can cause invalid image layouts at present/copy boundaries.
- **Study notes**
  - Trace all `\since` tags to map ABI growth (1.0→2.0).
  - Follow call pairs with ownership/locking semantics (`*_incref/decref`, acquire/release).
  - Compare required/optional extension handling with runtime capability checks in implementation.

---

## `sources/gaming/wine/libs/vkd3d/include/vkd3d_shader.h`

- **Purpose**: Very broad public API for `libvkd3d-shader`: compile/transform/scan shader code, parse/serialize DXBC, root signature handling, reflection-like metadata, and shader interface remapping for multiple backends (not just Vulkan).
- **Important symbols / configuration**
  - Central compile contract: `vkd3d_shader_compile_info` (`source`, `source_type`, `target_type`, options, log level) + extensible `next` chain.
  - Major extension structs:
    - Interface/binding control: `vkd3d_shader_interface_info`, `vkd3d_shader_descriptor_offset_info`.
    - SPIR-V target behavior: `vkd3d_shader_spirv_target_info`, `..._domain_shader_target_info`.
    - Source preprocessing/HLSL specifics: `vkd3d_shader_preprocess_info`, `vkd3d_shader_hlsl_source_info`.
    - Scan outputs: descriptor/signature/combined-sampler/tessellation/threadgroup/denormal structs.
  - Extensive enums for compatibility knobs (`compile_option_*`, parameter/fog/precision/system-value enums, root-signature 1.0/1.1 models).
  - Memory lifecycle APIs are explicit (`free_messages`, `free_shader_code`, `free_*scan*`, `free_root_signature`, etc.).
- **Dependencies**
  - C std types + `vkd3d_types.h`.
  - No hard include of D3D12/Vulkan headers here; uses library-defined enums/structs for cross-backend shader tooling.
- **Integration role**
  - Compiler/translator/reflection front-end used by vkd3d runtime and tooling paths that need DXBC/DXIL/HLSL transformations or metadata extraction.
  - Enables backend-specific binding model adaptation (descriptor sets, combined samplers, push constants, varying remaps).
- **Risks**
  - High API surface + chained optional structs increases misconfiguration risk (wrong `type`, unsupported combinations ignored).
  - Some outputs reference input blob memory; lifetime mistakes can produce use-after-free patterns.
  - Behavior can vary by target backend/features/options; scans with `TARGET_NONE` vs concrete target may differ.
  - Header inconsistency risk: `PFN_vkd3d_shader_preprocess` typedef is declared `void` while function prototype returns `int` (likely bug/ABI footgun for dynamic loading users).
- **Study notes**
  - Build a matrix: `(source_type, target_type) × supported chained structs`.
  - Track “input-only vs output-populated” chained structs to avoid ownership mistakes.
  - Validate all dynamic-loader typedefs against exported prototypes before use.

---

## `sources/gaming/wine/libs/vkd3d/include/vkd3d_types.h`

- **Purpose**: Shared foundational types/macros across vkd3d libraries.
- **Important symbols / configuration**
  - `VKD3D_FORCE_32_BIT_ENUM(name)` ensures enum storage width/ABI stability.
  - `enum vkd3d_result` provides cross-library status model (`VKD3D_OK`, negative error space, `VKD3D_FALSE`).
  - `PFN_vkd3d_log` callback type for unified logging hooks.
  - Import/export visibility macros: `VKD3D_IMPORT`, `VKD3D_EXPORT` (GCC visibility on non-Windows).
- **Dependencies**
  - Only `<stdarg.h>` and C/C++ linkage guards; intentionally minimal.
- **Integration role**
  - ABI glue header included by `vkd3d.h` and `vkd3d_shader.h`; standardizes return codes and symbol visibility.
- **Risks**
  - Mixing `HRESULT`-style APIs and `vkd3d_result` APIs requires careful error-path normalization in callers.
  - Visibility macro behavior varies by toolchain; packaging/build flags can affect symbol exports.
- **Study notes**
  - Keep a conversion table between `vkd3d_result` and caller-facing error handling conventions.
  - Confirm compilation units define export macros consistently (`LIBVKD3D_*_SOURCE` families elsewhere).

---

## `sources/gaming/wine/libs/vkd3d/include/vkd3d_utils.h`

- **Purpose**: Utility/compat wrapper API (`libvkd3d-utils`) to ease porting D3D12/D3DCompiler workflows onto vkd3d.
- **Important symbols / configuration**
  - API version control macro: `VKD3D_UTILS_API_VERSION` defaults to `VKD3D_API_VERSION_1_0`.
  - Convenience macro redirect:
    - `D3D12CreateDevice(...)` mapped to `D3D12CreateDeviceVKD3D(..., VKD3D_UTILS_API_VERSION)`.
  - Event helpers (`vkd3d_create_event`, wait/signal/destroy) and wait constants (`VKD3D_WAIT_*`, `VKD3D_INFINITE`).
  - D3DCompiler-like surface (`D3DCompile*`, `D3DPreprocess`, `D3DDisassemble`, `D3DReflect`, blob/signature helpers).
  - Logging bridge: `vkd3d_utils_set_log_callback()` cascades to `libvkd3d` and `libvkd3d-shader`.
- **Dependencies**
  - Includes `vkd3d.h` and `<d3dcompiler.h>`.
  - Uses Win32 calling conventions/types (`WINAPI`, `HRESULT`, `ID3DBlob`, `ID3DInclude`, etc.).
- **Integration role**
  - Drop-in-ish compatibility layer for apps/tools expecting D3DCompiler/D3D12 entry points while targeting vkd3d stack.
  - Bridges app code to both runtime (`vkd3d`) and shader toolchain (`vkd3d-shader`) through familiar API names.
- **Risks**
  - Macro substitution of `D3D12CreateDevice` can surprise code expecting native signature or custom overload patterns.
  - Behavioral targeting differences for compiler emulation are version-sensitive (`D3DCompile2` vs `D3DCompile2VKD3D(compiler_version)`).
  - Cross-platform assumptions around `HANDLE`/Win32 semantics need scrutiny in non-Windows builds.
- **Study notes**
  - Verify how `VKD3D_UTILS_API_VERSION` is set by consumers to avoid accidental fallback to 1.0 behavior.
  - Audit callers for ownership of returned `ID3DBlob` and error-message blobs.


