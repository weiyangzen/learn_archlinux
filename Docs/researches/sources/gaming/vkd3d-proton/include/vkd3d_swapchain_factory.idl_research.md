# Research: sources/gaming/vkd3d-proton/include/vkd3d_swapchain_factory.idl

Source group: `group-018319-7e07099dead9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/include/vkd3d_shader.h`
- **Purpose:** Main public shader ABI for vkd3d-proton: DXBC/DXIL parsing, root signature handling, shader reflection/signatures, and DXBC/DXIL-to-SPIR-V compile interfaces.
- **Important symbols/configuration:**  
  `vkd3d_shader_code`, `vkd3d_shader_meta`, `vkd3d_shader_compile_arguments`, `vkd3d_shader_interface_info`; large flag surfaces (`vkd3d_shader_meta_flags`, `vkd3d_shader_interface_flag`, `vkd3d_shader_quirks_t` macros); root signature versions `1_0/1_1/1_2`; descriptor virtual set conventions (`VKD3D_SHADER_*_VIRTUAL_DESCRIPTOR_SET*`).
- **Dependencies:** C std headers plus `hashmap.h`, `vkd3d_types.h`, `vkd3d_d3d12.h`, `vkd3d.h`, and Vulkan/D3D12 types (`Vk*`, `D3D12_*`, `WCHAR`, etc.).
- **Integration role:** Contract boundary between runtime pipeline creation and shader compiler backend; drives feature detection, resource binding layout mapping, game/driver workaround selection, and RT library/subobject export compilation.
- **Risks:** ABI fragility (many enums/bitfields and packed assumptions like `STATIC_ASSERT(sizeof(struct vkd3d_shader_meta) == 32)`), ownership/lifetime hazards (many borrowed `const` pointers), quirk explosion causing hard-to-reason behavior, and platform-dependent behavior via target extensions/driver IDs.
- **Study notes:** Track this header in domains: compile entrypoints, root-signature data model, descriptor mapping model, and quirk system. Map each public function to implementation files before changing any struct or flag.

## `sources/gaming/vkd3d-proton/include/vkd3d_sonames.h`
- **Purpose:** Defines loader ABI shared-library names for Vulkan and vkd3d d3d12core per platform.
- **Important symbols/configuration:** `SONAME_LIBVULKAN`, `SONAME_D3D12CORE` for `_WIN32`, `__linux__`, `__APPLE__`.
- **Dependencies:** Platform preprocessor macros only.
- **Integration role:** Centralized dlopen/LoadLibrary naming constants so runtime loader logic stays platform-portable.
- **Risks:** Wrong soname immediately breaks dynamic loading; unsupported platform path is hard `#error`.
- **Study notes:** Treat as ABI policy file; check loader codepaths whenever sonames are modified.

## `sources/gaming/vkd3d-proton/include/vkd3d_swapchain_factory.idl`
- **Purpose:** IDL contract for Vulkan-backed DXGI swapchain/surface COM interfaces used by vkd3d-proton.
- **Important symbols/configuration:** Interfaces `IDXGIVkSurfaceFactory`, `IDXGIVkSwapChain`, `IDXGIVkSwapChain1`, `IDXGIVkSwapChain2`, `IDXGIVkSwapChainFactory`; structs `DXGI_VK_HDR_METADATA`, `DXGI_VK_FRAME_STATISTICS`; fixed UUIDs.
- **Dependencies:** Imports `vkd3d_windows.h`, DXGI IDLs, and Vulkan include IDL (`vkd3d_vk_includes.h`).
- **Integration role:** Defines binary interface for creating Vulkan surfaces/swapchains and presenting frames while exposing DXGI-like control (color space, HDR metadata, frame latency/statistics).
- **Risks:** COM ABI compatibility is UUID/method-order sensitive; `local` interfaces imply non-RPC assumptions; correctness depends on caller/callee agreement on ownership and threading not expressed in IDL.
- **Study notes:** Any method signature or interface inheritance change is breaking. Verify generated headers/C stubs when editing.

## `sources/gaming/vkd3d-proton/include/vkd3d_types.h`
- **Purpose:** Minimal common types header for vkd3d-wide result codes and enum-width enforcement helper.
- **Important symbols/configuration:** `VKD3D_FORCE_32_BIT_ENUM(name)` macro; `enum vkd3d_result` (`VKD3D_OK`, `VKD3D_ERROR_*`).
- **Dependencies:** None beyond C/C++ linkage guards.
- **Integration role:** Shared error code vocabulary used by other public headers/APIs.
- **Risks:** Changing numeric values can silently break callers relying on stable error semantics.
- **Study notes:** Keep result enum append-only/stable; macro is foundational for ABI-safe enums across compilers.

## `sources/gaming/vkd3d-proton/include/vkd3d_unknown.idl`
- **Purpose:** IDL definition of `IUnknown` plus minimal Win-like types needed for generated COM headers in non-Windows builds.
- **Important symbols/configuration:** `IUnknown` with `QueryInterface/AddRef/Release`; conditional typedefs for `HWND`, `HMODULE`, `LUID`, `RECT`; `REFIID/REFGUID/REFCLSID` notes.
- **Dependencies:** WIDL/IDL processing context and Windows-style primitive types.
- **Integration role:** Base COM contract used by other vkd3d IDL interfaces.
- **Risks:** Any mismatch with expected COM calling conventions or type aliases can break binary compatibility.
- **Study notes:** Treat as foundational IDL shim; ensure generated C headers match expected COM ABI on non-Windows toolchains.

## `sources/gaming/vkd3d-proton/include/vkd3d_vk_includes.h`
- **Purpose:** Vulkan/D3D interop type bridge for IDL/C interfaces, including vendor extension enums and payload structs.
- **Important symbols/configuration:** Opaque Vulkan handle typedef strategy (pointer vs `UINT64` by arch), forward declarations for core Vulkan types, enums `D3D12_VK_EXTENSION`, `D3D12_AGS_EXTENSION`, and structs for CUDA/CUBIN/latency/report paths.
- **Dependencies:** Assumes Windows-style integer types (`UINT32`, `UINT64`, `SIZE_T`) and Vulkan naming conventions.
- **Integration role:** Allows vkd3d interfaces to reference Vulkan and vendor-specific extension payloads without requiring full Vulkan headers in all consumers.
- **Risks:** Architecture-conditional handle typedefs are ABI-critical; vendor enum drift vs external SDKs can cause incompatibility.
- **Study notes:** Cross-check these enums/structs against corresponding vendor header versions when updating interop features.

## `sources/gaming/vkd3d-proton/include/vkd3d_win32.h`
- **Purpose:** Aggregation header for Win32-facing vkd3d-proton API usage with Vulkan + DXGI + vkd3d extension interfaces.
- **Important symbols/configuration:** Defines `INITGUID`, `COBJMACROS`, `VK_USE_PLATFORM_WIN32_KHR`, `WIDL_C_INLINE_WRAPPERS`; MinGW workarounds (`FORCEINLINE` override, custom DXGI format include); includes swapchain factory and vkd3d extension headers.
- **Dependencies:** `vkd3d_windows.h`, Vulkan headers, private Vulkan extensions, DXGI headers, and multiple vkd3d API headers.
- **Integration role:** “One-stop” include for consumers implementing/using Win32 DXGI/D3D12 interop paths with vkd3d-proton.
- **Risks:** Macro side effects are global; include-order sensitivity is high; MinGW-specific overrides can mask toolchain issues.
- **Study notes:** Use as top-level include intentionally; avoid mixing with conflicting Windows/Vulkan macro setups in the same TU.

## `sources/gaming/vkd3d-proton/include/vkd3d_windows.h`
- **Purpose:** Portable Windows compatibility layer for non-Windows/WIDL builds, defining Windows/COM core types, HRESULTs, GUID helpers, and interface macros.
- **Important symbols/configuration:** `HRESULT` family and common constants, primitive Win types (`DWORD`, `UINT64`, `WCHAR`, etc.), `GUID/IID`, `DEFINE_GUID`, `__uuidof` emulation for C++, COM macros (`interface`, `STDMETHODCALLTYPE`), `REFIID` forms, `DEFINE_ENUM_FLAG_OPERATORS`, `min/max`.
- **Dependencies:** Conditional on `_WIN32`, `__WIDL__`, compiler features (`__GNUC__`, C++).
- **Integration role:** Enables same headers/IDL-generated APIs to compile on Linux/macOS without native `<windows.h>`.
- **Risks:** Type-size assumptions (notably LP64 comments/branches), macro pollution (`min/max`, calling convention macros), and subtle C vs C++ ABI differences.
- **Study notes:** Critical portability shim. Any change should be validated across GCC/Clang, C/C++, and WIDL-generated consumer paths.

