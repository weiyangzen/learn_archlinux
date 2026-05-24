# Research: sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_014.cpp

Source group: `group-018211-8d631dc62988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_013.cpp`

**Purpose**
- Auto-generated thunk layer for OpenVR `IVROverlay` interface version `013`.
- Converts generic `void *args` call packets into typed param structs, then forwards to `u_IVROverlay_IVROverlay_013` methods.

**Important symbols/configuration**
- Entrypoint pattern: `NTSTATUS IVROverlay_IVROverlay_013_<Method>(void *args)`.
- WOW64 variant pattern (on `__x86_64__`/`__aarch64__`): `wow64_IVROverlay_IVROverlay_013_<Method>`.
- Return behavior: wrapper returns `0` (`NTSTATUS` success), real API result goes to `params->_ret`.
- Special handling:
  - `PollNextOverlayEvent` marshals through `u_VREvent_t_103`.
  - `SetOverlayFromFile` uses `vrclient_dos_to_unix_path()` and `vrclient_free_path()`.
  - WOW64 `GetOverlayTexture` uses temporary native pointer and writes back.

**Dependencies**
- `unix_private.h` for type definitions, param structs, interface structs, helper funcs.
- Underlying Unix-side OpenVR implementation via `iface->...` virtual calls.

**Integration role**
- Acts as ABI glue between Windows/Proton call conventions and Unix OpenVR runtime for overlay operations (creation, transform, visibility, textures, input, dashboard/keyboard).

**Risks**
- Generated ABI coupling: any mismatch between param structs and true OpenVR v013 signatures breaks calls silently.
- Wrappers always return `NTSTATUS 0`; transport-level failures are not surfaced via NTSTATUS.
- `PollNextOverlayEvent` uses fixed internal event struct sizing strategy; version/size drift is a compatibility risk.
- Manual edits are unsafe (`auto-generated` header).

**Study notes**
- v013 event bridge uses `u_VREvent_t_103`.
- `GetOverlayTexture` here uses older signature (`pAPI`, no texture-bounds out arg).

---

### `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_014.cpp`

**Purpose**
- Same generated thunk architecture as v013, targeting `u_IVROverlay_IVROverlay_014`.

**Important symbols/configuration**
- Same dual-wrapper pattern (`IVROverlay_...` + `wow64_...`) and `_ret` return channel.
- Version-specific updates visible in wrappers:
  - `PollNextOverlayEvent` now marshals `u_VREvent_t_106`.
  - `GetOverlayTexture` signature includes `pAPIType` and `pTextureBounds`.
  - Adds methods not present in shown v013 file: `GetOverlayFlags`, `ShowMessageOverlay`.

**Dependencies**
- Same core dependency set: `unix_private.h`, generated param structs, underlying Unix `iface`.

**Integration role**
- Provides v014-compatible bridging for Proton VR clients while preserving cross-arch thunking behavior.

**Risks**
- Same ABI fragility and NTSTATUS masking as v013.
- Extra output parameters in newer `GetOverlayTexture` increase pointer-marshalling risk for WOW64 paths.
- Message overlay API addition means behavior divergence vs older versions if caller/runtime version assumptions are wrong.

**Study notes**
- v014 is a meaningful interface step-up over v013: newer event struct and expanded overlay texture/message APIs.
- Good comparison point for compatibility matrix work.

---

### `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_016.cpp`

**Purpose**
- Generated thunk/shim for `IVROverlay` interface version `016`, forwarding to `u_IVROverlay_IVROverlay_016`.

**Important symbols/configuration**
- Same wrapper conventions (`args` cast, `iface` cast, `_ret` assignment, `return 0`).
- Retains v014-era features (`GetOverlayFlags`, `ShowMessageOverlay`) and extends further:
  - `SetOverlayName` (mutable overlay naming).
  - `GetOverlayRenderModel` / `SetOverlayRenderModel`.
  - `GetOverlayTransformOverlayRelative` / `SetOverlayTransformOverlayRelative`.
  - `CloseMessageOverlay`.
- Uses `u_VREvent_t_106` for event marshaling.
- Path conversion logic remains for `SetOverlayFromFile`.

**Dependencies**
- Same foundational dependency on `unix_private.h` and generated vrclient thunk types/helpers.

**Integration role**
- Newer compatibility bridge for apps expecting richer overlay semantics (render model control, overlay-relative transforms, message overlay lifecycle).

**Risks**
- Version drift risk increases with larger API surface.
- Overlay-relative transform and render-model calls add more structured pointer arguments; marshaling correctness is critical.
- Same generated-code maintenance constraint: regenerate instead of hand-edit.

**Study notes**
- v016 appears to be a superset progression from v014 with additional transform/render-model/message lifecycle capabilities.
- For research, track these symbols as key checkpoints for runtime compatibility across Proton/OpenVR interface versions.

