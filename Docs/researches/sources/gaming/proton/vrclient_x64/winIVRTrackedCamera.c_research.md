# Research: sources/gaming/proton/vrclient_x64/winIVRTrackedCamera.c

Source group: `group-018226-2c1b9b28ff80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/winIVRRenderModels.c`

- **Purpose**: Auto-generated Windows-side bridge for `IVRRenderModels` interface versions `001`, `002`, `004`, `005`, `006`, forwarding calls to Unix-side implementation via `VRCLIENT_CALL`.
- **Important symbols/config**:
  - Per-method wrappers: `DEFINE_THISCALL_WRAPPER(...)` + typed forwarding functions building `..._params`.
  - Versioned vtables: `winIVRRenderModels_IVRRenderModels_00x_vtable` with `DEFINE_RTTI_DATA0`.
  - Object lifecycle: `create_*`, `destroy_*`.
  - FnTable path: `create_*_FnTable` allocates `thunk` array and runtime vtable; `destroy_*_FnTable` releases thunk memory via `VirtualFree`.
  - Mixed ownership helpers: string return path uses `get_unix_buffer(...)` for `GetRenderModelErrorNameFromEnum`.
- **Dependencies**:
  - `vrclient_private.h`, `flatapi.h`, Wine debug/heap APIs, thunk helpers (`alloc_thunks`, `init_thunk`), `VRCLIENT_CALL`.
  - External implementations for some methods are declared `extern` (not implemented in this file), e.g. async load/texture methods.
- **Integration role**:
  - Acts as ABI shim between Win32 COM-like callers and Proton/OpenVR Unix backend.
  - Maintains compatibility across multiple OpenVR interface revisions in one compilation unit.
  - Supports both static asm vtable and dynamically thunked function-table mode.
- **Risks**:
  - Signature drift risk across versions (e.g., `GetComponentState` arg shapes differ by version).
  - Struct version mismatches (`w_RenderModel_TextureMap_t_090` vs `_1237`) can corrupt memory if paired incorrectly.
  - Thunk arg-count/flag mismatch would silently break calling convention marshalling.
  - Auto-generated file: manual edits will be overwritten.
- **Study notes**:
  - Track API evolution by comparing vtable method additions (`002` adds texture ops, `004+` async/D3D11, `005+` URL/path/error helpers, `006` device-path component state).
  - For bugs, inspect matching `..._params` struct definitions and Unix-side handler names first.

## `sources/gaming/proton/vrclient_x64/winIVRResources.c`

- **Purpose**: Auto-generated shim for `IVRResources_001` (`LoadSharedResource`, `GetResourceFullPath`).
- **Important symbols/config**:
  - Two wrappers + one versioned vtable.
  - Standard `create/destroy` and thunked `FnTable` creation/destruction.
- **Dependencies**:
  - Same core bridge stack: `vrclient_private.h`, `flatapi.h`, `VRCLIENT_CALL`, thunk allocator/helpers.
- **Integration role**:
  - Provides resource-loading/path-resolution calls from Windows VR apps into Unix runtime resource subsystem.
- **Risks**:
  - Buffer length correctness is caller-sensitive (`unBufferLen`), no local validation beyond forwarding.
  - As generated glue, behavior depends entirely on backend implementation.
- **Study notes**:
  - This file is low-complexity; best debug point is backend handler and returned size/error semantics.

## `sources/gaming/proton/vrclient_x64/winIVRScreenshots.c`

- **Purpose**: Auto-generated bridge for `IVRScreenshots_001` screenshot request/query/update APIs.
- **Important symbols/config**:
  - Methods: `RequestScreenshot`, `HookScreenshot`, property queries, progress updates, stereo capture, submit.
  - Thunk setup marks `UpdateScreenshotProgress` with a special `init_thunk(..., TRUE, FALSE)` flag (likely float-related marshalling handling).
- **Dependencies**:
  - Shared vrclient bridge headers/macros, thunk infra, Wine heap APIs.
- **Integration role**:
  - Exposes screenshot workflow from Windows app to SteamVR/OpenVR backend through uniform param-packet forwarding.
- **Risks**:
  - Path/filename inputs and buffer sizes are forwarded directly; backend must enforce safety/validation.
  - Float progress method is convention-sensitive.
- **Study notes**:
  - If screenshot failures occur, correlate handle lifecycle (`Request`/`TakeStereo` -> `Submit`) and backend error codes.

## `sources/gaming/proton/vrclient_x64/winIVRSettings.c`

- **Purpose**: Auto-generated compatibility layer for `IVRSettings` versions `001`, `002`, `003`.
- **Important symbols/config**:
  - Common CRUD-like settings methods across versions with shifting signatures.
  - `001`: getters include default values; includes `Sync`.
  - `002`: still has `Sync`, but getter signatures remove explicit default-value parameters.
  - `003`: `Sync` removed; otherwise similar to `002`.
  - Error-name methods return via `get_unix_buffer(...)`.
  - Float methods use special thunk flags in FnTable init.
- **Dependencies**:
  - Same vrclient bridge core + thunk machinery.
- **Integration role**:
  - Stabilizes Windows app expectations while backend may expose different revisioned settings contracts.
- **Risks**:
  - High chance of wrong-version call wiring due to subtle signature differences.
  - Error pointer handling (`peError`) is pass-through; null/invalid pointers can fail in backend.
- **Study notes**:
  - When tracing config bugs, verify interface version selected by caller before inspecting key/value behavior.
  - Distinguish semantic absence of key vs transport/marshalling failure via returned error enums.

## `sources/gaming/proton/vrclient_x64/winIVRTrackedCamera.c`

- **Purpose**: Auto-generated bridge for `IVRTrackedCamera` versions `001`–`006`, covering major API evolution from legacy stream controls to handle-based streaming and GPU texture retrieval.
- **Important symbols/config**:
  - `001`: legacy per-device stream start/stop/pause, frame polling, distortion/projection.
  - `002`: introduces service handle model and frame buffer retrieval.
  - `003/004`: adds texture size + D3D11/GL texture retrieval APIs.
  - `005/006`: add `nCameraIndex` in intrinsics/projection; `006` adds tracking-space set/get.
  - Versioned frame-header adaptation in `004+` for buffer/texture calls:
    - local `w_CameraVideoStreamFrameHeader_t_1017`
    - size clamp via `min(...)`
    - pre/post `memcpy(...)` around `VRCLIENT_CALL`.
  - Mixed handle width transition: pointer-like handles in older versions vs `uint64_t` in newer ones.
  - `001` has `extern ... GetVideoStreamFrame(...)` (implemented elsewhere).
- **Dependencies**:
  - Standard bridge headers/macros, thunk infra, memory helpers (`memcpy`, `min`), Wine heap/virtual memory APIs.
- **Integration role**:
  - Critical interop layer for camera passthrough and compositor-adjacent video texture paths across API generations.
- **Risks**:
  - Handle-type and struct-version mismatches are high-impact (can break streaming or cause memory corruption).
  - Naming inconsistency (`GetCameraIntrinisics` typo in `002`) can complicate symbol tracing.
  - Float/matrix-heavy methods use special thunk flags; calling-convention errors can surface as subtle math/pose failures.
- **Study notes**:
  - Debug by version first, then by transport mode (CPU frame buffer vs D3D11 vs GL).
  - For header corruption issues, inspect `nFrameHeaderSize` clamping/copy logic and matching backend struct layout.

