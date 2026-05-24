## `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00002-of-00008`)

### Purpose
Auto-generated ABI bridge definitions for OpenVR/SteamVR calls crossing Proton’s Unix/Windows boundary.  
Each method is represented as a packed parameter struct used for dispatch/marshalling, with both native (`..._params`) and WoW64 (`wow64_..._params`) forms.

### Important symbols / configuration patterns
- `struct u_iface u_iface`: common call envelope for interface/method dispatch.
- `_ret` fields: return-value slot embedded in each params struct (`uint32_t`, `int8_t`, `float`, `uint64_t`, `u_buffer`, etc.).
- `W32_PTR(...)`: pointer thunk wrapper for 32-bit guest -> 64-bit host pointer translation.
- Interface versioning encoded in names, e.g.:
  - `IVRCompositor_IVRCompositor_021` … `_029`
  - `IVRInput_IVRInput_003` … `_011`
  - `IVROverlay_IVROverlay_001` … `_003`
- Type-version suffixes indicate ABI-sensitive layout churn:
  - `w_Compositor_FrameTiming_103a` / `_1017` / `_251`
  - `Compositor_CumulativeStats_100` / `_1267`
  - `VRActiveActionSet_t_1015` / `_1016`
  - `InputBindingInfo_t_1517` / `_11030`

### Dependencies
- Strongly tied to OpenVR/OpenXR-adjacent data types: `TrackedDevicePose_t`, `w_Texture_t`, `VRTextureBounds_t`, `HmdMatrix34_t`, `VRBoneTransform_t`, `VREyeTrackingData_t`, etc.
- Graphics API interop surface present in compositor APIs:
  - D3D11 (`GetMirrorTextureD3D11`)
  - OpenGL shared texture APIs
  - Vulkan extension queries (`VkPhysicalDevice_T*`, extension string buffers)

### Integration role
- Serves as the generated contract layer consumed by runtime glue code that:
  - receives a method call,
  - interprets one of these structs,
  - performs pointer/size conversion (especially WoW64),
  - forwards into host VR runtime,
  - writes back `_ret` and out-params.
- This chunk is a high-traffic compatibility surface for rendering (`IVRCompositor`), input (`IVRInput`), overlays (`IVROverlay`), notifications, and utility subsystems.

### Notable evolution seen in this chunk
- `IVRCompositor`:
  - v022+ adds motion smoothing queries.
  - v024 adds stage override APIs.
  - v026+ adds benchmark results and pose prediction ID APIs.
  - v028 adds `SubmitWithArrayIndex`; v029 adds `GetSubmitTexture`.
  - `SetExplicitTimingMode` signature changes (bool-like in v021 to enum-like `uint32_t` in later versions).
- `IVRInput`:
  - progressive expansion from basic action APIs (v003) to richer skeletal, binding UI, binding info, dominant hand, and eye-tracking APIs (v011).
- `IVROverlay`:
  - early versions are basic lifecycle/visibility/texture; later versions add dashboard and richer metadata functions.

### Risks
- ABI/layout mismatch risk is high due to many versioned structs with near-identical names.
- `int8_t` booleans and mixed-width fields can introduce packing/alignment bugs if compiler settings differ.
- Buffer APIs (`char* + size`, raw `void* + byte counts`) are overflow/underfill sensitive.
- Undocumented interfaces (`IVRControlPanel_*_undoc*`, `IVRMailbox_*_undoc*`) increase semantic uncertainty and regression risk.
- Chunk ends mid-struct (`IVROverlay_003_SetOverl...`), so full method set cannot be inferred from this slice alone.

### Study notes
- Treat this file as generated ABI metadata, not behavioral logic.
- For debugging breakage, first map failure to exact interface version + struct variant.
- Verify paired native vs `wow64_` definitions for every changed method signature.
- Prioritize tests around compositor submit paths, skeletal input data paths, and overlay texture/event APIs since they combine pointers, sizes, and version churn.
