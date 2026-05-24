# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteammasterserverupdater.h

Source group: `group-018049-b525fec1edae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps (mainly tooling/debug scenarios).
- **Important symbols/config:** `ISteamAppList`; `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t`, `SteamAppUninstalled_t`.
- **Dependencies:** `isteamclient.h` (callback IDs/macros/packing), `steamtypes.h` (`AppId_t`).
- **Integration role:** Accessed through `ISteamClient::GetISteamAppList`; reacts to app install/uninstall events.
- **Risks:** Explicitly access-restricted; install/build data can change asynchronously; string buffer sizing/`-1` handling required.
- **Study notes:** Treat as optional capability; gate usage by interface availability and callback pump.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamapps.h`
- **Purpose:** Runtime app entitlement/install metadata (subscription, DLC, language, ownership, beta branch, depots).
- **Important symbols/config:** `ISteamApps`; DLC/ownership methods; `RequestAppProofOfPurchaseKey`; `GetLaunchQueryParam`; `STEAMAPPS_INTERFACE_VERSION006`; callbacks/structs like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Steam core types/callback system from `isteamclient.h` + shared enums/types (`AppId_t`, `EResult`, `DepotId_t`).
- **Integration role:** Common gatekeeper for content availability and launch-parameter driven behavior.
- **Risks:** Async key retrieval; branch/content state changes over time; launch params reserve `@` and `_` prefixes.
- **Study notes:** Distinguish “owned” vs “installed”; consume callbacks for dynamic updates.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamappticket.h`
- **Purpose:** Private/versioned access to app ownership ticket blob slices for DRM/ownership checks.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Low-level ticket extraction path used by security/DRM wrappers.
- **Risks:** Raw buffer/index contract is fragile; caller must manage buffer size/offset interpretation correctly.
- **Study notes:** Keep tightly scoped; prefer higher-level auth APIs when possible.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamclient.h`
- **Purpose:** Root factory/router for all Steam interfaces, user/pipe lifecycle, callback ID taxonomy.
- **Important symbols/config:** `ISteamClient`; `HSteamPipe`, `HSteamUser`; interface getters; `STEAMCLIENT_INTERFACE_VERSION "SteamClient015"`; callback base enums (`k_iSteam*Callbacks`); callback macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, etc.); packing defines `VALVE_CALLBACK_PACK_SMALL/LARGE`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; platform-specific packing behavior.
- **Integration role:** Central integration hinge for acquiring all subsystem interfaces and driving callbacks/perf hooks.
- **Risks:** Version-string mismatch breaks interface fetch; packing mismatch causes ABI corruption; some macro helpers show suspicious counts (`END_DEFINE_CALLBACK_5/8/9` use odd `BEGIN` values).
- **Study notes:** This header defines ABI assumptions for many others; verify pack settings first when debugging callback struct issues.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamcontroller.h`
- **Purpose:** Legacy native Steam Controller interface (init/state/haptics/mode overrides).
- **Important symbols/config:** `ISteamController`; `MAX_STEAM_CONTROLLERS 16`; `ESteamControllerPad`; `STEAMCONTROLLER_INTERFACE_VERSION` (string has no numeric suffix here).
- **Dependencies:** `isteamclient.h`, `steamcontrollerpublic.h`.
- **Integration role:** Optional input path exposed via `ISteamClient::GetISteamController`.
- **Risks:** Old API surface; explicit `Init/Shutdown` lifecycle required; partial callback section (commented placeholder) indicates limited event model in this header.
- **Study notes:** For modern projects, compare against newer Steam Input APIs before relying on this one.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamfriends.h`
- **Purpose:** Social graph/persona presence/overlay/chat/clan/following APIs.
- **Important symbols/config:** `ISteamFriends`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; rich presence constants; many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, lobby/chat/join/follower events); `SteamFriends014`.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, callback pack macros.
- **Integration role:** Feeds in-game social UI, overlay flows, invites, and lobby-adjacent identity data.
- **Risks:** Heavy async behavior; data freshness/visibility depends on relationship/context; avatar/name fetching may be delayed.
- **Study notes:** Always handle callback-driven updates; avoid storing returned `const char*` long-term.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamgamecoordinator.h`
- **Purpose:** Message queue interface to title-specific Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`; `SteamGameCoordinator001`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Custom protocol channel for game-specific backend features.
- **Risks:** Manual buffer sizing and queue handling; message type/protocol correctness is fully app-defined.
- **Study notes:** Implement robust framing/versioning in app protocol and process `GCMessageFailed_t` retries.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamgameserver.h`
- **Purpose:** Dedicated/listen server auth, identity, server browser metadata, heartbeats, and player validation.
- **Important symbols/config:** `ISteamGameServer`; login/state methods (`LogOn*`, `BSecure`, etc.); auth/session APIs; socket-share methods (`HandleIncomingPacket`, `GetNextOutgoingPacket`); `SteamGameServer012`; flags `k_unServerFlag*`; extensive server callbacks (`GSClientApprove_t`, `GSClientDeny_t`, etc.).
- **Dependencies:** `isteamclient.h` plus shared auth/result enums and types.
- **Integration role:** Core server-side Steam integration for listing, anti-cheat posture, license/auth checks.
- **Risks:** Old/new auth APIs should not be mixed; metadata must be set before login for some fields; callback sequencing is critical.
- **Study notes:** Separate initialization, login, and live-state mutation phases clearly in server lifecycle code.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamgameserverstats.h`
- **Purpose:** Server-authoritative player stats/achievement read-write path.
- **Important symbols/config:** `ISteamGameServerStats`; `RequestUserStats`, `GetUserStat`, `SetUserStat`, `StoreUserStats`; `SteamGameServerStats001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Enables trusted servers to update allowed stat fields for connected users.
- **Risks:** Writes restricted to officially configured servers/stat definitions; async updates can return constraint errors.
- **Study notes:** Re-read stats after invalid-param/store failures to resync canonical values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamhttp.h`
- **Purpose:** Steam-managed HTTP client (request build/send/stream/read/release).
- **Important symbols/config:** `ISteamHTTP`; `HTTPRequestHandle`; methods for headers, params, body, streaming; `STEAMHTTP_INTERFACE_VERSION002`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-client async HTTP with callback integration and Steam offline/cache behavior.
- **Risks:** Must `ReleaseHTTPRequest`; streaming vs non-streaming read paths are distinct; comment text around http/https support is inconsistent.
- **Study notes:** Treat status code + `m_bRequestSuccessful` jointly; always preflight buffer sizes with size-query methods.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteammasterserverupdater.h`
- **Purpose:** Deprecated stub.
- **Important symbols/config:** Only `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Hard compile stop if included.
- **Risks:** Any transitive include of this file breaks build immediately.
- **Study notes:** Remove/replace any include references; use `ISteamGameServer` updater paths instead.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteammatchmaking.h`
- **Purpose:** Favorites storage, lobby APIs, and server list/query interfaces.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`; lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`); callback interfaces for server queries; callbacks like `LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyMatchList_t`; versions `SteamMatchMaking009`, `SteamMatchMakingServers002`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Main multiplayer discovery layer (lobbies + server browser pipeline).
- **Risks:** Async-heavy with callback object lifetime hazards (must cancel queries before destructor); numerous filter semantics to apply in correct order.
- **Study notes:** Encapsulate request lifecycle and cancellation rigorously to avoid use-after-free crashes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteammusic.h`
- **Purpose:** Control Steam client music playback from game context.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; playback and volume methods; `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lightweight integration for game UI controlling global Steam music.
- **Risks:** Feature may be disabled/unavailable (`BIsEnabled`); global side effects beyond game scope.
- **Study notes:** Guard UI/actions behind capability checks and callback updates.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteammusicremote.h`
- **Purpose:** Expose an external music service to Steam’s remote music UI.
- **Important symbols/config:** `ISteamMusicRemote`; registration/activation, capability toggles, playback state updates, queue/playlist/current-entry APIs; `STEAMMUSICREMOTE_INTERFACE_VERSION001`; many remote control callbacks.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Bi-directional bridge between Steam UI controls and app-managed music provider.
- **Risks:** Requires strict state-machine ordering (`WillChange`/`DidChange` patterns); callback IDs near end appear to use `k_iSteamMusicCallbacks` rather than `k_iSteamMusicRemoteCallbacks` (potential typo/inconsistency).
- **Study notes:** Validate callback routing carefully in implementation/tests due to possible ID inconsistencies.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamnetworking.h`
- **Purpose:** Legacy P2P and socket-style networking APIs (NAT traversal + relay fallback).
- **Important symbols/config:** `ISteamNetworking`; `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`; socket handles/types and state enums; `SteamNetworking005`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing from `isteamclient.h`.
- **Integration role:** Peer networking/data transport for multiplayer systems.
- **Risks:** Old interface; packet size limits and reliability tradeoffs; requires explicit accept/close lifecycle and channel management.
- **Study notes:** Prefer session-less P2P methods over older socket-style APIs unless compatibility constraints require them.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay render/input host contract between game and Steam.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; color macros; gradient enum; methods for texture upload/render/input forwarding.
- **Dependencies:** PS3 `cell/pad.h`; platform-specific types like `DWORD`, `CellPadData`.
- **Integration role:** Required glue for rendering Steam overlay inside PS3 engine frame/input loop.
- **Risks:** Platform-locked; texture lifetime rules strict (“must not evict”); input capture semantics can interfere with game controls.
- **Study notes:** Treat as archival/legacy unless maintaining PS3 branch.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs plus legacy Workshop/UGC publishing and subscription flows.
- **Important symbols/config:** `ISteamRemoteStorage`; size constants (`k_unMaxCloudFileChunkSize`, filename/tag limits); many enums (`ERemoteStoragePlatform`, `EWorkshopFileType`, etc.); rich callback set for sync/share/publish/subscribe/download.
- **Dependencies:** `isteamclient.h`; shared compile-time assert macro from `isteamclient.h` is used in this file.
- **Integration role:** Save sync, shared file handles, and older Workshop content management.
- **Risks:** Large API surface with many async callresults; strict file size/chunking rules; platform-specific branches (`_PS3/_SERVER`) complicate behavior.
- **Study notes:** Separate cloud-save concerns from Workshop concerns in architecture; always handle callback result codes for reconciliation.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamscreenshots.h`
- **Purpose:** Add/manage screenshots in Steam library and screenshot hook behavior.
- **Important symbols/config:** `ISteamScreenshots`; `ScreenshotHandle`; `WriteScreenshot`, `AddScreenshotToLibrary`, `HookScreenshots`, tagging methods; `STEAMSCREENSHOTS_INTERFACE_VERSION002`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` (and remote storage type for published file tags).
- **Integration role:** Game-controlled screenshot capture/tag pipeline integrated with Steam overlay.
- **Risks:** Hook mode shifts responsibility to game; thumbnail constraints/documented formats must be respected.
- **Study notes:** In hook mode, ensure reliable callback-to-write path to avoid dropped user screenshot actions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamugc.h`
- **Purpose:** Newer Workshop/UGC query and item update API (compared with older remote storage publish APIs).
- **Important symbols/config:** `ISteamUGC`; query/update handles; enums for matching/list/sort/query/update status; `SteamUGCDetails_t`; interface version `STEAMUGC_INTERFACE_VERSION002`; callbacks for query/details/create/update/install.
- **Dependencies:** `isteamclient.h` and constants/types from remote storage-related headers via transitive includes.
- **Integration role:** Primary structured interface for Workshop discovery, item authoring, and subscriptions in this SDK generation.
- **Risks:** Async/multi-step workflow (create/update/submit/progress); cache-vs-fresh data semantics; large metadata buffers.
- **Study notes:** Model operations as explicit state machines; release query handles to avoid leaks.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamunifiedmessages.h`
- **Purpose:** Binary service method/notification transport (mainly for non-C++ integrations per comments).
- **Important symbols/config:** `ISteamUnifiedMessages`; `ClientUnifiedMessageHandle`; send/get-response/release methods; `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`; callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Callback packing and `EResult` types via core Steam headers.
- **Integration role:** Generic RPC-like path over Steam client for service methods.
- **Risks:** Manual handle lifecycle; binary payload contract external to this header; response readiness polling needed.
- **Study notes:** Wrap with higher-level serializer and strict release discipline.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamuser.h`
- **Purpose:** Per-user identity/session/auth/voice/ticket APIs.
- **Important symbols/config:** `ISteamUser`; login/state (`BLoggedOn`, `GetSteamID`), game connection auth (`InitiateGameConnection`), voice capture/decompress, auth tickets, encrypted app ticket, level/badges; `SteamUser017`; many user/session callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Foundation for client identity, multiplayer auth handshake, and user-level security tokens.
- **Risks:** Multiple auth mechanisms with different lifecycles; voice APIs require frequent polling and correct buffer sizing; async callback handling mandatory.
- **Study notes:** Keep auth-ticket generation/validation and cleanup (`CancelAuthTicket`, `EndAuthSession`) tightly paired.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_130/isteamuserstats.h`
- **Purpose:** Player stats, achievements, leaderboards, and global stats.
- **Important symbols/config:** `ISteamUserStats`; stat/achievement access, leaderboard find/download/upload, global achievement/global stat APIs; constants for names/details; interface `STEAMUSERSTATS_INTERFACE_VERSION011`; callback set (`UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (`UGCHandle_t` etc.).
- **Integration role:** Core progression/competition telemetry and presentation layer.
- **Risks:** Async callresult-heavy; data can be rejected on store requiring re-sync; callback ID collision risk present in file (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both use `+12`).
- **Study notes:** Build robust callback routing/tests; verify expected callback IDs against runtime SDK behavior for this version.

