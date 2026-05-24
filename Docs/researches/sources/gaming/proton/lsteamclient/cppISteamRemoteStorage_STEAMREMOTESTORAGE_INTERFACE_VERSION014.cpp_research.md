# Research: sources/gaming/proton/lsteamclient/cppISteamRemoteStorage_STEAMREMOTESTORAGE_INTERFACE_VERSION014.cpp

Source group: `group-017961-8878c03c8379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/cppISteamRemoteStorage_STEAMREMOTESTORAGE_INTERFACE_VERSION014.cpp`

- **Purpose**: Auto-generated thunk layer from Proton/Wine call ABI to native Unix-side `u_ISteamRemoteStorage_*` v014 interface methods.
- **Important symbols/config**:
  - Entrypoints: `ISteamRemoteStorage_*` and `wow64_ISteamRemoteStorage_*` (enabled on `__x86_64__`/`__aarch64__`).
  - Uniform pattern: cast `args` → params struct, cast `u_iface`, call `iface->Method(...)`, store to `params->_ret`.
  - Always returns `NTSTATUS 0`; method success/failure is carried in `_ret`.
- **Dependencies**:
  - `unix_private.h` for params structs, interface types, helpers.
  - Path helpers: `steamclient_dos_to_unix_path`, `steamclient_free_path`.
  - WOW64 conversion helpers/types: `u_SteamParamStringArray_t`.
- **Integration role**:
  - Bridges Steam Remote Storage/Workshop/UGC APIs across ABI boundary.
  - Handles Win↔Unix path translation for file path arguments.
  - Converts some pointer-rich params (e.g., string arrays) in wow64 stubs before calling native iface.
- **Risks**:
  - Wrapper-level memory handling (`new`/`delete`, path alloc/free) must stay paired; leaks/regressions likely if generator logic drifts.
  - String out-parameter forwarding (`GetUGCDetails` via `_str`) relies on correct lifetime assumptions upstream.
  - Since `NTSTATUS` is always `0`, callers must not treat wrapper return as operation status.
- **Study notes**:
  - Good reference for pre-v016 RemoteStorage API surface (cloud toggles, workshop publish/update, video publish, UGC download/read).
  - Compare with v016 file to isolate interface additions rather than wrapper pattern changes.

## `sources/gaming/proton/lsteamclient/cppISteamRemoteStorage_STEAMREMOTESTORAGE_INTERFACE_VERSION016.cpp`

- **Purpose**: Same thunk architecture as v014, targeting `u_ISteamRemoteStorage_*` v016.
- **Important symbols/config**:
  - Same dual entrypoint pattern (`ISteamRemoteStorage_*` + `wow64_*`) and unconditional `return 0`.
  - New v016 methods present: `GetLocalFileChangeCount`, `GetLocalFileChange`, `BeginFileWriteBatch`, `EndFileWriteBatch`.
- **Dependencies**:
  - Same as v014: `unix_private.h`, path conversion helpers, WOW64 string-array adapters.
- **Integration role**:
  - Backward-compatible bridge for older methods plus newer local-change/batching semantics.
  - Maintains ABI-safe marshaling for both native-width and wow64 callers.
- **Risks**:
  - Added methods increase reliance on correct enum/pointer marshaling for change metadata.
  - Same status-channel risk: `_ret` vs wrapper `NTSTATUS`.
- **Study notes**:
  - Main delta vs v014 is feature surface expansion, not architectural change.
  - Useful for tracking Steam API evolution within generated thunk set.

## `sources/gaming/proton/lsteamclient/cppISteamScreenshots_STEAMSCREENSHOTS_INTERFACE_VERSION001.cpp`

- **Purpose**: ABI thunk wrappers for screenshots interface v001.
- **Important symbols/config**:
  - Methods: `WriteScreenshot`, `AddScreenshotToLibrary`, `TriggerScreenshot`, `HookScreenshots`, `SetLocation`, `TagUser`.
  - Path translation applied for library file paths in `AddScreenshotToLibrary`.
- **Dependencies**:
  - `unix_private.h`; path conversion/free helpers; wow64 conditional wrappers.
- **Integration role**:
  - Connects game-side screenshot operations to native Steam client interface.
- **Risks**:
  - Path conversion correctness directly affects screenshot file discovery/import.
  - Void Steam methods still return wrapper `NTSTATUS 0`; behavior depends on side effects only.
- **Study notes**:
  - Baseline screenshots surface; compare v002/v003 for additive API growth.

## `sources/gaming/proton/lsteamclient/cppISteamScreenshots_STEAMSCREENSHOTS_INTERFACE_VERSION002.cpp`

- **Purpose**: v002 screenshots thunk layer, same mechanics as v001.
- **Important symbols/config**:
  - Adds `TagPublishedFile` over v001.
  - Keeps same path handling and wow64 duplication pattern.
- **Dependencies**:
  - Same core headers/helpers as v001.
- **Integration role**:
  - Extends screenshot metadata linkage to workshop published files.
- **Risks**:
  - Published-file ID handling must match width/layout expectations across ABI boundary.
- **Study notes**:
  - Clean additive evolution; wrapper scaffolding remains stable.

## `sources/gaming/proton/lsteamclient/cppISteamScreenshots_STEAMSCREENSHOTS_INTERFACE_VERSION003.cpp`

- **Purpose**: v003 screenshots thunk wrappers with expanded feature set.
- **Important symbols/config**:
  - Adds `IsScreenshotsHooked` and `AddVRScreenshotToLibrary`.
  - `AddVRScreenshotToLibrary` does DOS→Unix conversion for both standard and VR image paths.
- **Dependencies**:
  - Same core thunk and path helper dependencies.
- **Integration role**:
  - Bridges advanced screenshot state query and VR-specific asset import.
- **Risks**:
  - Multi-path conversion in VR method increases conversion/lifetime error surface.
- **Study notes**:
  - Shows progression from basic screenshot capture to VR-aware pipeline.

## `sources/gaming/proton/lsteamclient/cppISteamTimeline_STEAMTIMELINE_INTERFACE_V001.cpp`

- **Purpose**: Minimal timeline interface v001 thunk bridge.
- **Important symbols/config**:
  - Methods: state description set/clear, `AddTimelineEvent`, `SetTimelineGameMode`.
  - Mostly void calls except event-related return patterns where applicable.
- **Dependencies**:
  - `unix_private.h`; wow64 wrapper generation.
- **Integration role**:
  - First-gen bridge for Steam Timeline annotations from game runtime.
- **Risks**:
  - Time-offset float arguments (`flTimeDelta`, event offsets/duration) are precision-sensitive across ABI boundaries.
- **Study notes**:
  - Useful baseline before v004 API redesign/expansion.

## `sources/gaming/proton/lsteamclient/cppISteamTimeline_STEAMTIMELINE_INTERFACE_V004.cpp`

- **Purpose**: Rich timeline v004 thunk layer with event lifecycle and game-phase controls.
- **Important symbols/config**:
  - Tooltip API (`Set/ClearTimelineTooltip`) replaces/renames earlier state-description concept.
  - Event APIs now split into instantaneous/range/start-update-end/remove.
  - Adds recording existence queries and game phase APIs (`StartGamePhase`, attributes/tags, overlay openers).
- **Dependencies**:
  - Same auto-generated wrapper dependencies; wow64 variants for all methods.
- **Integration role**:
  - Bridges complex timeline UX integration (clips, phases, overlay navigation) into Steam client.
- **Risks**:
  - Event handle lifecycle (`ulEvent`) correctness is critical; misuse can orphan or misaddress timeline entries.
  - Many void methods mean silent failures can be hard to detect unless upstream validates side effects/callbacks.
- **Study notes**:
  - Major semantic expansion vs v001; important file for modern Timeline feature mapping.

## `sources/gaming/proton/lsteamclient/cppISteamUGC_STEAMUGC_INTERFACE_VERSION001.cpp`

- **Purpose**: Early UGC query/filter/detail thunk layer.
- **Important symbols/config**:
  - Query creation/send/result/release APIs plus filter toggles (`AddRequiredTag`, `SetSearchText`, etc.).
  - `GetQueryUGCResult` marshals `u_SteamUGCDetails_t_126`.
  - `RequestUGCDetails` here takes only published file ID.
- **Dependencies**:
  - `unix_private.h`; wow64 wrappers; UGC details compatibility structs.
- **Integration role**:
  - Supports reading/browsing workshop/UGC metadata across ABI boundary.
- **Risks**:
  - Parameter symbol `eMatchingeMatchingUGCTypeFileType` looks generator-derived/awkward; potential mismatch hotspot across versions.
  - Struct-version correctness is critical (`_126` layout assumptions).
- **Study notes**:
  - Represents query-centric UGC API before item creation/update management appears.

## `sources/gaming/proton/lsteamclient/cppISteamUGC_STEAMUGC_INTERFACE_VERSION002.cpp`

- **Purpose**: UGC v002 thunk layer; extends v001 from query-only to full item lifecycle.
- **Important symbols/config**:
  - Retains query/filter methods; `GetQueryUGCResult` now marshals `u_SteamUGCDetails_t_128x`.
  - Adds cache control (`SetAllowCachedResponse`) and `RequestUGCDetails` with max-age.
  - New item management: `CreateItem`, `StartItemUpdate`, metadata setters, content/preview path setters, submit/progress, subscribe/unsubscribe, install/update info.
  - `GetItemInstallInfo` performs Unix→DOS path back-conversion via `steamclient_unix_path_to_dos_path`.
- **Dependencies**:
  - `unix_private.h`, path translation helpers (both directions), wow64 string-array adapters, updated UGC detail structs.
- **Integration role**:
  - Core bridge for workshop authoring/subscription workflows in addition to discovery.
- **Risks**:
  - Mixed pointer ownership (`new const u_SteamParamStringArray_t`) in wow64 tag methods needs strict generator consistency.
  - Bi-directional path conversion in install-info/content/preview paths is easy to regress.
  - Struct layout drift (`128x`) can break data integrity if paired headers diverge.
- **Study notes**:
  - Key transition file showing how Proton’s thunk surface scales from read-only UGC to full CRUD/update and install-state flows.

