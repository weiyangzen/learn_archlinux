# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteammasterserverupdater.h

Source group: `group-018003-163181723b25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamapps.h`
- **Purpose:** App/DLC ownership and install-state interface for the running Steam app.
- **Important symbols/configuration:** `ISteamApps`; version string `STEAMAPPS_INTERFACE_VERSION004`; DLC callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** Uses `AppId_t`, `SteamAPICall_t`, and callback base IDs from core Steam headers.
- **Integration role:** Lets game logic gate features by subscription, language, free-weekend licensing, and DLC presence/install control.
- **Risks:** Pointer-returned strings are transient; DLC index APIs require bounds discipline; ownership checks can be stale if callback flow is ignored.
- **Study notes:** Track async/state transitions via callbacks rather than polling only; treat free-weekend checks as licensing edge-case paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamappticket.h`
- **Purpose:** Minimal private interface to extract ownership ticket data for stronger DRM/ownership validation.
- **Important symbols/configuration:** `ISteamAppTicket::GetAppOwnershipTicketData`; version `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, app/steam ID offsets into buffer).
- **Integration role:** Supplies raw signed ticket plus offsets for appid/steamid/signature fields to external verification code.
- **Risks:** Buffer sizing and offset handling are error-prone; interface assumes fixed type widths per version.
- **Study notes:** Treat returned indices as ABI-contract data; keep parser version-locked.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamclient.h`
- **Purpose:** Root factory/transport interface for obtaining all Steam subsystem interfaces via user/pipe handles.
- **Important symbols/configuration:** `HSteamPipe`, `HSteamUser`; `ISteamClient`; version `SteamClient010`; callback base enums (`k_iSteam*Callbacks` ranges).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, forward declarations for all subsystem interfaces.
- **Integration role:** Central object behind `SteamAPI_Init`; creates users/pipes and retrieves versioned interfaces.
- **Risks:** Version-string mismatch returns null interfaces; lifecycle mistakes with `CreateSteamPipe`/`ReleaseUser`/`BReleaseSteamPipe` can break callback dispatch.
- **Study notes:** Understand handle topology first (pipe -> user -> interfaces); callback base IDs are global routing constants used across headers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamfriends.h`
- **Purpose:** Friends/social graph, persona state, overlay entrypoints, clan/member queries, rich presence, invite flows.
- **Important symbols/configuration:** `ISteamFriends`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; version `SteamFriends009`; many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; types `CSteamID`, `CGameID`, `AppId_t`.
- **Integration role:** Social UX backbone and overlay bridge used by lobby, matchmaking, profile/avatar, and join-in-progress experiences.
- **Risks:** Many APIs rely on async data arrival; stale assumptions about persona/avatar availability cause null/placeholder behavior; transient string pointers.
- **Study notes:** Separate synchronous relationship checks from async info hydration (`RequestUserInformation`/callbacks).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamgamecoordinator.h`
- **Purpose:** Lightweight message queue interface to app-specific Game Coordinator backend.
- **Important symbols/configuration:** `ISteamGameCoordinator`; `EGCResults`; version `SteamGameCoordinator001`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport for game-specific protocol messages outside generic matchmaking/friends APIs.
- **Risks:** Manual buffer sizing and queue semantics (`BufferTooSmall` leaves message queued); requires strict message-type contract with backend.
- **Study notes:** Implement robust dequeue loop and typed message framing.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamgameserver.h`
- **Purpose:** Server-side auth, identity, listing/status updates, policy/reputation, and secure ticket session APIs.
- **Important symbols/configuration:** `ISteamGameServer`; version `SteamGameServer010`; server flags `k_unServerFlag*`; callbacks like `GSClientApprove_t`, `GSReputation_t`.
- **Dependencies:** `isteamclient.h`; shared enums/types from `steamclientpublic.h`.
- **Integration role:** Core dedicated/listen server bridge to Steam backend (auth/VAC/listing/player metadata).
- **Risks:** Old and new auth APIs must not be mixed; async callbacks determine final auth outcomes; misreporting server state harms discoverability/security posture.
- **Study notes:** Model server flow as state machine: logon -> authenticate -> update user/server -> disconnect cleanup.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamgameserverstats.h`
- **Purpose:** Game server authority interface for reading/updating player stats/achievements.
- **Important symbols/configuration:** `ISteamGameServerStats`; version `SteamGameServerStats001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, shared `EResult`/`CSteamID`.
- **Integration role:** Server-managed stat writes for official server ranges, with async fetch/store lifecycle.
- **Risks:** Writes can be rejected (`k_EResultInvalidParam`) due to constraints/outdated values; must re-sync after rejection.
- **Study notes:** Treat `RequestUserStats` as cache load gate before reads/writes.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamgamestats.h`
- **Purpose:** Session/row-oriented gameplay telemetry API (separate from user stats/achievements).
- **Important symbols/configuration:** `ISteamGameStats`; version `SteamGameStats001`; `EGameStatsAccountType`; callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** `isteamclient.h`, `RTime32`, `EResult`.
- **Integration role:** Structured event/session reporting pipeline for analytics-style game stats.
- **Risks:** Caller must maintain session/row IDs and commit ordering; typoed method name `AddRowAtributeString` is part of ABI and must be called as-is.
- **Study notes:** Distinguish this API from leaderboard/user-stat APIs; different storage semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamhttp.h`
- **Purpose:** Steam-managed async HTTP client abstraction with request handles and callbacks.
- **Important symbols/configuration:** `HTTPRequestHandle`, `ISteamHTTP`, version `STEAMHTTP_INTERFACE_VERSION001`, callback `HTTPRequestCompleted_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-game HTTP transport integrated with Steam callback/call-result model.
- **Risks:** Must release request handles; response header/body require two-step size/read calls; comments reflect mixed http/https support wording ambiguity.
- **Study notes:** Build strict request lifecycle wrapper (create -> configure -> send -> read -> release).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteammasterserverupdater.h`
- **Purpose:** Server advertisement/update channel to Steam master servers.
- **Important symbols/configuration:** `ISteamMasterServerUpdater`; version `SteamMasterServerUpdater001`; `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Supplies server browser metadata and heartbeat/packet relay behavior for listing visibility.
- **Risks:** GameSocketShare mode requires correct packet forwarding; stale key-values/heartbeat control can make server invisible or misrepresented.
- **Study notes:** Understand split between `ISteamGameServer` status and updater query/rules path.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteammatchmaking.h`
- **Purpose:** Lobby/favorites APIs and separate server-list query interfaces with callback-handler classes.
- **Important symbols/configuration:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, enums `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`; versions `SteamMatchMaking008` and `SteamMatchMakingServers002`; many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** High-level multiplayer discovery and pre-game coordination (lobbies) plus low-level server browser querying.
- **Risks:** Async-heavy API; callback object lifetime bugs can crash if queries not canceled before destruction; lobby metadata consistency depends on callback handling.
- **Study notes:** Keep lobby path and server-list path conceptually separate; both use different callback mechanisms.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/socket networking API (sessionless P2P + older socket-style APIs).
- **Important symbols/configuration:** `ISteamNetworking`; `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, `ESNetSocketState`; version `SteamNetworking005`; callbacks for session requests/failures/socket status.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer-to-peer packet exchange and legacy connection abstraction used by older titles.
- **Risks:** MTU-sensitive packet sizes; reliability modes affect latency/backpressure; older socket API marked for eventual removal.
- **Study notes:** Prefer modernized patterns where possible; if used, enforce channel/session cleanup (`CloseP2PSessionWithUser`, etc.).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific contract between game renderer/input loop and Steam overlay subsystem.
- **Important symbols/configuration:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; `EOverlayGradientDirection`; ARGB helper macros.
- **Dependencies:** `cell/pad.h` and PS3 platform types (`DWORD`, `CellPadData`).
- **Integration role:** Steam requests texture uploads/draw calls through host; game notifies render/input each frame.
- **Risks:** Texture lifetime is strict (“must not evict” until told); input consumption semantics can break game controls if ignored.
- **Study notes:** Treat as bidirectional bridge: Steam drives drawing primitives; game owns backend rendering implementation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamremotestorage.h`
- **Purpose:** Steam Cloud file I/O and UGC handle download/share APIs.
- **Important symbols/configuration:** `ISteamRemoteStorage`; `UGCHandle_t`; platform mask `ERemoteStoragePlatform`; version `STEAMREMOTESTORAGE_INTERFACE_VERSION004`; sync/share/download callbacks.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Save/config cloud sync and file-sharing plumbing for user-generated artifacts.
- **Risks:** Filenames are case-insensitive/lowercased automatically; pointer lifetimes (downloaded filename) are limited; sync conflict handling needed on PS3.
- **Study notes:** Combine quota checks + cloud enable flags with robust conflict/error callback handling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamuser.h`
- **Purpose:** Per-user account/session interface: login state, auth tickets, voice capture, encrypted app tickets, server advertise.
- **Important symbols/configuration:** `ISteamUser`; version `SteamUser015`; callback structs for connection/auth/txn/tickets.
- **Dependencies:** `isteamclient.h`, shared auth/result enums from `steamclientpublic.h`.
- **Integration role:** Client identity and authentication foundation consumed by multiplayer, commerce, and anti-cheat flows.
- **Risks:** Ticket/session APIs demand strict pairing (`BeginAuthSession`/`EndAuthSession`, `GetAuthSessionTicket`/`CancelAuthTicket`); voice APIs require frequent polling to avoid data loss.
- **Study notes:** Separate legacy `InitiateGameConnection` path from newer auth session APIs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamuserstats.h`
- **Purpose:** Client stats/achievements + leaderboards + related async callbacks.
- **Important symbols/configuration:** `ISteamUserStats`; leaderboard handles/types; version `STEAMUSERSTATS_INTERFACE_VERSION009`; callback set (`UserStatsReceived_t`, `Leaderboard*`, etc.).
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (UGC handles).
- **Integration role:** Main progression/score persistence layer and community leaderboard integration.
- **Risks:** Async ordering is critical (`RequestCurrentStats` before use); leaderboard entry handles are transient after iteration; upload may not change rank/score.
- **Study notes:** Wrap each async call with typed `CCallResult` handlers and explicit lifetime rules.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/isteamutils.h`
- **Purpose:** Cross-cutting utility services: timing, image fetch, overlay status, async call result plumbing, signature checks.
- **Important symbols/configuration:** `ISteamUtils`; `ESteamAPICallFailure`; version `SteamUtils005`; callbacks `SteamAPICallCompleted_t`, `SteamShutdown_t`, etc.
- **Dependencies:** `isteamclient.h`; shared enums/types.
- **Integration role:** Supporting infrastructure used by most higher-level interfaces and callback/result dispatch loops.
- **Risks:** Misusing call-result APIs (`GetAPICallResult` with wrong callback ID) yields mismatch failures; overlay present polling needed for event-driven render loops.
- **Study notes:** Treat as operational diagnostics + async infrastructure, not game-feature domain API.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/matchmakingtypes.h`
- **Purpose:** Shared matchmaking data types for filters, server addressing, and server item metadata.
- **Important symbols/configuration:** `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, `EMatchMakingServerResponse`.
- **Dependencies:** C stdlib headers; `CSteamID` from broader SDK context.
- **Integration role:** Value containers used by `ISteamMatchmakingServers` request/filter/detail APIs.
- **Risks:** Uses fixed-size C strings and `strncpy`; static rotating buffer in `ToString` is non-thread-safe/reentrant.
- **Study notes:** Good place to inspect wire-facing server fields and address/port semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/steam_api.h`
- **Purpose:** Primary public client-side API entrypoint header, export macros, init/shutdown, interface getters, callback helper templates.
- **Important symbols/configuration:** `SteamAPI_Init`, `SteamAPI_RunCallbacks`, `SteamClient()`, `SteamUser()/...`; templates `CCallback`, `CCallResult`; optional `VERSION_SAFE_STEAM_API_INTERFACES`.
- **Dependencies:** Aggregates most interface headers (`isteam*`).
- **Integration role:** Canonical integration surface most games compile against.
- **Risks:** Callback registration lifecycle mistakes can leak or crash; ABI-sensitive no-virtual-destructor patterns are intentional.
- **Study notes:** Understand `VERSION_SAFE` path and `CSteamAPIContext::Init` version-string negotiation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/steam_gameserver.h`
- **Purpose:** Game-server-side bootstrap/header wrapper parallel to `steam_api.h`.
- **Important symbols/configuration:** `SteamGameServer_Init`, `SteamGameServer_RunCallbacks`, `EServerMode`; `CSteamGameServerAPIContext` for version-safe mode.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- **Integration role:** Provides process-level game server init/shutdown and accessors for server subsystems.
- **Risks:** Incorrect mode/port configuration affects listing/auth; server callback loop is separate from client loop.
- **Study notes:** Compare with client context initialization to understand shared vs server-only interfaces.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/steamclientpublic.h`
- **Purpose:** Core shared types/enums and value objects used by both client and server interfaces.
- **Important symbols/configuration:** `EResult`, auth enums, `EUniverse`, `EAccountType`, chat/notification enums; major value classes `CSteamID`, `CGameID`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Fundamental ABI/type contract across the whole SDK.
- **Risks:** Bitfield-packed ID structures are platform/endianness sensitive; invalid constructor overloads intentionally block accidental implicit conversions.
- **Study notes:** Master this file first for semantic meaning of IDs, results, auth responses, and callback enums.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/steamencryptedappticket.h`
- **Purpose:** Utility C-style helpers for decrypting and inspecting encrypted app tickets.
- **Important symbols/configuration:** `k_nSteamEncryptedAppTicketSymmetricKeyLen` (32); functions `SteamEncryptedAppTicket_BDecryptTicket`, `..._BIsTicketForApp`, `..._GetTicketSteamID`, etc.
- **Dependencies:** `steam_api.h` and its types (`CSteamID`, `AppId_t`, `RTime32`).
- **Integration role:** Post-processing layer for `ISteamUser::RequestEncryptedAppTicket` / `GetEncryptedAppTicket`.
- **Risks:** Security-critical key handling and buffer sizing; all accessors valid only after successful decrypt.
- **Study notes:** Treat decrypt outcome as hard gate before any field reads.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/steamhttpenums.h`
- **Purpose:** Shared HTTP method/status enums for Steam HTTP APIs.
- **Important symbols/configuration:** `EHTTPMethod` (GET/HEAD/POST currently), `EHTTPStatusCode` (100-505 set).
- **Dependencies:** None beyond basic compile guards.
- **Integration role:** Typed constants used by `ISteamHTTP` request creation and completion handling.
- **Risks:** Limited method support in this SDK version; callers expecting PUT/DELETE need alternative paths.
- **Study notes:** Status codes map directly to RFC-style handling branches in client code.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/steamps3params.h`
- **Purpose:** PS3 bootstrap parameter and memory-hook structures for loading Steam PS3 runtime.
- **Important symbols/configuration:** `SteamPS3Params_t`, fixed max path/ID sizes, nested init flags (`Ps3netInit_t`, etc.), `SteamPS3Memory_t`.
- **Dependencies:** Platform C/C++ runtime types (`size_t`, pointers) and PS3 environment assumptions.
- **Integration role:** Required configuration blob for PS3-specific `SteamAPI_Init`/`SteamGameServer_Init` variants.
- **Risks:** Static-size buffers and platform init flags demand strict setup; allocator callbacks are critical if single-allocation mode used.
- **Study notes:** Mostly platform scaffolding; relevant when auditing legacy console support branches.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112x/steamtypes.h`
- **Purpose:** Foundational primitive typedefs and universal constants for Steam SDK portability.
- **Important symbols/configuration:** integer typedefs (`uint32`, `int64`, etc.), `AppId_t`, `DepotId_t`, `SteamAPICall_t`, `RTime32`, invalid constants.
- **Dependencies:** Compiler/platform preprocessor detection (`_WIN32`, `__GNUC__`, `_PS3`, x64).
- **Integration role:** Lowest-level type contract included nearly everywhere.
- **Risks:** Compile-time platform macros affect ABI; duplicate `uint8` guards indicate legacy compatibility concerns.
- **Study notes:** Essential for reading all other headers correctly, especially ID sizes and invalid sentinel values.

