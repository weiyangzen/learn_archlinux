# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_164/steam_api_common.h

Source group: `group-018196-0e84b95c8e18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamugc.h`

- **Purpose:** Full Steam Workshop/UGC interface contract (query, publish/update, subscribe/download, moderation/EULA/content descriptors, dependency graph, playtime tracking).
- **Important symbols/config:**
  - Handles: `UGCQueryHandle_t`, `UGCUpdateHandle_t`, invalid sentinels `k_UGCQueryHandleInvalid`, `k_UGCUpdateHandleInvalid`.
  - Core enums: `EUGCMatchingUGCType`, `EUGCQuery`, `EItemState` (bitflags), `EItemUpdateStatus`, `EItemStatistic`, `EItemPreviewType`, `EUGCContentDescriptorID`.
  - Payload struct: `SteamUGCDetails_t` (large metadata surface for item listing/details).
  - Interface version: `STEAMUGC_INTERFACE_VERSION021`.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h`, many shared Steam typedefs (`PublishedFileId_t`, `AppId_t`, `EResult`, `UGCHandle_t`) and callback packing macros.
- **Integration role:** Central header for UGC in the SDK; lsteamclient/proton compatibility layers must preserve ABI, async call-result types, and callback IDs.
- **Risks:**
  - Handle lifecycle errors (`SendQueryUGCRequest` + result reads + `ReleaseQueryUGCRequest`) can leak/misread state.
  - Heavy async model: call-results + callbacks; race/order bugs likely in wrappers.
  - ABI sensitivity: packed callback structs and fixed-size char arrays.
  - Signature oddities worth double-checking in bindings (`SetAdminQuery` takes `UGCUpdateHandle_t`; duplicated `CreateQueryAllUGCRequest` overload; parameter typo `eMatchingeMatchingUGCTypeFileType`).
  - Deprecated path still present (`RequestUGCDetails`) can cause mixed old/new usage.
- **Study notes:** Trace how the repo maps `SteamAPICall_t` completions to callback structs, and verify item state flag handling and paging-cursor flow (`m_rgchNextCursor`).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamuser.h`

- **Purpose:** Per-user Steam account/session interface: identity, auth tickets/sessions, voice capture/decode, entitlement checks, account security flags, market/duration-control state.
- **Important symbols/config:**
  - Interface: `ISteamUser`, version `SteamUser023`.
  - Auth flow APIs: `GetAuthSessionTicket`, `BeginAuthSession`, `EndAuthSession`, `CancelAuthTicket`, `GetAuthTicketForWebApi`.
  - Voice APIs: `StartVoiceRecording`, `GetAvailableVoice`, `GetVoice`, `DecompressVoice`.
  - Notable callbacks: `ValidateAuthTicketResponse_t`, `GetAuthSessionTicketResponse_t`, `GetTicketForWebApiResponse_t`, `DurationControl_t`.
- **Dependencies:** `steam_api_common.h`, shared Steam identity/networking/auth enums and callback numbering (`k_iSteamUserCallbacks + N`).
- **Integration role:** Source of local user and trust/authorization state used by multiplayer and commerce flows; likely consumed by multiple higher-level Steam interfaces.
- **Risks:**
  - Deprecated multiplayer auth calls still exposed (`InitiateGameConnection_DEPRECATED`, `TerminateGameConnection_DEPRECATED`).
  - Ticket confusion risk: WebAPI ticket vs gameplay session ticket have different intended validators.
  - Voice API has explicit caveats around deprecated uncompressed path and buffer sizing.
  - Duration-control/regional compliance behavior can affect gameplay loop if ignored.
- **Study notes:** Verify consumers distinguish callback vs call-result patterns, and ensure borrowed-license handling (`m_OwnerSteamID`) is respected in auth decisions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamuserstats.h`

- **Purpose:** Stats/achievements/leaderboards/global stats API for local and remote users.
- **Important symbols/config:**
  - Limits: `k_cchStatNameMax`, `k_cchLeaderboardNameMax`, `k_cLeaderboardDetailsMax`.
  - Handles: `SteamLeaderboard_t`, `SteamLeaderboardEntries_t`.
  - Enums: `ELeaderboardDataRequest`, `ELeaderboardSortMethod`, `ELeaderboardDisplayType`, `ELeaderboardUploadScoreMethod`.
  - Data struct: `LeaderboardEntry_t`.
  - Interface version: `STEAMUSERSTATS_INTERFACE_VERSION013`.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h` (UGC attachment to leaderboard entries), callback packing macros.
- **Integration role:** Provides progression/telemetry and competitive ranking integration; async heavy with many `STEAM_CALL_RESULT` result structs.
- **Risks:**
  - Async sequencing required (`Find*`/`Download*` before read methods).
  - `GetDownloadedLeaderboardEntry` handle lifetime is short; data invalidation if not consumed promptly.
  - History/global stats API requires prefetch and buffer sizing correctness.
  - Header guard ending comment mismatch (`#endif // ISTEAMUSER_H`) suggests copy/paste artifacts; harmless but caution for codegen tools.
- **Study notes:** Audit how code handles `StoreStats` rejection (`k_EResultInvalidParam`) and leaderboard detail array limits (max 64 int32 details).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamutils.h`

- **Purpose:** Cross-cutting utility interface for time, overlay, API call status, text input/filtering, VR/Deck mode, battery/network capability checks.
- **Important symbols/config:**
  - `ISteamUtils`, version `SteamUtils010`.
  - Failure enum: `ESteamAPICallFailure`.
  - Input/filter enums: `EGamepadTextInputMode`, `EGamepadTextInputLineMode`, `EFloatingGamepadTextInputMode`, `ETextFilteringContext`.
  - Manual callback-relevant support via `IsAPICallCompleted`, `GetAPICallResult`, etc.
- **Dependencies:** `steam_api_common.h`, shared enums/types (`EUniverse`, `SteamAPICall_t`, IPv6 connectivity enums, callback IDs).
- **Integration role:** Utility backend supporting many other subsystems (overlay behavior, localization/filtering, async diagnostics).
- **Risks:**
  - Overlay-present guidance (`BOverlayNeedsPresent`) is easy to ignore in event-driven render loops, causing overlay glitches.
  - Text filtering requires init and language dictionary updates (`FilterTextDictionaryChanged_t`).
  - Many platform/mode-conditional APIs (VR/Big Picture/Deck/China) require capability checks.
- **Study notes:** Map which runtime paths in this repo still rely on deprecated/private APIs (`RunFrame`, `GetCSERIPPort`) and validate callback IDs consumed by dispatch code.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamvideo.h`

- **Purpose:** Steam Video interface (video URL retrieval, broadcast state, OPF settings for 360 video playback).
- **Important symbols/config:**
  - `ISteamVideo`, version `STEAMVIDEO_INTERFACE_V007`.
  - Core methods: `GetVideoURL`, `IsBroadcasting`, `GetOPFSettings`, `GetOPFStringForApp`.
  - Callback structs/macros: `GetVideoURLResult_t`, `GetOPFSettingsResult_t`, `BroadcastUploadStart_t`, `BroadcastUploadStop_t`.
- **Dependencies:** `steam_api_common.h`, callback packing macros and callback-building macros.
- **Integration role:** Niche media/broadcast integration surface; likely low-touch but ABI-exposed.
- **Risks:**
  - Callback macro usage differs from most interfaces (`STEAM_CALL_BACK` + `STEAM_CALLBACK_BEGIN`), which can trip automated binding assumptions.
  - URL buffers are fixed-size char arrays; truncation/encoding handling is on caller side.
- **Study notes:** Confirm whether repository code actually consumes this interface; if not, treat as compatibility-only surface to keep signatures stable.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_164/matchmakingtypes.h`

- **Purpose:** Shared matchmaking/server-browser data types and constants.
- **Important symbols/config:**
  - Size constants for server metadata fields (`k_cbMaxGameServer*`).
  - `MatchMakingKeyValuePair_t` query filter tuple.
  - `servernetadr_t` (IP/query/connection ports, formatting/comparison).
  - `gameserveritem_t` server descriptor (name, map, players, VAC, tags, SteamID).
- **Dependencies:** C stdlib headers (`stdio.h`, `string.h`) and Steam scalar/types from transitive includes.
- **Integration role:** Common DTO layer used by matchmaking APIs and server browser logic; foundational for request/response marshaling.
- **Risks:**
  - `servernetadr_t::ToString` uses static rotating buffers; not thread-safe and not reentrant-safe for long-lived pointers.
  - Fixed-length UTF-8 byte buffers can truncate multi-byte text.
  - Endianness-conditional IP formatting must match caller assumptions.
- **Study notes:** Check call sites for unsafe retention of address string pointers and for assumptions that server name always exists (`GetName` may fall back to IP:port).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_164/steam_api.h`

- **Purpose:** Aggregator header for all Steam interfaces plus SDK init/shutdown and manual callback dispatch APIs.
- **Important symbols/config:**
  - Init result enum `ESteamAPIInitResult`.
  - Init/shutdown entry points: `SteamAPI_InitEx`, `SteamAPI_Init`, `SteamAPI_InitFlat`, `SteamAPI_Shutdown`.
  - Runtime helpers: `SteamAPI_RestartAppIfNecessary`, `SteamAPI_RunCallbacks` ecosystem, manual dispatch API family.
  - `SteamAPI_InitEx` inline interface-version verification string list.
- **Dependencies:** Includes nearly all `isteam*.h` headers; heavily tied to version macros declared across those headers.
- **Integration role:** Single include and lifecycle contract used by app bootstrap and callback loop wiring.
- **Risks:**
  - Mixing callback systems is explicitly unsupported (manual dispatch vs `SteamAPI_RunCallbacks`/`CCallback` macros).
  - Interface-version mismatch at init can fail startup.
  - `SteamAPI_InitFlat` skips version compatibility checks; easier to misuse in dynamic loaders.
- **Study notes:** Validate repository init path chooses one callback model consistently and handles `SteamAPI_InitEx` failure diagnostics.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_164/steam_api_common.h`

- **Purpose:** Core low-level Steamworks definitions: linkage macros, common handles/types, callback/call-result framework, and callback dispatch declarations.
- **Important symbols/config:**
  - Linkage/config macros: `S_API`, `S_OVERRIDE`, `STEAM_PRIVATE_API`.
  - Core types: `HSteamPipe`, `HSteamUser`, `SteamErrMsg`.
  - Callback macros/classes: `STEAM_CALLBACK`, `STEAM_GAMESERVER_CALLBACK`, `CCallbackBase`, `CCallbackImpl`, `CCallResult`, `CCallback`, `CCallbackManual`.
  - Dispatch entry points: `SteamAPI_RunCallbacks`, `SteamGameServer_RunCallbacks`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, internal template implementation include `steam_api_internal.h`.
- **Integration role:** ABI and callback plumbing backbone used by every interface header and by client/game-server callback processing.
- **Risks:**
  - ABI stability sensitive: virtual method layout and no virtual destructor on `CCallbackBase` are intentional.
  - Misregistration/unregistration can cause callback loss or use-after-free style bugs.
  - Threading caveat: callbacks may execute on any thread if `RunCallbacks` is called from multiple threads.
- **Study notes:** When researching behavior bugs, start from callback object lifetime and where `SteamAPI_RunCallbacks` is invoked; many higher-level failures collapse to dispatch misuse here.

