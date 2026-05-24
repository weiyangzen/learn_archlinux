# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteammasterserverupdater.h

Source group: `group-018035-d13c6f7fac9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamapps.h`
- **Purpose:** App ownership/install/language/DLC surface for a running Steam app, plus related callbacks.
- **Key symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION`=`...006`, `k_cubAppProofOfPurchaseKeyMax=64`, callbacks `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Uses `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, and callback base `k_iSteamAppsCallbacks` from `isteamclient.h`.
- **Integration role:** Game logic queries subscription/DLC/install state and reacts to async ownership/key/query-param events.
- **Risks/study notes:** Many APIs are async (`RequestAppProofOfPurchaseKey`), string buffers are caller-owned, launch query params reserve `@`/`_` prefixes, and callback packing depends on `VALVE_CALLBACK_PACK_*`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamappticket.h`
- **Purpose:** Minimal private interface to extract ownership-ticket data for DRM/ownership checks.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, ticket-related types).
- **Integration role:** Low-level ticket parser entrypoint for code that needs signed app ownership payload offsets.
- **Risks/study notes:** Buffer/offset contract is fragile; caller must validate returned sizes/indices before parsing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamclient.h`
- **Purpose:** Root Steam client factory/router for all subsystem interfaces and callback ID namespace definitions.
- **Key symbols/config:** `ISteamClient`, `HSteamPipe`, `HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION`=`SteamClient012`, callback ID bases (`k_iSteamUserCallbacks`, `k_iSteamAppsCallbacks`, etc.), callback reflection macros.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; platform packing via `VALVE_CALLBACK_PACK_SMALL/LARGE`.
- **Integration role:** Central entrypoint (`CreateSteamPipe`, `ConnectToGlobalUser`, `GetISteam*`) used by wrappers like `SteamAPI_Init`.
- **Risks/study notes:** ABI/packing is critical (compile-time sentinel asserts); wrong interface version strings or callback packing breaks binary compatibility.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamcontroller.h`
- **Purpose:** Placeholder header for controller API in this SDK snapshot.
- **Key symbols/config:** Empty `ISteamController` class, `STEAMCONTROLLER_INTERFACE_VERSION` (no numeric suffix), commented callback stub.
- **Dependencies:** `isteamclient.h` for packing macros/callback bases.
- **Integration role:** Type presence for interface retrieval from `ISteamClient`, but no callable methods here.
- **Risks/study notes:** Indicates incomplete/legacy SDK state; implementations must gate usage by interface availability/version.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamfriends.h`
- **Purpose:** Friends/persona/clan/overlay/chat/rich-presence/following API.
- **Key symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION`=`SteamFriends014`, enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, `SetPersonaNameResponse_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; shared types (`CSteamID`, `EChatEntryType`, `EResult`, `AppId_t`).
- **Integration role:** Social UX hub and glue to overlay flows, lobby join requests, clan chat, avatars, rich invites.
- **Risks/study notes:** Heavy async/event model; many APIs require prior callbacks/data fetch. Pointer-returned strings are transient. Access restrictions depend on relationship/context visibility.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamgamecoordinator.h`
- **Purpose:** Message queue API to game coordinator backend.
- **Key symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION`=`SteamGameCoordinator001`, callbacks `GCMessageAvailable_t`/`GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Reliable envelope around game-specific protobuf/binary GC messages.
- **Risks/study notes:** Pull-based queue requires correct size probing (`IsMessageAvailable`) and retry on `k_EGCResultBufferTooSmall`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamgameserver.h`
- **Purpose:** Dedicated/listen server login, identity/auth, browser metadata, heartbeats, and reputation/clan compatibility.
- **Key symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION`=`SteamGameServer011`, server flags (`k_unServerFlag*`), callback set (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared auth/network enums/types from public headers.
- **Integration role:** Server-side Steam identity and policy compliance path, including ticket auth and master server advertising.
- **Risks/study notes:** Old/new auth APIs are both present but explicitly “do not mix”; initialization order matters (set server identity fields before `LogOn`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamgameserverstats.h`
- **Purpose:** Server-authoritative stats/achievements operations for connected users.
- **Key symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, callback bases.
- **Integration role:** Server updates player stats where backend allows official-server writes.
- **Risks/study notes:** Async store/refresh flow; note callback namespace inconsistency: `GSStatsUnloaded_t` uses `k_iSteamUserStatsCallbacks + 8`, not gameserverstats base.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with optional streaming.
- **Key symbols/config:** `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION002`, `HTTPRequestHandle`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-client web requests with Steam-managed queueing, offline cache semantics, and callback dispatch.
- **Risks/study notes:** Must `ReleaseHTTPRequest` to avoid leaks; body/header read APIs require exact size handling and differ for streaming vs non-streaming sends.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteammasterserverupdater.h`
- **Purpose:** Explicitly retired header.
- **Key symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Build-time guard preventing use of deprecated updater API.
- **Risks/study notes:** Any inclusion is a hard compile failure; replace with `ISteamGameServer` heartbeat/socket-share APIs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteammatchmaking.h`
- **Purpose:** Lobby APIs plus server-list query subsystem and callback interfaces.
- **Key symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), callback structs (`LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyMatchList_t`, etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core multiplayer discovery layer: favorite servers, lobby lifecycle, async server-browser callbacks.
- **Risks/study notes:** Callback-object lifetime is critical (`CancelQuery`/`ReleaseRequest` before destruction). Filters reset per `RequestLobbyList()` call.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamnetworking.h`
- **Purpose:** Legacy P2P packet APIs plus older socket-style networking interface.
- **Key symbols/config:** `ISteamNetworking`, `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, `SNetSocket_t`/`SNetListenSocket_t`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`, interface `SteamNetworking005`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport layer for client-client communication with NAT traversal/relay fallback.
- **Risks/study notes:** Header itself marks LISTEN/CONNECT section as older/deprecated direction; callers must handle session acceptance and channel/resource cleanup explicitly.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay render host contract between game engine and Steam.
- **Key symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB macros `STEAM_COLOR_*`.
- **Dependencies:** `cell/pad.h` and PS3 types.
- **Integration role:** Game supplies draw/texture/input hooks so Steam overlay can render and consume controller events.
- **Risks/study notes:** Platform-specific; texture lifetime rules are strict (“must not evict”) and input consumption affects gameplay input routing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamremotestorage.h`
- **Purpose:** Steam Cloud files + Workshop/UGC publish/subscribe APIs.
- **Key symbols/config:** `ISteamRemoteStorage`, interface `STEAMREMOTESTORAGE_INTERFACE_VERSION012`, size constants (`k_unMaxCloudFileChunkSize`), UGC/workshop enums and many result callbacks.
- **Dependencies:** `isteamclient.h`; types reused by user stats/UGC.
- **Integration role:** Persistent per-user storage, file sharing handles, workshop publishing, subscription lifecycle.
- **Risks/study notes:** Filename case-normalization may surprise callers; large file chunking limits are explicit; broad async surface requires robust callback/result handling.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots and hook overlay screenshot flow.
- **Key symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, limits (`k_nScreenshotMaxTaggedUsers`, thumb width 200), callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`, interface `...VERSION002`.
- **Dependencies:** `isteamclient.h`, `PublishedFileId_t` from remote storage types.
- **Integration role:** Integrates game capture pipeline with Steam screenshot library and metadata tagging.
- **Risks/study notes:** Hook mode transfers responsibility to game; caller must provide valid formats/dimensions and wait for `ScreenshotReady_t` before tagging flows.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamugc.h`
- **Purpose:** UGC discovery/query API (user and global).
- **Key symbols/config:** `ISteamUGC`, `UGCQueryHandle_t`, enums `EUGCMatchingUGCType`, `EUserUGCList`, `EUGCQuery`, `SteamUGCDetails_t`, callbacks `SteamUGCQueryCompleted_t`, `SteamUGCRequestUGCDetailsResult_t`, interface `...VERSION001`.
- **Dependencies:** `isteamclient.h` plus workshop/remote-storage types it references.
- **Integration role:** Search/filter/sort Workshop-like content and retrieve detailed metadata.
- **Risks/study notes:** Query handles must be released (`ReleaseQueryUGCRequest`); API is callback-driven and paging-limited (`kNumUGCResultsPerPage=50`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamunifiedmessages.h`
- **Purpose:** Generic “service method/notification” binary messaging via Steam client.
- **Key symbols/config:** `ISteamUnifiedMessages`, `ClientUnifiedMessageHandle`, `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Relies on shared primitive types and `EResult` from broader SDK include chain.
- **Integration role:** RPC-like fallback channel for products/languages not using higher-level native wrappers.
- **Risks/study notes:** Manual response lifecycle (`GetMethodResponseInfo/Data` + `ReleaseMethod`); binary payload schema is external to this header.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamuser.h`
- **Purpose:** User identity/session/auth/voice/ticket APIs for a logged-in client user.
- **Key symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION`=`SteamUser017`, `CallbackMsg_t`, auth/voice methods, callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `EncryptedAppTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared enums/types from public headers.
- **Integration role:** Core per-user state and auth handshake path used by gameplay, networking, commerce, and voice.
- **Risks/study notes:** Multiple auth flows coexist (legacy + modern); many operations are async and callback-dependent; voice APIs require careful buffer sizing/read cadence.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamuserstats.h`
- **Purpose:** Client stats/achievements/leaderboards/global stats API.
- **Key symbols/config:** `ISteamUserStats`, interface `...VERSION011`, leaderboard types (`SteamLeaderboard_t`, `LeaderboardEntry_t`), callbacks (`UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, `GlobalStatsReceived_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t`).
- **Integration role:** Game progression and competitive ranking pipeline with async leaderboard operations.
- **Risks/study notes:** Strict async sequencing (`Find*` -> `Download*` -> `GetDownloadedLeaderboardEntry`); notable callback ID collision risk in this snapshot: both `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` use `k_iSteamUserStatsCallbacks + 12`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/isteamutils.h`
- **Purpose:** User-independent utility APIs (time, images, overlay state, async call inspection, text input, signature checks).
- **Key symbols/config:** `ISteamUtils`, `STEAMUTILS_INTERFACE_VERSION`=`SteamUtils006`, `ESteamAPICallFailure`, gamepad text enums, callbacks like `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Cross-cutting support API used by many systems for diagnostics, overlay behavior, and async-call plumbing.
- **Risks/study notes:** `RunFrame`/callback pump interaction affects responsiveness; signature-check and PS3 features are platform-gated.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_126/matchmakingtypes.h`
- **Purpose:** Shared data structures/constants for matchmaking/server browser.
- **Key symbols/config:** Size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C stdlib headers plus Steam types (`CSteamID` expected via include chain).
- **Integration role:** Canonical wire-facing/filter-facing structs used by `ISteamMatchmakingServers`.
- **Risks/study notes:** Fixed-size buffers and legacy string handling (`strncpy`, static rotating buffer in `ToString`) require caution for thread safety and truncation behavior.

