## CHUNK Notes: `sources/gaming/proton/vrclient_x64/unix_private_generated.h` (chunk-58fc842af7af-00003-of-00004)

### Purpose
This chunk is an auto-generated syscall/thunk prototype block for Proton’s `vrclient_x64` bridge, mapping many OpenVR/SteamVR interface methods to `NTSTATUS`-returning entrypoints. It primarily covers `IVROverlay*` APIs (many historical versions), then `IVRRenderModels`, `IVRResources`, `IVRScreenshots`, and `IVRSettings`.

### Important symbols and configuration patterns
- Naming pattern: `Interface_InterfaceVersion_Method`, e.g. `IVROverlay_IVROverlay_022_SetOverlayTransformCursor`.
- Dual ABI pattern per method:
  - native thunk: `IVR...(...)`
  - WoW64 thunk: `wow64_IVR...(...)`
- All entrypoints use `NTSTATUS` and `void *` marshaled argument blocks, indicating generated call-pack dispatch rather than typed C signatures.
- Versioned interface fan-out is extensive (`IVROverlay_001` through at least `_028` in this chunk), showing strict compatibility with multiple SteamVR interface revisions.

### Dependency signals
- Depends on Windows/NT-style status contract (`NTSTATUS`) and WoW64 cross-arch mediation.
- Depends on OpenVR interface versioning semantics (`IVROverlay_00x`, `IVRRenderModels_00x`, etc.).
- Implies adjacent generated marshalling structs/dispatch code elsewhere in the same generated pipeline.

### Integration role
- Acts as a low-level ABI boundary between client code and runtime-specific implementations.
- Provides stable exported thunk names for runtime dispatch across API versions and architectures (64-bit + WoW64 callers).
- Serves as a compatibility layer so Proton can route legacy and newer VR interface calls without requiring one single API revision.

### Notable API evolution visible in this chunk
- `IVROverlay` grows from basic CRUD/visibility/texture ops to advanced features:
  - dashboard + keyboard flow (`ShowKeyboardForOverlay`, `SetKeyboardPositionForOverlay`)
  - focus/navigation (`GetGamepadFocusOverlay`, neighbor movement)
  - geometry/interaction controls (`SetOverlayIntersectionMask`, cursor/projection transforms, curvature/pre-curve pitch)
  - sync and composition additions (`WaitFrameSync`, subview overlays in `_028`)
- `IVRRenderModels` evolves from sync model loading to async texture/model APIs and D3D11-specific paths.
- `IVRSettings` appears in typed getter/setter variants across versions (`_001`, `_002`).

### Risks
- `void *` marshalling removes compile-time type safety; correctness relies entirely on generated packing/unpacking.
- High risk of ABI breakage if struct layout or method ordering drifts from OpenVR definitions.
- Massive duplication across versions increases maintenance/debug complexity when generation inputs change.
- Chunk is partial/truncated (ends mid-symbol), so full interface coverage and consistency checks require adjacent chunks.
- Minor anomaly at chunk start (`ons_002_RemoveNotification`) suggests boundary cut or token clipping; verify in full file.

### Study notes
- Best way to reason about behavior is by diffing version deltas (`_021` → `_022` → `_024` → `_026` → `_028`) to see exactly when capabilities were introduced.
- Map each thunk name to its marshalling struct and implementation target in generated `.c/.cpp` files.
- Validate WoW64/native parity automatically (symbol count + method-name matching) to catch generation regressions early.
