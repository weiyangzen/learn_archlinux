## `sources/gaming/proton/vrclient_x64/unix_private_generated.h` (chunk 1/4)

### Purpose
Auto-generated ABI surface for Proton’s `vrclient_x64` bridge: it declares many **versioned OpenVR/SteamVR C++ interfaces** as pure-virtual structs (`u_IVRSystem_IVRSystem_003`, `u_IVRCompositor_IVRCompositor_026`, etc.).  
This chunk is a partial file view and ends mid-declaration (`u_IVRInput_IVRInput_010`), so coverage is incomplete by design.

### Important symbols and configuration
- File-level markers:
  - `/* This file is auto-generated, do not edit. */`
  - `extern "C"` block + `#ifdef __cplusplus` guarded virtual tables.
- Core naming pattern:
  - `u_IVR<Interface>_<Interface>_<version>` for interface revisions.
  - Versioned payload/types like `u_VREvent_t_090`, `u_VREvent_t_1322`, `u_Compositor_FrameTiming_1017`, etc.
- Major interface families present in this chunk:
  - `IVRSystem` (`003` … `021`)
  - `IVRCompositor` (`005` … `026`)
  - `IVROverlay` (`001` … `024`)
  - `IVRInput` (`003` … `010`, truncated)
  - `IVRApplications`, `IVRRenderModels`, `IVRTrackedCamera`, `IVRSettings`, `IVRChaperone*`, `IVRNotifications`, `IVRResources`, `IVRIOBuffer`, `IVRHeadsetView`, `IVRDriverManager`, `IVRClientCore`, `IVROverlayView`.
- Evolution visible in signatures:
  - Newer versions add methods for Vulkan, explicit timing, motion smoothing, skeletal input, dashboard/keyboard overlay behaviors, screenshot/mirror texture handling, etc.

### Dependencies
- Strong type coupling to OpenVR-style structs/enums not defined here:
  - math/pose: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector2_t`, `TrackedDevicePose_t`
  - rendering/texture: `u_Texture_t`, `VRTextureBounds_t`
  - event/input structs: many `u_*` versioned structs
  - graphics API hooks: `VkPhysicalDevice_T`, `VkInstance_T`
- Depends on exact C++ vtable ABI and matching typedefs from companion generated headers.

### Integration role
This header is the **version-compatibility contract** between caller and runtime bridge: each struct preserves method ordering/signatures for a specific OpenVR interface revision so clients requesting older/newer interface strings can still bind correctly.

### Risks
- ABI fragility: any reordering/signature drift breaks binary compatibility.
- Version-crossing hazards: wrong event/frame/input struct version can corrupt reads.
- Ownership/lifetime risk for raw pointers/handles (`void*`, textures, native handles).
- Platform API edge cases around Vulkan/D3D11/GL interop methods.
- Manual edits are unsafe (generated file).

### Study notes
- Track interface evolution by diffing versions within the same family (e.g., `IVRCompositor_020` → `024` → `026`).
- Build a method matrix keyed by interface version and payload struct version.
- Verify how `IVRClientCore::GetGenericInterface` selects these vtables and where thunk/marshalling code for each method lives in adjacent generated sources.
