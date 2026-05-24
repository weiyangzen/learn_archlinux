## `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00005-of-00008`)

**Purpose**
- Generated ABI-marshalling header for Proton’s `vrclient` Unix bridge, defining per-method parameter structs for OpenVR interfaces.
- This chunk is dominated by `IVROverlay` (versions `024`–`028`), then `IVRRenderModels` (`001`–`006`), `IVRResources_001`, `IVRScreenshots_001`, `IVRSettings_001`–`003`, and `IVRSystem_003` onward.

**Important symbols / configuration patterns**
- Every method has paired structs:
- Native form: `struct IVR..._params`
- WOW64 form: `struct wow64_IVR..._params` using `W32_PTR(...)` for 32-bit pointer translation.
- Common framing fields: `struct u_iface u_iface`, return slots like `_ret` (`uint32_t`, `int8_t`, `float`, `struct u_buffer`, pointer returns), then method args in ABI order.
- Versioned wire types are explicit in names, e.g. `w_VREvent_t_11030`, `w_VREvent_t_1168`, `w_VREvent_t_223`, `w_RenderModel_t_0912`, `w_RenderModel_TextureMap_t_1237`.
- Observable API evolution in this chunk:
- `IVROverlay_026/027` include `WaitFrameSync`.
- `IVROverlay_028` adds subview APIs (`CreateSubviewOverlay`, `SetSubviewPosition`).
- `IVRRenderModels` moves from sync to async loads and adds D3D11-specific texture paths.
- `IVRSettings` signatures differ by version (some with defaults, later variants without defaults).
- `IVRSystem` versions show incremental capability growth (e.g., `DriverDebugRequest`, sorted device index query).

**Dependencies**
- OpenVR math/data types: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector2_t`, `HmdRect2_t`, `TrackedDevicePose_t`, `DistortionCoordinates_t`, overlay/render-model structs.
- Internal bridge helpers/macros: `u_iface`, `u_buffer`, `W32_PTR`, and `w_*/w32_*` type families.
- Graphics interop handles are opaque pointers (`void *`) for native texture and D3D11 paths.

**Integration role**
- Acts as the contract between generated dispatch stubs and runtime bridge code that marshals guest app calls into host-side OpenVR.
- Supports cross-arch compatibility by keeping native and WOW64 layouts side-by-side, enabling the same interface versions to work for both 64-bit and 32-bit callers.

**Risks**
- High ABI fragility: any field order/type drift breaks call marshalling silently.
- Pointer-width conversion hazards in WOW64 structs (`W32_PTR`) can corrupt pointers if type mappings diverge.
- Versioned event/render-model struct mismatches are easy failure points due to many similarly named variants.
- `int8_t` boolean returns/params rely on consistent sign/packing across compilers/ABIs.

**Study notes**
- Treat this file as generated, not hand-edited source of truth; behavior lives in generator + dispatch implementation.
- For debugging call failures, verify three things first:
- Interface version selected (`_024` vs `_028`, etc.).
- Exact `w_*` struct variant used for that method.
- WOW64 vs native path and corresponding pointer wrappers.
- Chunk starts/ends mid-stream, so complete interface coverage and generator metadata must be confirmed in adjacent chunks/files.
