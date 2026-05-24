# Research: sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_013.cpp

Source group: `group-018205-4b30139f4881`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_013.cpp`
- **Purpose:** Auto-generated syscall/thunk layer for `IVRCompositor` v013; unpacks `*_params`, casts `u_iface`, forwards to Unix-side interface.
- **Key symbols/config:** `NTSTATUS` entrypoints; paired `wow64_...` wrappers behind `#if defined(__x86_64__) || defined(__aarch64__)`; frame timing marshalling uses `u_Compositor_FrameTiming_0915` in wow64 path.
- **Dependencies:** `unix_private.h` for param structs, `u_IVRCompositor_IVRCompositor_013`, timing structs, and ABI type aliases.
- **Integration role:** ABI bridge between Windows-facing Proton vrclient calls and native compositor implementation.
- **Risks:** ABI drift if generated structs/interface signatures diverge; pointer-bearing calls (`WaitGetPoses`, pose outputs) depend on caller-provided valid buffers; no explicit validation here.
- **Study notes:** v013 includes core tracking/pose/timing/fade/mirror-window controls and ends at `ForceInterleavedReprojectionOn`.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_014.cpp`
- **Purpose:** Same thunk pattern for compositor API v014.
- **Key symbols/config:** Adds wrappers for `ForceReconnectProcess` and `SuspendRendering`; wow64 `GetFrameTiming` uses `u_Compositor_FrameTiming_0920`.
- **Dependencies:** Same runtime glue via `unix_private.h`, but bound to `u_IVRCompositor_IVRCompositor_014` + v014 param structs.
- **Integration role:** Versioned dispatch layer allowing older/newer OpenVR compositor contracts to coexist.
- **Risks:** Cross-version timing-struct mismatch risk (0915→0920 transition); suspend/reconnect calls can affect compositor lifecycle/state globally.
- **Study notes:** Functional delta from v013 is primarily lifecycle/control additions plus timing struct revision.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_015.cpp`
- **Purpose:** v015 thunk file extending compositor surface.
- **Key symbols/config:** New wrappers include `GetCumulativeStats`, screenshot APIs (`RequestScreenshot`, `GetCurrentScreenshotType`), and mirror texture interop (`GetMirrorTextureD3D11/GL`, `ReleaseSharedGLTexture`, lock/unlock shared GL texture).
- **Dependencies:** Adds reliance on graphics interop pointer types/handles conveyed through `void*` and output pointers.
- **Integration role:** Bridges telemetry + screenshot + graphics sharing APIs between Windows client and Unix compositor backend.
- **Risks:** Resource ownership/lifetime hazards for D3D11 SRV and GL shared handles; lock/unlock misuse can deadlock or leak access; minimal guardrails in thunks.
- **Study notes:** First version in this set with broad capture/interop features; still uses `u_Compositor_FrameTiming_0920` in wow64 timing marshalling.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_016.cpp`
- **Purpose:** v016 wrapper set with similar API breadth to v015 minus screenshot calls.
- **Key symbols/config:** `GetFrameTiming` marshalling with `u_Compositor_FrameTiming_102` appears in both normal and wow64 paths (not only wow64).
- **Dependencies:** `u_IVRCompositor_IVRCompositor_016` and updated timing struct version.
- **Integration role:** Maintains compatibility with v016 compositor ABI while preserving mirror texture and lifecycle controls.
- **Risks:** Struct-version correctness becomes stricter because both paths perform translation; pointer-based interop risks remain unchanged.
- **Study notes:** Notable shift is timing struct upgrade (to `_102`) and explicit marshalling in non-wow64 path.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_017.cpp`
- **Purpose:** v017 thunk layer with additional frame-history API.
- **Key symbols/config:** Adds `GetFrameTimings`; wow64 translation uses `u_Compositor_FrameTiming_103a` for both single and multi-frame timing calls.
- **Dependencies:** Updated timing struct and v017 interface definitions from `unix_private.h`.
- **Integration role:** Enables clients to request broader compositor timing history while preserving prior v016 controls.
- **Risks:** `GetFrameTimings` buffer semantics are caller-driven (`pTiming`, `nFrames`) with no local size validation; marshalling errors here can corrupt timing data.
- **Study notes:** Version focuses on timing observability expansion rather than new rendering-control primitives.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_018.cpp`
- **Purpose:** v018 wrappers extend fade/grid state introspection.
- **Key symbols/config:** New `GetCurrentFadeColor` and `GetCurrentGridAlpha`; direct write via `*params->_ret` for fade color return object.
- **Dependencies:** `u_IVRCompositor_IVRCompositor_018`, `u_Compositor_FrameTiming_103a`, and associated param/result structs.
- **Integration role:** Adds readback APIs for compositor visual-transition state (fade/grid), useful for UI/state sync.
- **Risks:** `*params->_ret` assumes non-null output pointer; if caller violates contract, thunk can crash.
- **Study notes:** Mostly incremental over v017, centered on visual state query methods.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_019.cpp`
- **Purpose:** v019 thunk layer adds Vulkan extension query support.
- **Key symbols/config:** New `GetVulkanInstanceExtensionsRequired(pchValue, unBufferSize)` wrapper; retains prior 103a timing and mirror interop APIs.
- **Dependencies:** String-buffer ABI behavior depends on caller-provided buffer and size conventions.
- **Integration role:** Critical bridge for Vulkan-capable VR apps to discover compositor-required instance extensions through Proton boundary.
- **Risks:** Buffer sizing/truncation semantics entirely delegated to underlying iface; thunk does not sanitize `pchValue`/`unBufferSize`.
- **Study notes:** Major functional delta from v018 is Vulkan bootstrap compatibility.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_020.cpp`
- **Purpose:** v020 wrappers continue v019 surface with D3D11 mirror-release addition.
- **Key symbols/config:** New `ReleaseMirrorTextureD3D11`; retains `GetVulkanInstanceExtensionsRequired` and prior mirror/GL/Vulkan/timing calls.
- **Dependencies:** D3D11 mirror lifecycle now explicit through separate release call on SRV pointer.
- **Integration role:** Improves explicit resource-management handshake for D3D11 mirror textures across ABI boundary.
- **Risks:** Incorrect pairing of `GetMirrorTextureD3D11` and `ReleaseMirrorTextureD3D11` can leak or prematurely free shared resources.
- **Study notes:** v020’s meaningful change is mirror-texture lifecycle completeness for D3D11 interop.

