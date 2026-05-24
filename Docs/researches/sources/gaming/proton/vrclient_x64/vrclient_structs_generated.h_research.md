# Research: sources/gaming/proton/vrclient_x64/vrclient_structs_generated.h

Source group: `group-018222-ac8951a833e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/vrclient_structs_generated.h`

**Purpose**
- Auto-generated ABI bridge header for `vrclient_x64` (OpenVR/SteamVR client side), defining packed structs/unions/interfaces used across Wine/Proton and native VR runtime boundaries.
- Encodes many historical API versions side-by-side (e.g., `_090`, `_091x`, `_101x`, `_1210`, `_1322`, `_2010`, `_223`) so callers can marshal data correctly for each interface version.

**Important symbols / configuration**
- Extensive `#pragma pack(push, N)`/`pop` control (`N=1/4/8`) is central; layout correctness depends on exact packing.
- Versioned event payload unions: `VREvent_Data_t_*` and wrappers `VREvent_t_*` are the core compatibility surface.
- Pointer-width translation wrappers:
  - `w64_*`, `w32_*` (Wine-side layouts),
  - `u64_*`, `u32_*` (Unix/native layouts),
  - macros like `W64_PTR`, `W32_PTR`, `U64_PTR`, arrays wrappers, and conversion operators in C++.
- Versioned context structs `COpenVRContext_*` model interface table growth across OpenVR releases.
- Graphics interop payloads: Vulkan (`VRVulkan*`, `VulkanData_t`), D3D12 (`D3D12TextureData_t`), dma-buf (`DmabufAttributes_t`), texture-with-depth/motion variants.
- C++ virtual interface shims appear for selected interfaces (`IVRDebug`, `IVRIPCResourceManagerClient`, `IVRSpatialAnchors`).

**Dependencies**
- Depends on foundational VR math/types not defined here (`HmdMatrix34_t`, `HmdVector*`, `HmdColor_t`, `Vk*` opaque handles, etc.).
- Depends on macro infrastructure for cross-ABI pointer/array fields and conversion operators.
- Consumed by generated thunk/wrapper code and likely paired with generated function-table glue in neighboring files.

**Integration role**
- Serves as the canonical layout contract for cross-process/cross-ABI marshaling of OpenVR data in Proton’s `vrclient_x64`.
- Enables one codebase to talk to multiple SteamVR/OpenVR interface generations without per-version hand-written structs.
- Bridges 32-bit/64-bit guest layouts and host-native layouts with explicit typed adapters.

**Risks**
- Any packing drift or field-order mismatch causes silent memory corruption or misinterpreted events.
- Version confusion risk is high: similarly named structs with subtle differences (`_1015` vs `_1016`, older `VREvent_t` ordering changes) can break compatibility if wrong variant is used.
- Regeneration risk: manual edits are likely overwritten; fixes must happen in generator inputs/tooling.
- C++-only conversion operators mean C builds rely entirely on raw layout/macros; mixed-language assumptions can fail.

**Study notes**
- Track struct evolution through `VREvent_Data_t_*` and `VREvent_t_*` chains first; they are the most compatibility-critical.
- Map which interface versions are actually exported/selected at runtime to reduce mental surface area.
- Identify generator source/templates in repo before proposing changes; treat this file as derived artifact.
- Verify runtime marshalling tests (if any) cover packing-sensitive types: `TrackedDevicePose_t`, compositor timing structs, Vulkan/dma-buf payloads.

---

## `sources/gaming/proton/vrclient_x64/vrclient_x64.spec`

**Purpose**
- Wine `.spec` export definition for `vrclient_x64`, generated from `vrclient.dll` via `winedump`.

**Important symbols / configuration**
- Exports:
  - ordinal `1`: `cdecl HmdSystemFactory(ptr ptr)`
  - ordinal `2`: `cdecl VRClientCoreFactory(ptr ptr)`
- Private initializer:
  - `@ cdecl -private vrclient_init_registry()`

**Dependencies**
- Binds loader/export behavior to Wine build system and generated stub/implementation objects.
- Relies on matching implementations of the listed factories and init routine elsewhere in the module.

**Integration role**
- Defines the DLL ABI surface that Proton/Wine loader and VR consumers resolve at runtime.
- Factories likely provide versioned interface acquisition; this pairs directly with the versioned structs in the generated header.

**Risks**
- Ordinal/signature mismatch between `.spec` and implementation will break module loading or interface resolution.
- Generated file: local manual edits can be lost on regeneration.

**Study notes**
- Confirm call sites resolve by name vs ordinal and whether both factories are required for all VR startup paths.
- Cross-check `vrclient_init_registry()` side effects to understand runtime setup prerequisites.

