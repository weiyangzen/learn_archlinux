### CHUNK Notes — `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00003-of-00008`)

**Purpose**
- This chunk is auto-generated RPC/ABI glue for OpenVR `IVROverlay` interfaces, defining call parameter structs used by Proton’s Unix bridge layer.
- It maps many interface versions (`IVROverlay_003` through `_014`) into marshaled C structs for cross-boundary invocation.

**Important symbols / configuration**
- Core struct pattern:
  - `struct IVROverlay_IVROverlay_<ver>_<Method>_params`
  - `struct wow64_IVROverlay_IVROverlay_<ver>_<Method>_params`
- Common fields:
  - `u_iface` (dispatch/interface context)
  - `_ret` (method return value; often `uint32_t`, sometimes `int8_t`, `uint64_t`, or `u_buffer`)
  - method arguments in ABI-safe form
- `W32_PTR(...)` is the key WOW64 adaptation macro for pointer-size translation.
- Methods span overlay lifecycle, visuals, transforms, input/events, dashboard, keyboard, focus/navigation, and texture interop.
- Version drift is visible via signature/type changes, e.g.:
  - `SetOverlayTexture`: older forms use `(eTextureType, void *pTexture)`, later forms use `const w_Texture_t *`.
  - `PollNextOverlayEvent` event struct types evolve (`w_VREvent_t_*`) and newer versions include `uncbVREvent`.
  - Later versions add APIs like `GetOverlayTexture`, `ReleaseNativeOverlayHandle`, `GetOverlayTextureSize`, `SetOverlayIntersectionMask`.

**Dependencies**
- Internal bridge/runtime types: `u_iface`, `u_buffer`, `W32_PTR`.
- OpenVR-ish data types: `HmdMatrix34_t`, `HmdVector2_t`, `HmdRect2_t`, `VRTextureBounds_t`, `VROverlayIntersection*`, `VREvent` wrappers, `w_Texture_t`.
- Requires consistent definitions from other generated headers/source units for these referenced types.

**Integration role**
- Acts as the contract layer between caller-side stubs and callee-side Unix implementation for VR overlay operations.
- Enables multi-version compatibility: callers bound to different `IVROverlay` versions can still route through one bridge implementation.
- WOW64 twin structs indicate explicit support for 32-bit Windows clients talking to 64-bit Unix-hosted components.

**Risks**
- High ABI fragility: any mismatch in field order, packing, pointer wrapping, or `_ret` type breaks calls silently/crash-prone.
- Version-specific signature drift increases risk of wrong dispatch or bad marshaling if generator/runtime mapping is out of sync.
- Pointer-heavy methods (`GetOverlayTexture`, event polling, matrix/vector outputs) are sensitive to lifetime/ownership and size assumptions.
- Chunk is partial (starts/truncates mid-structure), so full validation requires adjacent chunks.

**Study notes**
- Treat this as generated artifact; primary logic likely lives in generator templates and dispatch tables, not here.
- For debugging, compare one method across versions (e.g., `SetOverlayTexture`, `PollNextOverlayEvent`, `GetOverlayTexture`) to understand interface evolution and bridge handling requirements.
- Verify WOW64 and native variants remain structurally aligned except pointer wrappers and any intentional ABI differences.
