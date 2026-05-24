# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamunifiedmessages.h

Source group: `group-018093-6281d61e5fc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamremotestorage.h`
- **Purpose:** Defines `ISteamRemoteStorage` for Steam Cloud file IO and legacy Workshop/UGC publishing/subscription flows.
- **Important symbols/config:** size limits (`k_unMaxCloudFileChunkSize`), handle typedefs (`UGCHandle_t`, `PublishedFileId_t`), platform mask (`ERemoteStoragePlatform`), UGC read mode (`EUGCReadAction`), interface version `STEAMREMOTESTORAGE_INTERFACE_VERSION014`.
- **Dependencies:** Includes `isteamclient.h`; many callbacks use `EResult`, `AppId_t`, `CSteamID`, `SteamAPICall_t`.
- **Integration role:** Acts as the older storage/workshop API surface; many other headers reuse its types/constants (especially UGC/workshop IDs and enums).
- **Risks/study notes:** Heavy async callback usage requires strict callback-ID/type matching; filename normalization to lowercase can surprise callers; large-file read/write constraints (chunking) must be respected; PS3-only sync branch is conditionally compiled.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamscreenshots.h`
- **Purpose:** Screenshot library/overlay integration API (`ISteamScreenshots`).
- **Important symbols/config:** `ScreenshotHandle`, max tag counts, `k_ScreenshotThumbWidth=200`, VR screenshot types (`EVRScreenshotType`), interface version `STEAMSCREENSHOTS_INTERFACE_VERSION003`.
- **Dependencies:** Includes `isteamclient.h`; uses `PublishedFileId_t` from remote storage headers in practice.
- **Integration role:** Bridges in-game capture to Steam screenshot pipeline, plus metadata/tagging and optional screenshot-hook mode.
- **Risks/study notes:** Hook mode shifts responsibility to game (`ScreenshotRequested_t`); thumbnail size/aspect rules are strict; handle lifetime is process-scoped only.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamugc.h`
- **Purpose:** Main Steam Workshop/UGC query, publish/update, subscribe, install, and tracking interface (`ISteamUGC`).
- **Important symbols/config:** query/update handles, query/filter enums (`EUGCQuery`, `EUGCMatchingUGCType`), item state/update enums (`EItemState`, `EItemUpdateStatus`), `SteamUGCDetails_t`, interface version `STEAMUGC_INTERFACE_VERSION010`.
- **Dependencies:** Includes `isteamclient.h`; depends on remote-storage-defined types/enums (`PublishedFileId_t`, `EWorkshopFileType`, visibility/tag limits).
- **Integration role:** Newer UGC API replacing older `ISteamRemoteStorage` publish/query paths for most Workshop operations.
- **Risks/study notes:** Handle lifecycle discipline is critical (`ReleaseQueryUGCRequest`); many optional return flags can increase payload/IPC overhead; deprecated `RequestUGCDetails` remains for compatibility.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamunifiedmessages.h`
- **Purpose:** Binary RPC-style service messaging interface (`ISteamUnifiedMessages`).
- **Important symbols/config:** `ClientUnifiedMessageHandle`, `SendMethod`/`GetMethodResponse*`/`ReleaseMethod`, interface version `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`.
- **Dependencies:** Callback packing macros require `isteamclient.h` to define pack mode and callback IDs.
- **Integration role:** Low-level path for service method calls where higher-level typed APIs are unavailable.
- **Risks/study notes:** Manual response buffer sizing and explicit release introduce leak/mis-size risk; minimal type safety (binary blobs + service-method strings).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamuser.h`
- **Purpose:** User/session identity, auth tickets, voice capture/compression, app-ticket and account-security status API.
- **Important symbols/config:** `ISteamUser`, interface version `SteamUser019`, core callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `GetAuthSessionTicketResponse_t`).
- **Dependencies:** Includes `isteamclient.h`; broad dependency on shared Steam core types/enums.
- **Integration role:** Foundational runtime identity/auth interface used by multiplayer, entitlement checks, and user-level flows.
- **Risks/study notes:** Auth ticket lifecycle is stateful (`GetAuthSessionTicket`/`BeginAuthSession`/`End`/`Cancel`); deprecated “uncompressed voice” path has caveats; many calls are async and require callback pump.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamuserstats.h`
- **Purpose:** Stats, achievements, leaderboards, and global stats interface (`ISteamUserStats`).
- **Important symbols/config:** leaderboard handles/types, stat name/leaderboard limits, `LeaderboardEntry_t` with optional `UGCHandle_t`, interface version `STEAMUSERSTATS_INTERFACE_VERSION011`.
- **Dependencies:** Includes `isteamclient.h` and `isteamremotestorage.h` (UGC attachment on leaderboard entries).
- **Integration role:** Game telemetry/progression surface plus leaderboard upload/download and aggregation access.
- **Risks/study notes:** Async-heavy contract (find/download/upload callbacks); entry handles are transient after reading; callback ID collision is present here (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both use `+12`), worth validating against upstream SDK behavior.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamutils.h`
- **Purpose:** Misc process/global utility API (`ISteamUtils`) for time, overlay, image extraction, async-call status, platform UI helpers.
- **Important symbols/config:** `ESteamAPICallFailure`, gamepad text input enums, `SteamAPIWarningMessageHook_t`, interface version `SteamUtils009`.
- **Dependencies:** Includes `isteamclient.h`; callback pack macros and shared result/callback IDs.
- **Integration role:** Support layer used by many systems for callback plumbing (`GetAPICallResult`), diagnostics (`GetIPCCallCount`), and overlay/runtime environment checks.
- **Risks/study notes:** Misusing `GetAPICallResult` callback type causes `k_ESteamAPICallFailureMismatchedCallback`; overlay-present contract matters for event-driven render loops.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamvideo.h`
- **Purpose:** Steam Video/broadcast API (`ISteamVideo`) for video URL lookup, broadcast state, OPF settings.
- **Important symbols/config:** interface version `STEAMVIDEO_INTERFACE_V002`, callbacks defined through `DEFINE_CALLBACK` macros (`GetVideoURLResult_t`, `GetOPFSettingsResult_t`).
- **Dependencies:** Includes `isteamclient.h` and callback macro infrastructure.
- **Integration role:** Niche API surface consumed by clients needing Steam-hosted video metadata/stream endpoints.
- **Risks/study notes:** Unusual macro-based callback struct generation can complicate bindings compared with plain `struct` callbacks in other headers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/matchmakingtypes.h`
- **Purpose:** Shared matchmaking data types for server browser/query APIs.
- **Important symbols/config:** server field size constants, `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** Uses C runtime headers (`stdio.h`, `string.h`) and shared Steam primitive types; optional `netadr_t` interop under `NETADR_H`.
- **Integration role:** Core DTO-style layer passed through matchmaking server list/ping/rules/player APIs.
- **Risks/study notes:** `servernetadr_t::ToString` uses rotating static buffers (not thread-safe); key/value copy uses `strncpy` with truncation; byte-order branch affects displayed IP text.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api.h`
- **Purpose:** Primary C++ entry header aggregating Steam interfaces, init/shutdown, callback registration, and helper templates/macros.
- **Important symbols/config:** `S_API` export macro, `SteamAPI_Init/Shutdown/RunCallbacks`, global accessors (`SteamUser()`, etc.), `CSteamAPIContext` (deprecated), callback helpers (`STEAM_CALLBACK`, `CCallResult`, `CCallback`).
- **Dependencies:** Includes almost all `isteam*.h` interfaces and then `steam_api_internal.h`.
- **Integration role:** Central integration point for apps linking Steamworks C++ API.
- **Risks/study notes:** Header warns not to cache interface pointers across modules; callback dispatch threading rules matter (`SteamAPI_RunCallbacks` may execute on caller thread).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api_flat.h`
- **Purpose:** Auto-generated flat C ABI for non-C++ bindings.
- **Important symbols/config:** primitive typedef block, callback ID constants, large set of `SteamAPI_ISteam*_*` flat wrappers mirroring C++ methods.
- **Dependencies:** Relies on Steam enums/types/macros being visible from the wider SDK build context.
- **Integration role:** Language-binding surface (FFI) for engines/runtimes that cannot consume C++ vtables/templates.
- **Risks/study notes:** File is huge and codegen-driven; includes at least one duplication (`typedef unsigned char uint8;` twice); consumers must track exact ABI/signature/version matching.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api_internal.h`
- **Purpose:** Internal inline glue for module-local context init and callback helper template implementations.
- **Important symbols/config:** `SteamInternal_ContextInit`, `SteamInternal_CreateInterface`, `SteamInternal_ModuleContext()`, inline `CSteamAPIContext::Init/Clear`, macro expansion internals for `STEAM_CALLBACK`.
- **Dependencies:** Depends on declarations from `steam_api.h` and all included interfaces/version macros.
- **Integration role:** Provides lazy initialization and per-module accessor wiring; implements callback/call-result template behavior used by public API.
- **Risks/study notes:** `CSteamAPIContext::Clear()` appears to set `m_pSteamMusic` twice and does not clear `m_pSteamVideo`, suggesting a header-level bug/inconsistency in this SDK snapshot; correctness depends on strict struct layout assumptions in `SteamInternal_ModuleContext()`.

