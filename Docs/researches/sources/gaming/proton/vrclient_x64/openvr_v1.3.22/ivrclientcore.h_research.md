# Research: sources/gaming/proton/vrclient_x64/openvr_v1.3.22/ivrclientcore.h

Source group: `group-018279-0d50b1ea2b7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.3.22/ivrclientcore.h`

- **Purpose**
  - Defines `vr::IVRClientCore`, the minimal root interface exposed by `vrclient.dll` for lifecycle (`Init`/`Cleanup`), interface discovery, and init-error string/symbol lookup.
  - Acts as a bootstrap boundary before higher-level interfaces (like `IVRSystem`) are fetched.

- **Important symbols/configuration**
  - `class IVRClientCore` methods:
    - `Init(EVRApplicationType, const char*)`
    - `Cleanup()`
    - `IsInterfaceVersionValid(const char*)`
    - `GetGenericInterface(const char*, EVRInitError*)`
    - `BIsHmdPresent()`
    - `GetEnglishStringForHmdError(EVRInitError)`
    - `GetIDForVRInitError(EVRInitError)`
  - Version contract string: `IVRClientCore_Version = "IVRClientCore_003"`.

- **Dependencies**
  - Includes `openvr.h` and depends on its enums/types (`EVRInitError`, `EVRApplicationType`).

- **Integration role**
  - Serves as the ABI-stable entry point for obtaining all other OpenVR interfaces by versioned name.
  - In a Proton context, this interface is central to runtime negotiation between app-facing headers and underlying VR runtime DLL behavior.

- **Risks**
  - Interface version mismatch (`..._003`) causes initialization/interface fetch failures.
  - `GetGenericInterface` returns `void*`; type safety relies entirely on correct version string + cast.
  - Lifecycle misuse (`Cleanup` order/timing) can invalidate cached interface pointers.

- **Study notes**
  - Treat this header as the “root vtable contract”; then follow `VR_GetGenericInterface`/`VR_Init` flow in `openvr.h` for actual usage pattern.


## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.3.22/openvr.h`

- **Purpose**
  - Monolithic, generated OpenVR SDK header defining core math/types, enums, versioned interfaces, and C ABI entry points.
  - Provides both low-level ABI definitions and convenience inline wrappers (`VR_Init`, `VRSystem()`, etc.).

- **Important symbols/configuration**
  - **Version constants**
    - SteamVR version fields: `k_nSteamVRVersionMajor=1`, `Minor=3`, `Build=20`.
    - Per-interface version strings, e.g. `IVRSystem_019`, `IVRCompositor_022`, `IVROverlay_019`, `IVRInput_005`.
  - **ABI/platform config**
    - `#pragma pack(push, 8)` global struct packing with Linux/macOS compatibility re-pack blocks (`push,4`) for historically mis-packed structs.
    - Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
    - Forward declarations avoid hard Vulkan/D3D12 header dependencies.
  - **Core type systems**
    - HMD matrices/vectors/quaternions, textures (`Texture_t`, `VRVulkanTextureData_t`, `D3D12TextureData_t`), tracking pose structs, event union (`VREvent_Data_t`), controller state, render model structs, camera structs, spatial anchor structs.
  - **Major interfaces**
    - `IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, `IVRApplications`, `IVRSettings`, `IVRTrackedCamera`, `IVRRenderModels`, `IVRResources`, `IVRDriverManager`, `IVRIOBuffer`, `IVRSpatialAnchors`, etc.
  - **Init/context layer**
    - C entry points: `VR_IsHmdPresent`, `VR_GetGenericInterface`, `VR_GetInitToken`, etc.
    - `COpenVRContext` lazily caches interfaces and invalidates cache when init token changes.
    - Inline `VR_Init` calls `VR_InitInternal2`, checks `IVRSystem` version validity, and handles fallback shutdown on mismatch.

- **Dependencies**
  - Standard: `<stdint.h>`, later `<string>`.
  - Graphics ABI dependencies are abstracted via forward declarations (`Vk*`, `ID3D12*`).
  - Strong internal dependency graph through shared enums/types (init errors, tracked properties, event codes, application and compositor errors).

- **Integration role**
  - This is the canonical contract layer between app/proton-side code and the VR runtime (`vrclient.dll`/server components).
  - Enables dynamic interface fetching by version string, which is essential for runtime compatibility and incremental SDK evolution.

- **Risks**
  - **ABI fragility**: packing differences and struct layout assumptions can break IPC/event parsing if compiler/flags diverge.
  - **Version skew**: header interface version strings must match runtime support.
  - **Deprecated pathways**: several controller APIs are marked deprecated in favor of `IVRInput`; mixed usage can create behavior drift.
  - **Threading/ordering constraints**: calls like compositor submit/timing, token-based cache invalidation, and init/shutdown sequencing are easy failure points.
  - **Large enum surface**: event/property ranges are extensive; missing case handling is a practical bug source.

- **Study notes**
  - Read in layers: `vrtypes` → `IVRSystem`/`IVRCompositor` → `IVRInput`/`IVROverlay` → init/context wrappers.
  - Track all `*_Version` strings and compare against runtime interface checks in your loader path.
  - Pay special attention to structs called out with compatibility packing comments and unions flagged with manual interop update notes.

