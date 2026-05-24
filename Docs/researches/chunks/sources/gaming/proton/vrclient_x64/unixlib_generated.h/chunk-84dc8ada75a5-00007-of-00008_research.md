### CHUNK `chunk-84dc8ada75a5-00007-of-00008`  
**Source:** `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (partial view)

**Purpose**
- This chunk is generated ABI glue for Proton’s `vrclient` Unix bridge.
- It defines call-parameter structs for many OpenVR interface methods and their `wow64_` counterparts, then a large `enum unix_funcs` dispatch index list.
- Scope here includes late `IVRSystem_026`, `IVRTrackedCamera_001..006`, and a very large portion of compositor/overlay/system/versioned function IDs.

**Important symbols / configuration**
- `struct ..._params`: per-method marshaling layout (`u_iface` + return slot + args).
- `struct wow64_..._params`: 32-bit caller marshaling variants using `W32_PTR(...)`.
- Core bridge fields/macros:
  - `u_iface` (call context/handle carrier),
  - `u_buffer` (string/buffer return wrapper),
  - `W32_PTR` (pointer-width translation wrapper).
- Versioned API naming is explicit in symbol names, e.g.:
  - `IVRSystem_IVRSystem_026_*`
  - `IVRTrackedCamera_IVRTrackedCamera_00X_*`
  - `unix_IVRCompositor_IVRCompositor_0XX_*`, `unix_IVROverlay_IVROverlay_0XX_*`.
- `#include <poppack.h>` indicates packed-layout discipline around these ABI structs.

**Dependencies**
- OpenVR/OpenXR-adjacent VR types: `HmdMatrix44_t`, `HmdVector2_t`, `TrackedDevicePose_t`, `VRTextureBounds_t`, etc.
- Proton/Wine translated structs: `w_*` and `w32_*` variants (`w_CameraVideoStreamFrameHeader_t_*`, controller state structs).
- Enum dispatch depends on strict ordering consistency with implementation-side function tables.

**Integration role**
- Acts as the contract between Windows-side VR API calls and Unix-side implementation dispatch.
- The `enum unix_funcs` values are likely used as stable RPC/thunk IDs; the corresponding `_params` structs define exact wire layout per call.
- Versioned duplication preserves compatibility across many OpenVR interface revisions.

**Risks**
- ABI fragility: any field/order/type mismatch breaks cross-arch marshaling.
- `wow64` pointer translation mistakes can corrupt memory or return paths.
- Large monotonic enum is high-risk for off-by-one/index drift if regenerated inconsistently with dispatch code.
- Mixed handle representations across versions (`void*` vs `uint64_t` camera handles) increase compatibility hazards.
- Auto-generated file: manual edits are likely to be overwritten and can desync from generator outputs.

**Study notes**
- Track API evolution patterns visible here:
  - `IVRTrackedCamera` grows features (texture APIs, tracking-space methods, camera index support).
  - `IVRCompositor`/`IVROverlay` show long additive version histories.
- For deeper validation, compare with:
  - adjacent chunk(s) for initial packing/setup macros and enum start/end,
  - implementation files that consume `unix_funcs` ordering.
- Useful audit strategy: script-check one-to-one mapping between enum IDs and generated thunk handlers, plus native/wow64 struct parity.
