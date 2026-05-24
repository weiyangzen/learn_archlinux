# Research: sources/gaming/proton/wineopenxr/vkd3d-proton-interop.h

Source group: `group-018296-af4bebfc40fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/openxr_thunks.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/openxr_thunks.h)
- **Purpose:** Auto-generated OpenXR thunk/dispatch declaration surface for Wine OpenXR; maps OpenXR entrypoints into a per-instance function table.
- **Important symbols/config:**
  - `WINE_XR_VERSION` pinned to `XR_API_VERSION_1_1`.
  - Custom non-generated wrappers: `wine_xrCreateInstance`, `wine_xrCreateSession`, `wine_xrCreateSwapchain`, Vulkan bridge helpers, and Win32 perf-counter conversion helpers.
  - `struct openxr_instance_funcs`: very large vtable of `p_xr*` function pointers (core + many vendor extensions).
  - `ALL_XR_INSTANCE_FUNCS()` macro: canonical list expansion point via `USE_XR_FUNC(...)`.
- **Dependencies:** OpenXR registry types (`Xr*`), Vulkan handles (`Vk*`), Windows type `LARGE_INTEGER`, and generator output from Khronos `xr.xml`.
- **Integration role:** Central ABI contract between loader/runtime thunk code and resolved runtime function pointers for `XrInstance` and child objects.
- **Risks:** Signature/calling-convention drift vs runtime loader; null/unsupported extension pointers if not guarded; manual edits are lost (generated file); version skew between `xr.xml`, runtime, and `WINE_XR_VERSION`.
- **Study notes:** Trace where `openxr_instance_funcs` is populated and where `ALL_XR_INSTANCE_FUNCS` is expanded; verify how custom `wine_xr*` wrappers override/augment default thunk flow.

### [/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/vkd3d-proton-interop.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/vkd3d-proton-interop.h)
- **Purpose:** COM interface header for D3D12↔Vulkan interop (vkd3d-proton/DXVK-facing extensions) used by Wine-side components.
- **Important symbols/config:**
  - Forward decls + GUIDs for `ID3D12DeviceExt1`, `ID3D12DXVKInteropDevice`, `ID3D12DXVKInteropDevice2`.
  - `ID3D12DeviceExt1` methods expose Vulkan handles, extension support, CUDA interop hooks (`CreateCubinComputeShaderWithName`, `GetCudaTextureObject`, etc.), and queue info (`GetVulkanQueueInfoEx`).
  - `ID3D12DXVKInteropDevice*` methods expose Vulkan extensions/features/handles, resource info/layout mapping, queue locking, and command-buffer interop (`BeginVkCommandBufferInterop`/`End...`).
- **Dependencies:** `d3d12.h`; Vulkan headers (`wine/vulkan.h` under `__WINESRC__`, otherwise `vulkan/vulkan.h`); COM ABI macros/types.
- **Integration role:** Thin ABI boundary enabling Wine OpenXR and related graphics paths to query/use underlying Vulkan objects from D3D12 devices/queues/resources.
- **Risks:** ABI fragility (GUID/vtbl order/calling convention must match producer); potential threading hazards around queue lock/unlock; partial copy from generated IDL may drift from upstream `vkd3d-proton` definitions.
- **Study notes:** Compare this header against the referenced IDL/upstream generated header; audit callers for strict lock/unlock pairing and lifetime guarantees of returned Vulkan handles.

### [/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/wineopenxr.json](/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/wineopenxr.json)
- **Purpose:** JSON manifest declaring `wineopenxr.dll` with API version metadata.
- **Important symbols/config:** `file_format_version: 1.0.0`; `"ICD"` object with `library_path: ".\\wineopenxr.dll"` and `api_version: "1.1.52"`.
- **Dependencies:** Consumed by a loader/registration path expecting this manifest schema.
- **Integration role:** Runtime discovery/registration artifact pointing loader logic to the Wine OpenXR DLL and declared API level.
- **Risks:** Schema/key mismatch with consumer expectations; relative path resolution issues; stale `api_version` vs actual exported/runtime capability.
- **Study notes:** Confirm which loader path consumes `"ICD"` (vs `"runtime"` schema) in this repo and where this manifest is installed/registered.

### [/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/wineopenxr.spec](/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/wineopenxr.spec)
- **Purpose:** Wine module export specification for `wineopenxr.dll`.
- **Important symbols/config:**
  - Exported stdcall: `xrNegotiateLoaderRuntimeInterface`.
  - Exported stdcall helpers: `__wineopenxr_GetVulkanInstanceExtensions`, `__wineopenxr_GetVulkanDeviceExtensions`.
  - Private cdecl init: `wineopenxr_init_registry`.
- **Dependencies:** Wine build system `.spec` handling, OpenXR loader negotiation contract, internal registry/bootstrap code.
- **Integration role:** Defines exact exported symbol surface and calling conventions used by loader and internal integration points.
- **Risks:** Calling convention or prototype mismatch causes hard runtime failures; private init export implies internal coupling that must stay synchronized.
- **Study notes:** Cross-check exported signatures against implementation and loader expectations; verify whether helper exports are consumed externally or only intra-project.

### [/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/wineopenxr64.json](/home/sansha/Github/learn_archlinux/sources/gaming/proton/wineopenxr/wineopenxr64.json)
- **Purpose:** 64-bit runtime manifest pointing to system32 Wine OpenXR DLL.
- **Important symbols/config:** `file_format_version: 1.0.0`; `"runtime"` object with absolute Windows path `C:\\windows\\system32\\wineopenxr.dll`.
- **Dependencies:** OpenXR runtime discovery mechanism for 64-bit environment and path mapping into Wine prefix.
- **Integration role:** Alternate/architecture-specific manifest for runtime lookup, likely used where absolute path + `"runtime"` schema is required.
- **Risks:** Inconsistency with `wineopenxr.json` schema (`ICD` vs `runtime`) and metadata (`api_version` missing here); path assumptions may break across prefixes/layouts.
- **Study notes:** Determine why both manifest styles exist and which installer/loader chooses each; validate that 32/64-bit registration paths are coherent.

