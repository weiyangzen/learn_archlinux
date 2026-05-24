## `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00004-of-00008`)

**Purpose**
- This chunk is generated ABI marshalling metadata for `IVROverlay` interface calls, covering versions `014` through at least `024`.
- For each API method, it defines two wire structs: native (`IVROverlay_*_params`) and WOW64 (`wow64_IVROverlay_*_params`) with 32-bit pointer wrappers.

**Important symbols/config**
- Core framing fields: `struct u_iface`, return slots like `_ret` (`uint32_t`, `uint64_t`, `int8_t`), and occasional `struct u_buffer _ret`.
- Cross-arch pointer translation: `W32_PTR(...)` macro in all WOW64 variants.
- Versioned event payload ABI changes are explicit:
  - `PollNextOverlayEvent` uses `w_VREvent_t_106` (v016), `w_VREvent_t_1011` (v017), `w_VREvent_t_1016` (v018), `w_VREvent_t_1322` (v019+).
- Notable API surface growth seen in this range:
  - v017 adds dual-analog transform methods.
  - v021 adds curvature methods.
  - v022 adds cursor transform/cursor override and laser haptic methods.
- Texture raw upload signature changes:
  - older: `unDepth`
  - v022+: `unBytesPerPixel`

**Dependencies**
- SteamVR/OpenVR-type structs and enums: `HmdMatrix34_t`, `HmdRect2_t`, `HmdVector2_t`, `HmdColor_t`, `VRTextureBounds_t`, `VROverlayIntersection*`.
- Texture/event wrapper types: `w_Texture_t`, `w32_Texture_t`, versioned `w_VREvent_t_*`.
- Internal unixlib ABI helpers: `u_iface`, `u_buffer`, `W32_PTR`.

**Integration role**
- Acts as the contract between generated dispatch code and runtime handlers for VR overlay calls.
- Ensures method-level binary compatibility across interface versions and 32/64-bit boundaries inside Proton’s VR client bridge.

**Risks**
- ABI fragility: any mismatch in field order/type/packing between these structs and dispatcher/consumer code will corrupt calls.
- WOW64 pointer conversion risk: wrong `W32_PTR` mapping or missing conversion can break memory access.
- Version skew risk: event/type changes across `IVROverlay` versions can cause silent misdecode if wrong struct variant is used.
- Semantic migration risk around `SetOverlayRaw` (`unDepth` vs `unBytesPerPixel`) when supporting mixed versions.

**Study notes**
- Treat this file as generated; hand edits are high-risk and likely overwritten.
- When debugging overlay issues, map failing call by exact interface version and method name first, then verify native vs WOW64 struct pairing.
- For regressions around input/events, prioritize checking `PollNextOverlayEvent` type version alignment.
- Chunk ends mid-definition (`IVROverlay_IVROverlay_024_*`), so complete method coverage for v024 is in later chunks.
