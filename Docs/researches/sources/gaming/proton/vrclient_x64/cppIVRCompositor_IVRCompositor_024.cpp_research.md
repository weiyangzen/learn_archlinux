# Research: sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_024.cpp

Source group: `group-018206-81ffc8d924b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_021.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_021.cpp)
- **Purpose:** Auto-generated thunk layer for OpenVR `IVRCompositor` v021, forwarding packed call arguments to `u_IVRCompositor_IVRCompositor_021`.
- **Important symbols/config:** `NTSTATUS IVRCompositor_IVRCompositor_021_*`, `wow64_*` variants behind `#if defined(__x86_64__) || defined(__aarch64__)`, parameter structs per method, `u_Compositor_FrameTiming_103a` in wow64 timing marshalling.
- **Dependencies:** `unix_private.h`; generated `*_params` and `u_IVRCompositor_*` types; compositor enums/structs; calling convention assumes `params->u_iface` is valid.
- **Integration role:** ABI bridge between Wine/Proton RPC-style dispatch and native Unix-side OpenVR interface; handles pointer/value translation where needed, then returns wrapper status (`0`) while real API result goes into `params->_ret` where applicable.
- **Risks:** ABI/layout mismatch (especially timing structs), null/invalid pointer misuse from caller, and potential array-size marshalling hazards; wrappers are thin and perform minimal validation.
- **Study notes:** This is baseline compositor coverage (tracking, poses, timing, mirror textures, Vulkan extensions, explicit timing), with older explicit-timing signature (`bExplicitTimingMode` boolean).

## FILE: [sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_022.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_022.cpp)
- **Purpose:** Same generated bridge pattern for `IVRCompositor` v022.
- **Important symbols/config:** Uses `u_Compositor_FrameTiming_1017` (not `103a`), `SetExplicitTimingMode` now takes `eTimingMode`, adds `IsMotionSmoothingEnabled`, `IsMotionSmoothingSupported`, `IsCurrentSceneFocusAppLoading`.
- **Dependencies:** Same core dependencies as v021 plus newer compositor ABI structs/enums.
- **Integration role:** Version-specific dispatch target so Proton can bind apps expecting OpenVR compositor v022 without changing higher-level call plumbing.
- **Risks:** Version drift between v021/v022 field layouts and enum semantics; incorrect struct mapping in generated code can silently corrupt returned data.
- **Study notes:** Main deltas vs v021 are explicit-timing API evolution and motion-smoothing/status queries.

## FILE: [sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_024.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_024.cpp)
- **Purpose:** Generated v024 compositor bridge, extending v022-style surface.
- **Important symbols/config:** Adds `SetStageOverride_Async` and `ClearStageOverride`; `SetStageOverride_Async` converts Windows path to Unix path via `vrclient_dos_to_unix_path` and frees via `vrclient_free_path`.
- **Dependencies:** `unix_private.h`, path conversion helpers, stage-override render model/config structs.
- **Integration role:** Enables stage override features across Windows app ABI to Unix runtime ABI, including path translation boundary.
- **Risks:** Path conversion failures or ownership mistakes (leak/double-free risk if helper contracts change); async stage override depends on accurate size/struct compatibility (`nSizeOfRenderSettings`).
- **Study notes:** v024 is the first in this set with explicit filesystem/path boundary handling in compositor calls.

## FILE: [sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_026.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_026.cpp)
- **Purpose:** Generated v026 bridge, building on v024 plus frame-prediction/benchmark endpoints.
- **Important symbols/config:** Adds `GetCompositorBenchmarkResults`, `GetLastPosePredictionIDs`, `GetPosesForFrame` in both native and wow64 wrappers.
- **Dependencies:** Same as v024 plus benchmark result/prediction ID data structs.
- **Integration role:** Supports newer timing/benchmark introspection APIs needed by apps targeting newer compositor contracts.
- **Risks:** Prediction ID and pose buffer size mismatches can propagate directly to runtime calls; wrappers still rely on caller-provided buffer correctness.
- **Study notes:** v026 marks shift from mostly control/status APIs to instrumentation/replay-style pose retrieval.

## FILE: [sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_027.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_027.cpp)
- **Purpose:** Generated v027 compositor bridge; functionally very close to v026.
- **Important symbols/config:** Keeps v026 additions (benchmark + pose prediction APIs); minor signature-name tweak visible in `FadeGrid` param (`bFadeGridIn` naming).
- **Dependencies:** Same dependency set as v026.
- **Integration role:** Provides yet another version-pinned dispatch endpoint so runtime can satisfy apps bound to compositor interface 027.
- **Risks:** Near-duplicate files increase maintenance risk if generator templates or struct mappings diverge subtly across versions.
- **Study notes:** Best read as an ABI compatibility slice, not new logic; meaningful behavior differences likely live in interface definitions and generator inputs, not this file body.

