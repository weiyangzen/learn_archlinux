# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteammasterserverupdater.h

Source group: `group-018047-4233312edcb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (debug/tooling use).
- **Important symbols/config:** `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` (`k_iSteamAppListCallbacks + {1,2}`).
- **Dependencies:** `isteamclient.h` (callback macros, callback base IDs, pack defines), `steamtypes.h` (`AppId_t`).
- **Integration role:** Accessed via `ISteamClient::GetISteamAppList`; complements `ISteamApps` with install-discovery and install-dir lookup.
- **Risks:** Explicitly access-restricted by Valve; string buffer sizing (`GetAppName`, `GetAppInstallDir`) and `-1` error contract must be handled.
- **Study notes:** Event-driven tools should subscribe to install/uninstall callbacks instead of polling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamapps.h`
- **Purpose:** Runtime app entitlement/configuration interface (ownership, DLC, depots, branch, install state, launch params).
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION006`; key callbacks/structs: `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`; legacy key size `k_cubAppProofOfPurchaseKeyMax=64`.
- **Dependencies:** Relies on Steam fundamental types (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`) and callback base `k_iSteamAppsCallbacks`.
- **Integration role:** Primary game-side gate for DLC/features and launch-time behavior, often paired with `ISteamUser`/`ISteamFriends`.
- **Risks:** Many values are dynamic (DLC/install/build changes at runtime); async key retrieval requires callback flow; reserved query-param prefixes (`@`, `_`) can cause feature collisions.
- **Study notes:** Distinguish “installed” vs “owned/subscribed”; use callbacks to refresh UI/state after entitlement changes.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamappticket.h`
- **Purpose:** Private/versioned accessor for app ownership ticket internals (DRM/ownership validation support).
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`; uses raw buffer offsets (`piAppId`, `piSteamId`, `piSignature`) into signed blob.
- **Integration role:** Low-level validation path for wrappers/tools that need signed ownership evidence.
- **Risks:** Offset-based parsing is brittle across interface versions; buffer-length discipline is critical.
- **Study notes:** Treat returned data as opaque signed payload + indices, not a stable struct ABI.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamclient.h`
- **Purpose:** Root Steamworks client factory/interface router; owns pipes/users and versioned interface retrieval.
- **Important symbols/config:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient014"`; callback category IDs (`k_iSteam*Callbacks`); callback definition macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_n`); pack config (`VALVE_CALLBACK_PACK_SMALL/LARGE`) and `ValvePackingSentinel_t` asserts.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward declarations for all major interfaces.
- **Integration role:** Central bootstrap behind `SteamAPI_Init()` patterns; establishes ABI conventions for callbacks and packing used by all other headers.
- **Risks:** ABI/packing mismatch across platforms breaks callback struct layout; strict interface-version strings required; notable macro inconsistencies (`END_DEFINE_CALLBACK_5/8/9` member-count constants look off).
- **Study notes:** This header is the compatibility anchor; verify pack mode and interface versions first when debugging integration issues.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamcontroller.h`
- **Purpose:** Early/native Steam Controller input and haptics API.
- **Important symbols/config:** `ISteamController`; `MAX_STEAM_CONTROLLERS=16`; `ESteamControllerPad`; `STEAMCONTROLLER_INTERFACE_VERSION` (no numeric suffix here).
- **Dependencies:** `isteamclient.h` (pack/callback infra), `steamcontrollerpublic.h` (`SteamControllerState_t`).
- **Integration role:** Optional input backend for direct controller polling + haptic pulse control.
- **Risks:** Requires explicit `Init`/`Shutdown`; config path dependency (`Init` arg); callback section is effectively unused/commented.
- **Study notes:** API appears legacy compared with newer Steam Input APIs; use mainly for compatibility research.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamfriends.h`
- **Purpose:** Social graph, persona, overlays, clan/lobby chat, rich presence, and follower APIs.
- **Important symbols/config:** `ISteamFriends`; interface `SteamFriends014`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`, `EUserRestriction`; many callbacks from `PersonaStateChange_t` through `SetPersonaNameResponse_t`.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; heavy use of `CSteamID`, `SteamAPICall_t`, `EChatEntryType`.
- **Integration role:** Bridges UI/social state with gameplay (invites, join requests, overlay navigation, presence-driven joins).
- **Risks:** Many operations are async and stateful; persona/avatar data may be unavailable initially; chat and overlay APIs need robust callback handling.
- **Study notes:** Presence keys (`status`, `connect`) are contract-critical for friend join flows; avoid caching returned string pointers long-term.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamgamecoordinator.h`
- **Purpose:** Message queue interface between game and Valve Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Low-level transport for game-specific backend protocols (e.g., inventories/match systems in Valve titles).
- **Risks:** Manual message typing/payload schema ownership is external; queue handling must cope with buffer-too-small and retry semantics.
- **Study notes:** Pattern is poll/consume with callback nudges; robust framing/versioning must be implemented above this API.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamgameserver.h`
- **Purpose:** Full dedicated/listen server-side Steam integration: login, auth, browser metadata, heartbeats, compatibility.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; flags `k_unServerFlag*`; callbacks like `GSClientApprove_t`, `GSClientDeny_t`, `GSPolicyResponse_t`, `GSReputation_t`.
- **Dependencies:** `isteamclient.h`; shared types from `steamclientpublic.h` transitively.
- **Integration role:** Server registration + client ticket auth + server browser presence + VAC/security status.
- **Risks:** Old vs new auth APIs are both present (must not mix); lifecycle ordering matters (set server properties before `LogOn`); packet-share mode requires strict per-frame handling.
- **Study notes:** This header defines both control-plane (Steam backend) and data-plane helper hooks (incoming/outgoing packet multiplexing).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamgameserverstats.h`
- **Purpose:** Server-authoritative reads/writes of player stats/achievements.
- **Important symbols/config:** `ISteamGameServerStats`; interface `SteamGameServerStats001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, `CSteamID`, `EResult`, `SteamAPICall_t`.
- **Integration role:** Used by official game servers to mutate allowed stats and persist them through Steam.
- **Risks:** Only permitted for configured “official” servers/IP ranges; async store can return `k_EResultInvalidParam` requiring reconciliation.
- **Study notes:** Keep a local re-read/reconcile path after failed stores to avoid stat drift.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamhttp.h`
- **Purpose:** Steam-mediated HTTP client API with async completion and optional streaming.
- **Important symbols/config:** `ISteamHTTP`; `HTTPRequestHandle`; `STEAMHTTP_INTERFACE_VERSION002`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-client network utility for game services without direct external HTTP stack usage.
- **Risks:** Handle lifecycle must end with `ReleaseHTTPRequest`; pre-send mutability constraints; streaming offsets/sizes must match callback-provided values.
- **Study notes:** API comments mention HTTP-only historically but examples include HTTPS; test behavior per runtime client version.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteammasterserverupdater.h`
- **Purpose:** Deprecated/removed legacy header.
- **Important symbols/config:** Hard `#error "This file isn't used any more"`.
- **Dependencies:** None by design.
- **Integration role:** Sentinel to prevent accidental inclusion.
- **Risks:** Any include path or stale code depending on this will fail compilation immediately.
- **Study notes:** Modern equivalents are server APIs in `isteamgameserver.h` and matchmaking server query APIs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteammatchmaking.h`
- **Purpose:** Lobby/favorites matchmaking plus server list query interfaces and callback contracts.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), callback interfaces for server list/ping/player/rules.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core client-side discovery and session assembly (lobbies, server browsers, direct server metadata).
- **Risks:** High async/callback complexity; callback object lifetime management is critical (must cancel queries before destruction); many operations depend on connection state and lobby membership.
- **Study notes:** Filters are ephemeral per `RequestLobbyList`; ownership/joinability/lobby-type semantics are easy sources of bugs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteammusic.h`
- **Purpose:** Control Steam client music playback from game.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h` callback macros.
- **Integration role:** Optional UX integration for in-game media controls.
- **Risks:** External client state dependent (feature may be disabled/not playing); volume range contract is float `[0.0,1.0]`.
- **Study notes:** Tiny API surface; good candidate for simple adapter wrappers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamnetworking.h`
- **Purpose:** Legacy P2P + socket-style networking abstraction over Steam connectivity/NAT traversal/relay.
- **Important symbols/config:** `ISteamNetworking`; enums `EP2PSessionError`, `EP2PSend`, `ESNetSocketState`, `ESNetSocketConnectionType`; structs `P2PSessionState_t`, `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`; interface `SteamNetworking005`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport layer for peer and socket-like communication, including older listen/connect API.
- **Risks:** API explicitly marks socket-style half as older/deprecated directionally; MTU/size constraints and reliability modes require careful protocol design.
- **Study notes:** Prefer session-less `SendP2PPacket` path when studying intended usage; channel semantics are logical multiplexing, not separate links.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific host-rendering bridge for Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; color macros `STEAM_COLOR_*`; `EOverlayGradientDirection`.
- **Dependencies:** `cell/pad.h` and PS3 runtime types (`CellPadData`, `DWORD` usage).
- **Integration role:** Game engine supplies draw/texture methods; Steam overlay calls into host every frame.
- **Risks:** Platform-locked, non-portable includes; strict texture lifetime expectations (“must not evict”).
- **Study notes:** Useful for historical architecture only in modern Proton/Linux contexts.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs + Workshop/published-file lifecycle + UGC download/read APIs.
- **Important symbols/config:** `ISteamRemoteStorage`; max chunk constant `k_unMaxCloudFileChunkSize`; many enums (`ERemoteStoragePlatform`, visibility, workshop types, `EUGCReadAction`); interface `STEAMREMOTESTORAGE_INTERFACE_VERSION012`; extensive callback set `k_iClientRemoteStorageCallbacks + {1..30}`.
- **Dependencies:** `isteamclient.h`; types from Steam core (`UGCHandle_t`, `PublishedFileId_t`, `SteamAPICall_t`).
- **Integration role:** Persistence (cloud saves), content sharing, and workshop item management pipeline.
- **Risks:** Large async surface and handle churn; read/write size constraints (100MB chunk, 200MB total note); platform-conditional PS3 sync behavior differs.
- **Study notes:** Distinguish “remote storage files” vs “workshop published items” vs “UGC download handles”; each has separate lifecycle/callback sets.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamscreenshots.h`
- **Purpose:** Screenshot capture/library/tagging integration.
- **Important symbols/config:** `ISteamScreenshots`; `ScreenshotHandle`; `k_ScreenshotThumbWidth=200`; interface `STEAMSCREENSHOTS_INTERFACE_VERSION002`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`; uses `PublishedFileId_t` and `CSteamID`.
- **Integration role:** Lets game either delegate to overlay or hook hotkey and provide screenshot data/metadata.
- **Risks:** Hook mode requires game to respond correctly to requests; format/dimension constraints for library ingestion.
- **Study notes:** Tagging APIs integrate with social/workshop context after handle is returned.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamugc.h`
- **Purpose:** Query-oriented Workshop/UGC discovery details API.
- **Important symbols/config:** `ISteamUGC`; handles `UGCQueryHandle_t`, `UGCUpdateHandle_t`; enums for query scope/sort/filter; `SteamUGCDetails_t`; interface `STEAMUGC_INTERFACE_VERSION002`; callbacks `SteamUGCQueryCompleted_t`, `SteamUGCRequestUGCDetailsResult_t`.
- **Dependencies:** `isteamclient.h`; relies on constants/types from remote storage headers (`PublishedFileId_t`, file-type enums, max lengths).
- **Integration role:** Read/query layer complementing write/publish flows in `ISteamRemoteStorage`.
- **Risks:** Query handles must be released; many filters only valid for specific query kinds; pagination semantics (`unPage` starts at 1).
- **Study notes:** Separate conceptual planes: “query all/user UGC” vs “request one item details”.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamunifiedmessages.h`
- **Purpose:** Generic binary RPC/notification transport to Steam “unified messages” services.
- **Important symbols/config:** `ISteamUnifiedMessages`; `ClientUnifiedMessageHandle`; `k_InvalidUnifiedMessageHandle`; interface `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`; callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Callback pack macros from `isteamclient.h`; `EResult`.
- **Integration role:** Low-level service-method path, mainly for non-C++/custom binding scenarios per comments.
- **Risks:** Manual serialization and response buffer management are caller responsibility; handle release required.
- **Study notes:** Minimal high-level affordances; treat as transport primitive.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamuser.h`
- **Purpose:** Per-user identity/session/auth/voice/ticket interface.
- **Important symbols/config:** `ISteamUser`; `CallbackMsg_t`; `HSteamCall`; interface `SteamUser017`; auth callbacks (`ValidateAuthTicketResponse_t`, `GetAuthSessionTicketResponse_t`), connectivity callbacks (`SteamServersConnected_t`, `SteamServersDisconnected_t`), microtxn/encrypted-ticket callbacks.
- **Dependencies:** `isteamclient.h`; broad core types (`CSteamID`, `HAuthTicket`, auth enums, voice enums).
- **Integration role:** Fundamental user/session authority used by most gameplay systems (auth, ownership checks, networking identity).
- **Risks:** Multiple auth ticket flows can be misused; voice APIs require frequent polling and buffer sizing discipline; pointer lifetime and async sequencing matter.
- **Study notes:** Differentiate legacy `InitiateGameConnection` flow vs newer auth-session ticket flow.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamuserstats.h`
- **Purpose:** Player stats, achievements, leaderboards, global stats.
- **Important symbols/config:** `ISteamUserStats`; leaderboard handles/types; interface `STEAMUSERSTATS_INTERFACE_VERSION011`; callbacks include `UserStatsReceived_t`, `LeaderboardFindResult_t`, `LeaderboardScoresDownloaded_t`, `LeaderboardScoreUploaded_t`, `GlobalStatsReceived_t`.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (`UGCHandle_t` in leaderboard entries).
- **Integration role:** Progression/telemetry-facing API layer tying gameplay events to Steam backend/social display.
- **Risks:** Extensive async flow and stale-data handling; upload/store can fail with invalid/outdated params; callback ID collision risk here (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`).
- **Study notes:** Leaderboard data retrieval is handle-scoped and transient; consume fully before handle invalidation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/isteamutils.h`
- **Purpose:** User-independent utility services: timing, locale, images, async call plumbing, overlay and text input helpers.
- **Important symbols/config:** `ISteamUtils`; `ESteamAPICallFailure`, `EGamepadTextInputMode`, `EGamepadTextInputLineMode`, `ECheckFileSignature`; interface `SteamUtils007`; callbacks like `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`.
- **Dependencies:** `isteamclient.h` for callback IDs/macros and core types.
- **Integration role:** Cross-cutting support API used by many modules for callback completion, diagnostics, and overlay integration.
- **Risks:** Mis-typed callback expectation in `GetAPICallResult` causes hard-to-debug failures; overlay functions depend on runtime overlay availability/state.
- **Study notes:** Also duplicates some frame/IPC helpers found in `ISteamClient`; useful for instrumentation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129a/matchmakingtypes.h`
- **Purpose:** Shared data types for matchmaking/server browser (filters, server address/item models).
- **Important symbols/config:** Size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C headers `<stdio.h>`, `<string.h>`; Steam base types (`CSteamID`, `uint32`, etc.), optional `NETADR_H`.
- **Integration role:** Value-object layer consumed by `ISteamMatchmakingServers` query APIs.
- **Risks:** Uses fixed-size C buffers and `strncpy`; static ring buffer in `servernetadr_t::ToString` is not thread-safe/reentrant.
- **Study notes:** Filter “key/value” is really opcode/operand; comments document the boolean-prefix filter grammar used by server list queries.

