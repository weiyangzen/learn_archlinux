## `sources/gaming/proton/vrclient_x64/openvr_v2.15.6/openvr.h` (CHUNK `chunk-51dcaf677fc2-00002-of-00002`)

- **Purpose**
  - Defines the late-section OpenVR client API surface: advanced `IVRInput` methods, plus full interfaces for `IVRIOBuffer`, `IVRSpatialAnchors`, `IVRDebug`, and `IVRIPCResourceManagerClient`.
  - Provides global init/shutdown entry points (`VR_Init`, `VR_Shutdown`) and the lazy interface-access context (`COpenVRContext`) used by helper functions like `VRSystem()`, `VRInput()`, etc.

- **Important symbols/configuration**
  - Interface version constants gate ABI compatibility:
    - `IVRInput_Version = "IVRInput_011"`
    - `IVRIOBuffer_Version = "IVRIOBuffer_002"`
    - `IVRSpatialAnchors_Version = "IVRSpatialAnchors_001"`
    - `IVRDebug_Version = "IVRDebug_001"`
    - `IVRIPCResourceManagerClient_Version = "IVRIPCResourceManagerClient_003"`
  - `IVRInput` segment covers:
    - pose/eye-tracking reads (`...RelativeToNow`, `...ForNextFrame`)
    - skeletal static/dynamic/compressed data
    - haptics (`TriggerHapticVibrationAction`)
    - binding/origin introspection and UI (`OpenBindingUI`, `ShowBindingsForActionSet`)
  - `COpenVRContext` caches interface pointers and invalidates them via `VR_GetInitToken()` in `CheckClear()`.
  - `VR_Init` flow:
    - calls `VR_InitInternal2`, clears context, validates `IVRSystem` version, calls `SetSDKVersion`, and hard-shuts down on error.

- **Dependencies**
  - Heavy dependency on previously defined OpenVR enums/types (`EVRInputError`, `EVRInitError`, `IVRSystem`, `TrackedDeviceIndex_t`, `SharedTextureHandle_t`, etc.).
  - IPC resource manager API explicitly depends on Vulkan concepts (`VkFormat`, usage/create flags) and Linux DMA-BUF paths (`GetDmabufFormats`, `ImportDmabuf`, `ReceiveSharedFd`).

- **Integration role**
  - This chunk is the runtime-facing bridge for client apps (or Proton translation layers) to acquire interfaces dynamically and perform input, tracking, anchors, debugging, and shared GPU resource operations.
  - The inline global accessors (`VRCompositor()`, `VRDebug()`, etc.) standardize access through one module-local context.

- **Risks**
  - ABI/version mismatch risk if requested interface version strings diverge from runtime.
  - Lifetime hazards: pointers become invalid after `VR_Shutdown`; stale pointers possible if caller bypasses context helpers.
  - Linux-specific DMA-BUF paths are conditional in practice; portability assumptions can break.
  - `OpenVRInternal_ModuleContext()` uses a raw static buffer and cast to bypass constructor semantics, which is low-level and fragile if layout assumptions change.

- **Study notes**
  - Trace call chain: `VR_Init` -> `VR_InitInternal2` -> `VR_GetGenericInterface` -> cached interface methods.
  - Cross-check how often `CheckClear()` is called; `VRIOBuffer()` notably omits `CheckClear()` here, worth validating against full header/runtime behavior.
  - For input behavior, map `UpdateActionState` timing (from earlier chunk) to pose/eye/skeletal read methods in this chunk.
