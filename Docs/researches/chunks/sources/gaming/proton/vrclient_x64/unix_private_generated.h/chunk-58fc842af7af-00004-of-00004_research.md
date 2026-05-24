### CHUNK Notes — `sources/gaming/proton/vrclient_x64/unix_private_generated.h` (chunk 4/4)

**Purpose**
- This chunk is a generated declaration block for VR interface thunk entrypoints, not implementation logic.
- It enumerates exported wrapper functions for multiple OpenVR interface versions, mainly `IVRSettings`, `IVRSystem`, and `IVRTrackedCamera`.

**Important symbols / configuration**
- Function naming pattern:  
  - Native path: `IVR<Interface>_<Version>_<Method>(void *)`  
  - 32-bit compatibility path: `wow64_IVR<Interface>_<Version>_<Method>(void *)`
- Return type is almost always `NTSTATUS`, indicating Windows-style status propagation in the bridge layer.
- `void *`-only signatures imply argument packing/unpacking is handled by generated marshalling code elsewhere.
- `extern "C"` guard at end confirms C linkage for symbol stability across C/C++.

**Observed API coverage in this chunk**
- `IVRSettings`: v002–v003 methods (`Set/Get*`, section/key removal, error-name mapping).
- `IVRSystem`: broad version ladder (`003` up through `026`) with evolving method surface:
  - Core rendering/tracking/event methods repeated across versions.
  - Later-version additions visible (examples: controller role mapping, `GetOutputDevice`, array property retrieval, quit-ack APIs, runtime/app container path queries, distortion set/foveation, SDK version setter).
- `IVRTrackedCamera`: versions `001`–`006`, moving from early stream controls to newer texture/space methods.

**Dependencies and integration role**
- Depends on generated interface/version maps and thunk marshalling infrastructure.
- Integrates as part of Proton/Wine VR client interop, exposing many OpenVR ABI-versioned entrypoints plus WOW64 variants for mixed-arch processes.

**Risks**
- High ABI fragility: incorrect marshalling for any `void *` payload can break calls silently.
- Version-drift risk: many near-duplicate declarations increase chance of missing/incorrect method coverage when OpenVR updates.
- WOW64 parity risk: native and `wow64_` paths must stay behaviorally aligned.
- Large generated surface complicates manual review; regressions are likely to hide in per-version deltas.

**Study notes**
- Treat this file as generated contract metadata; verify behavior in corresponding generated source/thunk tables.
- For auditing, diff by interface version to identify first appearance/removal of methods.
- Prioritize tests around boundary methods added in newer versions (`019+`, `023`, `026`) and cross-check WOW64/native equivalence.
