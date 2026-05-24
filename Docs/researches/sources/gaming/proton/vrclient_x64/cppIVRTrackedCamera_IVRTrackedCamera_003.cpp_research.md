# Research: sources/gaming/proton/vrclient_x64/cppIVRTrackedCamera_IVRTrackedCamera_003.cpp

Source group: `group-018219-8bf478bb8a3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_022.cpp`
- **Purpose:** Auto-generated syscall/thunk layer for OpenVR `IVRSystem` v022; each exported `NTSTATUS` function unpacks a params struct, calls `u_IVRSystem_IVRSystem_022`, and returns `0`.
- **Important symbols/config:** Paired entry points `IVRSystem_*` and `wow64_IVRSystem_*` (`__x86_64__`/`__aarch64__` guarded); marshaling helpers like `u_VREvent_t_223` and `u_VRControllerState001_t`.
- **Dependencies:** `unix_private.h` for interface/params type definitions and converted struct types.
- **Integration role:** ABI bridge between Wine/Proton call dispatch and native C++ OpenVR interface methods (render targets, projection, tracking, device properties, events, controller state, firmware/update, runtime info).
- **Risks:** ABI correctness depends on struct version matches; wrapper ignores incoming size values in some places and substitutes `sizeof(converted_struct)` when nonzero, which can hide caller-side size mismatches.
- **Study notes:** This version includes `PollNextEventWithPose` but not `PollNextEventWithPoseAndOverlays`; useful baseline for later API delta analysis.

### `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_023.cpp`
- **Purpose:** Same generated bridge pattern for `IVRSystem` v023.
- **Important symbols/config:** Same dual native/wow64 wrapper layout; same event/controller/property marshaling types (`u_VREvent_t_223`, `u_VRControllerState001_t`).
- **Dependencies:** `unix_private.h` and generated params/interface declarations for v023.
- **Integration role:** Maintains versioned compatibility for apps targeting OpenVR v023 while routing to Unix-side interface implementation.
- **Risks:** Near-duplicate large surface area increases chance of silent drift bugs across versions if generator or param structs diverge.
- **Study notes:** Key additive delta vs v022 is `PollNextEventWithPoseAndOverlays`, indicating overlay-handle-aware event polling entered this interface version.

### `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_026.cpp`
- **Purpose:** Generated thunk layer for newer `IVRSystem` v026.
- **Important symbols/config:** Adds wrappers for `ComputeDistortionSet`, `GetEyeTrackedFoveationCenter`, `GetEyeTrackedFoveationCenterForProjection`, and `SetSDKVersion` beyond earlier versions.
- **Dependencies:** `unix_private.h`, v026-specific params structs, and converted OpenVR types.
- **Integration role:** Exposes newer VR rendering/foveation and SDK-version negotiation features through the same Wine syscall bridge pattern.
- **Risks:** Newer functions increase sensitivity to struct/layout compatibility and pointer validity; all wrappers still unconditionally return `0` NTSTATUS, so method-level failure must be carried only via `_ret`/out params.
- **Study notes:** v026 is a feature-growth step over v023, not just a rename/version bump.

### `sources/gaming/proton/vrclient_x64/cppIVRTrackedCamera_IVRTrackedCamera_001.cpp`
- **Purpose:** Oldest tracked-camera bridge in this set; wraps direct device-index camera control API.
- **Important symbols/config:** Streaming lifecycle via `EnableCameraForStreaming`, `StartVideoStream`, `Pause/Resume`, `Stop`; uses `u_CameraVideoStreamFrame_t_0914` for frame release.
- **Dependencies:** `unix_private.h` and `u_IVRTrackedCamera_IVRTrackedCamera_001`.
- **Integration role:** Supports legacy camera API style where calls are mostly per-device without separate streaming handle acquisition.
- **Risks:** Legacy struct/version (`0914`) and older control flow may be incompatible with newer callers expecting handle-based streaming.
- **Study notes:** Includes functions absent from later interfaces (`GetCameraFirmwareDescription`, stream format setters), showing substantial API redesign in later versions.

### `sources/gaming/proton/vrclient_x64/cppIVRTrackedCamera_IVRTrackedCamera_002.cpp`
- **Purpose:** Transition-version tracked camera bridge with handle-based streaming service.
- **Important symbols/config:** Introduces `AcquireVideoStreamingService`/`ReleaseVideoStreamingService`; `HasCamera` now uses out-param style; keeps typoed method name `GetCameraIntrinisics` (as in interface).
- **Dependencies:** `unix_private.h`; `u_CameraVideoStreamFrameHeader_t_100` in wow64 marshaling.
- **Integration role:** Moves camera data path toward explicit service handles and frame-buffer retrieval API.
- **Risks:** Mixed marshaling style for handle pointer in wow64 (`void *u_pHandle`) indicates ABI-width care points; naming typo locks in compatibility constraints.
- **Study notes:** No GL/D3D11 texture retrieval yet; still frame-buffer-centric.

### `sources/gaming/proton/vrclient_x64/cppIVRTrackedCamera_IVRTrackedCamera_003.cpp`
- **Purpose:** Tracked camera v003 bridge with GPU texture interop expansion.
- **Important symbols/config:** Adds `GetVideoStreamTextureSize`, `GetVideoStreamTextureD3D11`, `GetVideoStreamTextureGL`, `ReleaseVideoStreamTextureGL`; method spelling corrected to `GetCameraIntrinsics`.
- **Dependencies:** `unix_private.h`; wow64 uses `u_CameraVideoStreamFrameHeader_t_100` conversions for texture/frame-header methods.
- **Integration role:** Enables efficient camera-frame consumption directly as D3D11/GL textures.
- **Risks:** Mixed native vs wow64 header handling can diverge behavior; texture resource pointer marshaling (`ppD3D11ShaderResourceView`) is ABI-sensitive.
- **Study notes:** This is the first version where tracked camera integrates tightly with render backends, not just CPU buffers.

### `sources/gaming/proton/vrclient_x64/cppIVRTrackedCamera_IVRTrackedCamera_004.cpp`
- **Purpose:** v004 tracked camera bridge with updated frame-header ABI handling.
- **Important symbols/config:** Uses `u_CameraVideoStreamFrameHeader_t_1017`; native and wow64 paths both normalize header size to `sizeof(u_pFrameHeader)` when nonzero.
- **Dependencies:** `unix_private.h`; updated converted header struct.
- **Integration role:** Stabilizes interop around a newer camera frame header layout while preserving v003-style texture APIs.
- **Risks:** Caller-provided header sizes are effectively overridden when nonzero, which can mask incompatibility until runtime behavior differences appear.
- **Study notes:** Functional surface is close to v003; primary change is structure/version adaptation.

### `sources/gaming/proton/vrclient_x64/cppIVRTrackedCamera_IVRTrackedCamera_005.cpp`
- **Purpose:** v005 tracked camera bridge adding explicit camera indexing.
- **Important symbols/config:** `GetCameraIntrinsics` and `GetCameraProjection` now include `nCameraIndex`, supporting multi-camera devices.
- **Dependencies:** `unix_private.h`; continues `u_CameraVideoStreamFrameHeader_t_1017`.
- **Integration role:** Enables per-camera calibration/projection queries without changing streaming-handle model.
- **Risks:** Extra index parameter introduces out-of-range/device-capability validation burden on upstream callers and downstream implementations.
- **Study notes:** Otherwise structurally similar to v004, so diffs are small but semantically important for multi-sensor hardware.

### `sources/gaming/proton/vrclient_x64/cppIVRTrackedCamera_IVRTrackedCamera_006.cpp`
- **Purpose:** v006 tracked camera bridge extending v005 with tracking-space control.
- **Important symbols/config:** Adds `SetCameraTrackingSpace` and `GetCameraTrackingSpace`; retains multi-camera intrinsics/projection and texture APIs.
- **Dependencies:** `unix_private.h`; `u_CameraVideoStreamFrameHeader_t_1017`.
- **Integration role:** Connects camera stream interpretation to VR universe/tracking-origin selection.
- **Risks:** Tracking-space state can create subtle coordinate-frame bugs if caller assumptions differ from runtime default.
- **Study notes:** Represents maturity point of this interface family in provided set: service-handle streaming + GPU textures + multi-camera + tracking-space selection.

### `sources/gaming/proton/vrclient_x64/cxx.h`
- **Purpose:** Core Wine C++ ABI support header for RTTI, vtables, `__thiscall` dispatch, and exception metadata across 32/64-bit targets.
- **Important symbols/config:** `RTTI_USE_RVA` switch, `DEFINE_RTTI_*`/`DEFINE_CXX_*` macro families, `__ASM_VTABLE`, `CALL_VTBL_FUNC`, RTTI structs (`rtti_object_locator`, `type_info`, `cxx_exception_type`), and `CREATE_TYPE_INFO_VTABLE`.
- **Dependencies:** Windows/Wine internals (`windef.h`, `winternl.h`, `rtlsupportapi.h`, `wine/asm.h`), plus `RtlPcToFileHeader` for RVA base resolution.
- **Integration role:** Foundation layer for generated/handwritten C++ interop code that must match MSVC object model inside Wine/Proton modules.
- **Risks:** Heavy macro metaprogramming and architecture-conditional layouts are brittle; missing required init calls in RVA mode leaves `0xdeadbeef` placeholders unresolved.
- **Study notes:** This header explains why many generated wrappers can safely treat C++ interfaces as ABI-stable vtable objects across mixed toolchains.

### `sources/gaming/proton/vrclient_x64/dxvk-interop.h`
- **Purpose:** Autogenerated COM IDL header defining DXVK Vulkan interop interfaces exposed through DXGI-like objects.
- **Important symbols/config:** `IDXGIVkInteropSurface` (`GetDevice`, `GetVulkanImageInfo`) and `IDXGIVkInteropDevice` (`GetVulkanHandles`, queue access, layout transitions, queue lock/unlock, flush) plus GUID definitions.
- **Dependencies:** COM/RPC headers, `d3d11.h`, `vulkan/vulkan.h`.
- **Integration role:** Contract for D3D11-to-Vulkan bridge operations used by components needing low-level Vulkan handles/layout control under DXVK.
- **Risks:** C macro helper section appears to omit a convenience macro/wrapper for `IDXGIVkInteropSurface_GetDevice` while method exists in vtable; can cause inconsistent calling style in C consumers.
- **Study notes:** Interface is thin and low-level, emphasizing explicit synchronization/layout transitions rather than opaque high-level abstractions.

