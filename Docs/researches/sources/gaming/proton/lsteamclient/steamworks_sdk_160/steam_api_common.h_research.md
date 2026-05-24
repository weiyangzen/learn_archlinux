# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_160/steam_api_common.h

Source group: `group-018176-bc7fb06e9ea1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamugc.h`
- **Purpose:** Declares Steam Workshop/UGC client interface (`ISteamUGC`), query/update handles, item metadata structs, and async callback payloads.
- **Important symbols/config:**
  - Handle types and invalid sentinels: `UGCQueryHandle_t`, `UGCUpdateHandle_t`, `k_UGCQueryHandleInvalid`, `k_UGCUpdateHandleInvalid`.
  - Core enums for query/filter/update state: `EUGCMatchingUGCType`, `EUGCQuery`, `EUserUGCList`, `EItemState`, `EItemUpdateStatus`, `EItemStatistic`, `EItemPreviewType`, `EUGCContentDescriptorID`.
  - Main data struct: `SteamUGCDetails_t` (IDs, ownership, timestamps, visibility, tags, files, vote stats, size totals).
  - Interface version pin: `STEAMUGC_INTERFACE_VERSION020`.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h`; uses many shared Steamworks types (`PublishedFileId_t`, `EResult`, `AppId_t`, `SteamAPICall_t`, callback base constants).
- **Integration role:** Primary Workshop API surface for discover/publish/subscribe/download/dependency management and legal/EULA flow; consumed by game client code and by `steam_api.h` aggregate include.
- **Risks/quirks:**
  - API is highly async; many calls require matching callback/call-result handling.
  - Explicit lifecycle requirement: query handles should be freed with `ReleaseQueryUGCRequest`.
  - Header shows likely legacy/typo artifacts (`eMatchingeMatchingUGCTypeFileType` name; `SetAdminQuery` takes `UGCUpdateHandle_t` though it is query-oriented).
  - Multiple size/limit constraints (preview/image/file limits, metadata max) can cause update failures if not enforced client-side.
- **Study notes:** Map methods by phase: `CreateQuery*`/`SendQuery*`/`GetQuery*` (read path), `CreateItem`/`StartItemUpdate`/`SubmitItemUpdate` (write path), `SubscribeItem`/`DownloadItem`/state APIs (consumer path), plus dependency/EULA callbacks.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamuser.h`
- **Purpose:** Defines account/session-facing interface (`ISteamUser`) for identity, auth tickets/sessions, voice capture/decode, account trust/market checks, and duration-control.
- **Important symbols/config:**
  - Identity/connectivity: `GetHSteamUser`, `BLoggedOn`, `GetSteamID`.
  - Auth flow: `GetAuthSessionTicket`, `GetAuthTicketForWebApi`, `BeginAuthSession`, `EndAuthSession`, `CancelAuthTicket`, `ValidateAuthTicketResponse_t`.
  - Voice APIs: `StartVoiceRecording`, `GetAvailableVoice`, `GetVoice`, `DecompressVoice`, `GetVoiceOptimalSampleRate`.
  - Interface version: `SteamUser023`.
  - Notable callbacks: connection state (`SteamServersConnected_t`, failures/disconnect), transaction (`MicroTxnAuthorizationResponse_t`), market eligibility, duration control, web API ticket response.
- **Dependencies:** `steam_api_common.h`; relies on shared types from common/public headers (`CSteamID`, `HAuthTicket`, `SteamNetworkingIdentity`, `EAuthSessionResponse`, etc.).
- **Integration role:** Central per-user entry point for authentication and policy-gated gameplay features; typically one of first interfaces used post-init.
- **Risks/quirks:**
  - Several deprecated methods still present (`InitiateGameConnection_DEPRECATED`, `TerminateGameConnection_DEPRECATED`); migration needed to modern auth APIs.
  - Voice “uncompressed” path is explicitly deprecated and has behavioral caveats.
  - Many APIs are async call-result based; mishandling callback timing can break auth/commerce flows.
- **Study notes:** Treat this header as “session authority”: auth, entitlement checks, and regulatory controls should be audited together when debugging login/game-join issues.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamuserstats.h`
- **Purpose:** Declares stats/achievements/leaderboards/global stats interface (`ISteamUserStats`) and related callback payloads.
- **Important symbols/config:**
  - Name/size limits: `k_cchStatNameMax`, `k_cchLeaderboardNameMax`, `k_cLeaderboardDetailsMax`.
  - Leaderboard handles/types: `SteamLeaderboard_t`, `SteamLeaderboardEntries_t`, `ELeaderboardDataRequest`, `ELeaderboardSortMethod`, `ELeaderboardDisplayType`, `ELeaderboardUploadScoreMethod`.
  - Entry payload: `LeaderboardEntry_t`.
  - Interface version: `STEAMUSERSTATS_INTERFACE_VERSION012`.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h` (for `UGCHandle_t` in leaderboard attachments).
- **Integration role:** Game progression/reporting surface: local stats cache sync, achievement metadata/progress, friend/global stats, leaderboard submission/download.
- **Risks/quirks:**
  - Heavy async usage (`RequestCurrentStats`, leaderboard find/download/upload, global percentages/stats).
  - Must call `RequestCurrentStats` successfully before many getters/setters are reliable.
  - Callback ID collision appears in this header: `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both use `k_iSteamUserStatsCallbacks + 12` (likely legacy conflict/typo risk for manual dispatch code).
- **Study notes:** Separate stateful local stat mutation (`SetStat`, `SetAchievement`, `StoreStats`) from remote query flows (friend/global/leaderboard) when tracing bugs.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamutils.h`
- **Purpose:** User-independent utility interface (`ISteamUtils`) for timing, environment/platform info, overlay control, async call inspection, text input/filtering, and misc diagnostics.
- **Important symbols/config:**
  - Async failure enum: `ESteamAPICallFailure`.
  - Input/filter enums: `EGamepadTextInputMode`, `EGamepadTextInputLineMode`, `EFloatingGamepadTextInputMode`, `ETextFilteringContext`.
  - Interface version: `SteamUtils010`.
  - Key callbacks: `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, `FloatingGamepadTextInputDismissed_t`, `FilterTextDictionaryChanged_t`.
- **Dependencies:** `steam_api_common.h` and shared callback/type system.
- **Integration role:** Cross-cutting runtime glue for overlay, callback diagnostics (`IsAPICallCompleted/GetAPICallResult`), localization/input UX, and platform capability checks (VR/Deck/China/IPv6).
- **Risks/quirks:**
  - Several APIs are marked deprecated/private (`RunFrame`, `GetCSERIPPort`); avoid in new code.
  - Overlay-present path (`BOverlayNeedsPresent`) matters for event-driven render loops; missing handling can break overlay UX.
  - Text filtering requires `InitFilterText` and language availability fallback.
- **Study notes:** This is the “operational utility” layer; useful for debugging callback plumbing and platform-specific behavior differences.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamvideo.h`
- **Purpose:** Minimal Steam Video interface (`ISteamVideo`) for streaming URL lookup, broadcast state, and 360 OPF settings.
- **Important symbols/config:**
  - Methods: `GetVideoURL`, `IsBroadcasting`, `GetOPFSettings`, `GetOPFStringForApp`.
  - Interface version: `STEAMVIDEO_INTERFACE_V007`.
  - Callback structs (macro-generated): `GetVideoURLResult_t`, `GetOPFSettingsResult_t`.
- **Dependencies:** `steam_api_common.h` callback macros/types.
- **Integration role:** Narrow optional subsystem for video-capable apps/features; likely peripheral compared with user/ugc/stats.
- **Risks/quirks:** API is sparse and callback-driven; consumers must handle delayed result delivery and buffer sizing for OPF strings.
- **Study notes:** Good candidate to stub or gate by feature flag in portability layers because its footprint is small.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_160/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser data types and constants (server fields, key/value filters, server address/item models).
- **Important symbols/config:**
  - Fixed max sizes for server metadata: `k_cbMaxGameServer*` constants.
  - Filter struct: `MatchMakingKeyValuePair_t` (`m_szKey`/`m_szValue`).
  - Response enum: `EMatchMakingServerResponse`.
  - Address model: `servernetadr_t` with IP/query/connection ports and string conversion helpers.
  - Server info model: `gameserveritem_t`.
- **Dependencies:** C std headers (`stdio.h`, `string.h`) and Steam base types (`CSteamID`, fixed-width ints) from transitive includes.
- **Integration role:** Low-level datatype contract used by matchmaking/server-list APIs; also informs ABI-compatible field sizes.
- **Risks/quirks:**
  - Uses `strncpy` with explicit termination (safe-ish but truncation-prone).
  - `servernetadr_t::ToString` uses static rotating buffers (not thread-safe, overwritten on subsequent calls).
  - Endianness-sensitive IP formatting branch; errors here surface as wrong server address strings.
- **Study notes:** Treat fixed-size constants as wire/ABI constraints; changing them would break compatibility.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_160/steam_api.h`
- **Purpose:** Top-level Steamworks umbrella header: includes all interface headers plus init/shutdown and manual callback dispatch APIs.
- **Important symbols/config:**
  - Init result enum: `ESteamAPIInitResult`.
  - Init paths: `SteamAPI_InitEx`, `SteamAPI_Init`, `SteamAPI_InitFlat`.
  - Process lifecycle: `SteamAPI_Shutdown`, `SteamAPI_RestartAppIfNecessary`, `SteamAPI_ReleaseCurrentThreadMemory`.
  - Manual dispatch suite: `SteamAPI_ManualDispatch_*`.
  - `SteamAPI_InitEx` constructs interface-version validation string containing all expected `*_INTERFACE_VERSION` constants.
- **Dependencies:** Pulls nearly entire SDK surface via includes; relies on shared linkage macros and exported C API.
- **Integration role:** Primary entry point in game binaries; enforces runtime interface compatibility with client and controls callback dispatch model.
- **Risks/quirks:**
  - Mixing callback models is explicitly unsupported (manual dispatch vs `SteamAPI_RunCallbacks`/`CCallback` helpers).
  - Version mismatch handling depends on the internal interface version string list; drift here causes init failures.
- **Study notes:** For debugging startup issues, inspect `SteamAPI_InitEx` result and the interface version checks first.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_160/steam_api_common.h`
- **Purpose:** Minimal common Steamworks include: core typedefs/macros, export/linkage setup, callback/call-result infrastructure templates/macros.
- **Important symbols/config:**
  - ABI/export macros: `S_API`, `STEAM_PRIVATE_API`, `S_OVERRIDE`.
  - Base handles/types: `HSteamPipe`, `HSteamUser`, `SteamErrMsg`.
  - Callback dispatch APIs: `SteamAPI_RunCallbacks`, `SteamGameServer_RunCallbacks`.
  - Registration helpers: `STEAM_CALLBACK`, `STEAM_GAMESERVER_CALLBACK`, `CCallbackBase`, `CCallbackImpl`, `CCallResult`, `CCallback`, `CCallbackManual`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, internal template implementation in `steam_api_internal.h`.
- **Integration role:** Foundation layer every interface depends on for binary compatibility and callback wiring; critical to lsteamclient shim behavior.
- **Risks/quirks:**
  - Cross-DLL ABI sensitivity: virtual interfaces intentionally omit virtual destructors in exported callback base.
  - Callback processing is queue-based and requires periodic pump; missing pumps leads to silent async stalls.
  - Multi-thread callback execution is allowed; thread-safety concerns are on caller code.
- **Study notes:** Understand these callback templates first before reading higher-level interfaces; most async behavior reduces to this mechanism.

