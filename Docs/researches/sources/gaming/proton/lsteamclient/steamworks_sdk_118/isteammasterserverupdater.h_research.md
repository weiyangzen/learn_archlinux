# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteammasterserverupdater.h

Source group: `group-018013-8793cedbd603`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamapps.h`
- **Purpose:** App ownership/licensing surface (subscription state, DLC, language, proof-of-purchase key flow).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION`=`"STEAMAPPS_INTERFACE_VERSION005"`, `k_cubAppProofOfPurchaseKeyMax=64`, callbacks `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `AppProofOfPurchaseKeyResponse_t`.
- **Dependencies:** Uses `AppId_t`, `SteamAPICall_t`, `EResult`, and callback base IDs (`k_iSteamAppsCallbacks`) from shared Steam headers.
- **Integration role:** Client game checks entitlement and DLC install state, requests CD keys, handles async callbacks after key/activation operations.
- **Risks:** Several methods are async and callback-driven; easy to assume immediate availability. Legacy/PS3-only activation path and typoed enum name (`ERegisterActivactionCodeResult`) can cause confusion in bindings.
- **Study notes:** Track callback IDs relative to `k_iSteamAppsCallbacks`; verify buffer sizing for DLC names and proof keys.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamappticket.h`
- **Purpose:** Minimal “future-proof” accessor for ownership ticket internals for DRM/ownership checks.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, app/steam ID types).
- **Integration role:** Consumer obtains signed ticket blob plus offsets (`piAppId`, `piSteamId`, signature bounds) instead of parsing undocumented structure directly.
- **Risks:** Offset-based API is error-prone if caller assumes wrong field sizes/version semantics; buffer length handling must be strict.
- **Study notes:** Treat output as opaque signed data with version-specific layout assumptions only where documented.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamclient.h`
- **Purpose:** Root factory/transport interface to create pipes/users and retrieve all other Steam interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION="SteamClient012"`, callback base ranges (`k_iSteamUserCallbacks` etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, forward declarations of all major interfaces.
- **Integration role:** Underpins `SteamAPI_Init` wrappers; advanced consumers can fetch specific interface versions per module.
- **Risks:** Handle lifecycle mistakes (`CreateSteamPipe`/`ReleaseUser`/`BReleaseSteamPipe`) can leak or break callbacks. Version-string mismatch returns null interfaces.
- **Study notes:** Central reference for callback namespace partitioning and service entry points.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamfriends.h`
- **Purpose:** Friends graph, persona presence, clans, rich presence, overlay actions, chat interception.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich presence limits (`k_cchMaxRichPresence*`), `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION="SteamFriends011"`, many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, `CSteamID`, chat enums/types.
- **Integration role:** Social UX layer; matchmaking and join flows hinge on invite/join callbacks and rich presence keys (`status`, `connect`).
- **Risks:** Heavy async behavior (persona/avatar/clan data) can yield stale/empty values initially. Callback volume is high; bad handler hygiene can cause state bugs.
- **Study notes:** Distinguish synchronous getters from async population triggers (`RequestUserInformation`, `RequestClanOfficerList`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamgamecoordinator.h`
- **Purpose:** Thin message queue API to app-specific Game Coordinator backend.
- **Important symbols/config:** `EGCResults`, `ISteamGameCoordinator`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION="SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Client sends typed binary payloads and polls/retrieves queued coordinator messages.
- **Risks:** Message framing/buffer sizing is caller-managed; `RetrieveMessage` leaves message queued on too-small buffer, so retry logic is required.
- **Study notes:** Build robust loop around `IsMessageAvailable` + size-first allocation + `RetrieveMessage`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamgameserver.h`
- **Purpose:** Dedicated/listen server-facing Steam API: login, auth, server browser metadata, heartbeats, reputation.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION="SteamGameServer011"`, server flags (`k_unServerFlag*`), GameSocketShare functions, callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`; shared auth/result types from Steam public headers.
- **Integration role:** Core authoritative server integration for player auth, VAC/security posture, and master-server visibility.
- **Risks:** Mixing old/new auth APIs is explicitly disallowed. Pre-LogOn immutable fields must be set in correct order. Network packet-share mode requires careful packet forwarding.
- **Study notes:** Separate concerns: bootstrap/login, metadata publication, user auth/session lifecycle, heartbeat/reputation loops.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamgameserverstats.h`
- **Purpose:** Game-server authority path for reading/updating player stats/achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, `CSteamID`, `EResult`.
- **Integration role:** Official servers can mutate allowed stats and persist via `StoreUserStats`.
- **Risks:** Writes are permission-gated by Steam backend (official server IP ranges). Callback IDs include one tied to `k_iSteamUserStatsCallbacks`, so consumers must map channels carefully.
- **Study notes:** Always request before read; handle `k_EResultInvalidParam` by resyncing authoritative values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamhttp.h`
- **Purpose:** Steam-provided async HTTP request/response interface.
- **Important symbols/config:** `HTTPRequestHandle`, `INVALID_HTTPREQUEST_HANDLE`, `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION001`, callback `HTTPRequestCompleted_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h` (`EHTTPMethod`, `EHTTPStatusCode`).
- **Integration role:** In-client HTTP pipeline with request prioritization/defer, headers/body access, and context tagging.
- **Risks:** Strict lifecycle (configure before send, always `ReleaseHTTPRequest`), many false-return conditions for bad handle/state. Comments mention cache-only behavior in offline mode.
- **Study notes:** Use size-query methods before reading header/body buffers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed header.
- **Important symbols/config:** Single directive `#error "This file isn't used any more"`.
- **Dependencies:** None.
- **Integration role:** Compile-time guard to prevent use of obsolete interface.
- **Risks:** Any include is a hard build break.
- **Study notes:** Replace with modern server APIs in `isteamgameserver.h`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteammatchmaking.h`
- **Purpose:** Lobby APIs and server list query APIs (plus callback interfaces for asynchronous server-browser results).
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), `STEAMMATCHMAKING_INTERFACE_VERSION="SteamMatchMaking009"`, `STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION="SteamMatchMakingServers002"`, many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Match entry point for lobby lifecycle, metadata, chat, and classic server discovery/ping/player/rules.
- **Risks:** Callback object lifetime is critical; docs warn of crashes if not canceling queries before handler destruction. Lobby filters reset every `RequestLobbyList()`.
- **Study notes:** Separate SteamAPICall-based lobby ops from callback-interface-based server list ops; they use different async patterns.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamnetworking.h`
- **Purpose:** Legacy P2P/network socket APIs (packet-based and socket-style abstractions).
- **Important symbols/config:** `ISteamNetworking`, `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, socket handles/types, `STEAMNETWORKING_INTERFACE_VERSION="SteamNetworking005"`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Enables client-to-client data transport with NAT traversal/relay fallback and old listen/connect model.
- **Risks:** API is marked older/deprecated directionally; misuse of unreliable modes and packet size limits can silently drop data. Session acceptance and channel lifecycle must be handled explicitly.
- **Study notes:** Prefer modern patterns where available; if using this, enforce max payload and explicit session state monitoring.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific host/render interface contract for Steam overlay drawing/input integration.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, gradient enum, color component macros.
- **Dependencies:** `cell/pad.h` and PS3 toolchain types (`DWORD`, `CellPadData`).
- **Integration role:** Game engine implements texture/rect primitives; Steam drives overlay render and input capture calls.
- **Risks:** Platform-specific and non-portable. Host must preserve Steam-managed textures correctly; input-consumption semantics can conflict with game input if ignored.
- **Study notes:** Relevant only for PS3 builds; isolate behind platform guards.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamremotestorage.h`
- **Purpose:** Steam Cloud file API plus legacy Workshop/UGC publish/subscribe operations.
- **Important symbols/config:** `k_unMaxCloudFileSize` (100MB), `ISteamRemoteStorage`, platform flags (`ERemoteStoragePlatform`), visibility enums, UGC/published file handle types, `STEAMREMOTESTORAGE_INTERFACE_VERSION006`, extensive callback set.
- **Dependencies:** `isteamclient.h`, shared IDs/results.
- **Integration role:** Save sync, file sharing, and workshop-like content lifecycle.
- **Risks:** Filename normalization to lowercase can surprise callers. Many async results and callback IDs with reserved/deprecated slots; easy to mishandle state transitions.
- **Study notes:** Distinguish local cache ops (`FileWrite`) from backend-synced/published content ops (`PublishWorkshopFile`, `UGCDownload`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots in Steam library and hook screenshot capture flow.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, `k_ScreenshotThumbWidth=200`, `STEAMSCREENSHOTS_INTERFACE_VERSION001`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`, `CSteamID`.
- **Integration role:** Game can either let overlay capture or intercept and submit custom frames/files.
- **Risks:** Handle lifetime is process-bound; if hooking is enabled, game must actually service requests or screenshots are missed.
- **Study notes:** Thumbnail width constraint is explicit for `AddScreenshotToLibrary`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamuser.h`
- **Purpose:** Per-user account/session interface: login state, auth tickets, voice, app tickets, game-server handshake.
- **Important symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION="SteamUser016"`, `CallbackMsg_t`, callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `EncryptedAppTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared types/enums (`CSteamID`, `EVoiceResult`, auth types).
- **Integration role:** Core identity and auth boundary for clients; provides tickets used by servers and peer auth.
- **Risks:** Authentication is multi-step and callback-driven; missing terminate/cancel calls can leak or leave stale sessions. Voice APIs require tight per-frame draining.
- **Study notes:** Keep client-server auth flow aligned with `ISteamGameServer` expectations.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamuserstats.h`
- **Purpose:** Player stats, achievements, leaderboards, global stats/achievement percentages.
- **Important symbols/config:** `ISteamUserStats`, leaderboard handle types, enums for data request/sort/display/upload behavior, `STEAMUSERSTATS_INTERFACE_VERSION010`, callback structs for stats and leaderboard operations.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (`UGCHandle_t`).
- **Integration role:** Gameplay progression telemetry and ranking integration for client and friends/global views.
- **Risks:** Predominantly async; stale assumptions after failed store can corrupt local model. Callback ID collision risk: both `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` use `+12` in this header.
- **Study notes:** Use call-result handlers (`CCallResult`) consistently; validate score detail count against `k_cLeaderboardDetailsMax`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/isteamutils.h`
- **Purpose:** Utility layer: time/country/image retrieval, API call completion plumbing, overlay status, signature checks.
- **Important symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, `STEAMUTILS_INTERFACE_VERSION005`, callbacks (`IPCountry_t`, `SteamAPICallCompleted_t`, `SteamShutdown_t`, `CheckFileSignature_t`).
- **Dependencies:** `isteamclient.h`, shared enums (`EUniverse`, `ENotificationPosition`, etc.).
- **Integration role:** Cross-cutting support used by most subsystems and callback dispatch handling.
- **Risks:** `GetAPICallResult` requires exact callback type; mismatch yields explicit failure state. Overlay-present requirement can be missed in event-driven render loops.
- **Study notes:** Pair async completion checks with correct callback IDs and failure reasoning API.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser data structures and constants.
- **Important symbols/config:** server field max sizes (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C stdlib headers; optional `NETADR_H` interop.
- **Integration role:** Common wire/data model for `ISteamMatchmakingServers` callbacks and list entries.
- **Risks:** Uses static rotating buffers in `servernetadr_t::ToString` (not thread-safe). Truncation via `strncpy` is guarded but still silent.
- **Study notes:** Good reference for exact metadata limits and server item layout stability assumptions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/steam_api.h`
- **Purpose:** Main public C API surface and callback helper templates wrapping underlying interfaces.
- **Important symbols/config:** Init/shutdown (`SteamAPI_Init`, `SteamAPI_Shutdown`), global accessors (`SteamUser()`, etc.), callback registration APIs, `CCallbackBase`, `CCallResult`, `CCallback`, interface export macro `S_API`, optional `VERSION_SAFE_STEAM_API_INTERFACES` context class.
- **Dependencies:** Includes all major interface headers; platform/export macros.
- **Integration role:** Primary integration header for client apps; defines standard callback plumbing pattern.
- **Risks:** Binary interface concerns (non-virtual destructor intentionally omitted). Mismanaging callback registration/unregistration can crash on dangling object callbacks.
- **Study notes:** `CSteamAPIContext::Init()` is the key map of required interface version strings and null-check sequence.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_118/steam_gameserver.h`
- **Purpose:** Game-server bootstrap wrappers and server-specific API context helpers.
- **Important symbols/config:** `SteamGameServer_Init*`, `SteamGameServer_RunCallbacks`, `EServerMode`, accessor wrappers (`SteamGameServer()`, `SteamGameServerStats()`, etc.), `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- **Integration role:** Entry point for dedicated server process setup and callback loop.
- **Risks:** Init parameters (ports/mode/version string) are operationally critical. In `CSteamGameServerAPIContext::Init()`, final HTTP null-check appears to check `m_pSteamGameServerStats` instead of `m_pSteamHTTP` (likely bug/typo in header).
- **Study notes:** Mirrors `steam_api.h` “context + version-safe” pattern, but for server-side interfaces only.

