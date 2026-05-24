# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteammasterserverupdater.h

Source group: `group-018025-4b373bfd4139`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamapps.h`
- **Purpose:** App/DLC entitlement, language, beta branch, and content integrity interface for the current Steam app.
- **Important symbols/configuration:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION005"`; `k_cubAppProofOfPurchaseKeyMax`; callbacks `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `AppProofOfPurchaseKeyResponse_t`.
- **Dependencies:** Uses `AppId_t`, `EResult`, `SteamAPICall_t`, and callback base `k_iSteamAppsCallbacks` (from shared Steam headers).
- **Integration role:** Queried by game code for ownership checks and DLC lifecycle; async key/activation paths integrate with callback pump.
- **Risks:** Typoed enum name `ERegisterActivactionCodeResult` is ABI-visible; ownership checks are async-sensitive for some flows; legacy CD-key path implies brittle operational setup.
- **Study notes:** Track which APIs are sync vs callback-driven; map callback IDs to dispatch code in `steam_api.h`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamappticket.h`
- **Purpose:** Minimal private interface to extract structured offsets from signed app ownership tickets.
- **Important symbols/configuration:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` types and implicit ticket format/version contract.
- **Integration role:** Supports DRM/ownership validation wrappers needing robust ticket parsing without exposing full ticket internals.
- **Risks:** Offset-based API is easy to misuse (buffer sizing, offset trust); comment notes implicit field sizes per interface version.
- **Study notes:** Treat returned offsets/signature ranges as untrusted until bounds-checked in caller.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamclient.h`
- **Purpose:** Root factory/broker interface for pipes, users, and all major Steam subsystem interfaces.
- **Important symbols/configuration:** `HSteamPipe`, `HSteamUser`; `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`; callback-domain base constants (`k_iSteam*Callbacks`); callback introspection macros/classes.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, many forward-declared subsystem interfaces.
- **Integration role:** Central entry for interface acquisition by version string; defines callback ID namespace used across SDK.
- **Risks:** Heavy ABI/version coupling via string versions; macro-based callback metadata is complex and brittle for maintenance.
- **Study notes:** This file defines the callback ID map that other headers build on; essential for tracing callback routing bugs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamfriends.h`
- **Purpose:** Friends graph, persona state, overlay actions, clan/chat, rich presence, followers APIs.
- **Important symbols/configuration:** `ISteamFriends`; relationship/state/flag enums; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends013"`; large callback set (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, `CSteamID`, `SteamAPICall_t`.
- **Integration role:** Social UX and in-game invite/join flows; bridges with matchmaking/lobbies and overlay.
- **Risks:** Many async updates and partial data states (names/avatars/rich presence) can cause stale/UI race behavior.
- **Study notes:** Distinguish immediate getters from data that requires `Request*` calls + callbacks before reliable use.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamgamecoordinator.h`
- **Purpose:** Message queue interface between client and app-specific Game Coordinator (GC).
- **Important symbols/configuration:** `ISteamGameCoordinator`; `EGCResults`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Used by titles with protobuf/custom GC protocols (inventory, matchmaking logic, etc.).
- **Risks:** Queue semantics require strict polling/drain logic; buffer-too-small behavior keeps message queued and can stall consumers.
- **Study notes:** Build robust read loop around `IsMessageAvailable`/`RetrieveMessage` and handle `k_EGCResultBufferTooSmall`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamgameserver.h`
- **Purpose:** Full dedicated/listen server integration: login, auth, browser metadata, heartbeats, reputation, player compatibility.
- **Important symbols/configuration:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`; server flags `k_unServerFlag*`; many server callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`, shared auth/result enums/types.
- **Integration role:** Authoritative server-side Steam identity/auth endpoint and master server advertisement surface.
- **Risks:** Old/new auth APIs explicitly must not be mixed; ordering constraints before `LogOn`; UDP multiplexing mode (`GameSocketShare`) needs careful packet handling.
- **Study notes:** Separate initialization-time immutable fields from runtime mutable server-state APIs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of player stats/achievements for official game servers.
- **Important symbols/configuration:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, `CSteamID`, `EResult`.
- **Integration role:** Complements `ISteamGameServer` for post-auth progression updates.
- **Risks:** Writes only allowed for officially declared servers/stats; invalid-param store responses require resync logic.
- **Study notes:** Cache invalidation matters: stats auto-update scope is limited to users currently on server.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamhttp.h`
- **Purpose:** Asynchronous HTTP client interface with optional streaming callbacks.
- **Important symbols/configuration:** `ISteamHTTP`; `HTTPRequestHandle`; `STEAMHTTP_INTERFACE_VERSION "STEAMHTTP_INTERFACE_VERSION002"`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-game web requests through Steam runtime, including offline-cache behavior.
- **Risks:** Request lifecycle leaks if `ReleaseHTTPRequest` missed; streaming APIs require exact offset/size handling.
- **Study notes:** Context value (`SetHTTPRequestContextValue`) is key for correlating concurrent async requests.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteammasterserverupdater.h`
- **Purpose:** Deprecated stub.
- **Important symbols/configuration:** Hard `#error "This file isn't used any more"`.
- **Dependencies:** None active.
- **Integration role:** Explicit compile-time guard against legacy include paths.
- **Risks:** Any transitive include of this header breaks build immediately.
- **Study notes:** Indicates master server updater APIs moved elsewhere (`isteamgameserver.h`/wrapper flow).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteammatchmaking.h`
- **Purpose:** Lobby APIs and server-list query APIs plus callback interfaces for large async server browsing.
- **Important symbols/configuration:** `ISteamMatchmaking`, `ISteamMatchmakingServers`; enums `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`; interface versions `SteamMatchMaking009` and `SteamMatchMakingServers002`; many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** Core multiplayer discovery path for both lobby-based and server-browser-based titles.
- **Risks:** Callback object lifetime requirements are strict (must cancel queries before destruction); filters are per-request and reset each list call.
- **Study notes:** Distinguish Steam callback system callbacks from bespoke server-list response interface callbacks.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamnetworking.h`
- **Purpose:** Legacy P2P/sessionless packet APIs plus older socket-style networking abstraction.
- **Important symbols/configuration:** `ISteamNetworking`; `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`; socket handles/states; `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer messaging and NAT traversal/relay fallback for client networking.
- **Risks:** API itself marks socket-style half as older/deprecated trajectory; packet size and reliability semantics can cause silent drops/stalls if misused.
- **Study notes:** Channel-based multiplexing on top of one P2P session is a key performance/architecture detail.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific contract between game engine and Steam overlay renderer.
- **Important symbols/configuration:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; color macros `STEAM_COLOR_*`; `EOverlayGradientDirection`.
- **Dependencies:** `cell/pad.h` and PS3 platform types (`DWORD`, `CellPadData`).
- **Integration role:** Game must supply texture draw/update primitives so Steam overlay can render in-console title.
- **Risks:** Texture lifetime constraints are strict (“must not evict” after upload); input handling handoff errors can break controls.
- **Study notes:** Entire file is platform-gated context; irrelevant on non-PS3 builds.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamremotestorage.h`
- **Purpose:** Steam Cloud file I/O plus Workshop/UGC publishing, subscription, voting, enumeration.
- **Important symbols/configuration:** `ISteamRemoteStorage`; `k_unMaxCloudFileSize`; many UGC/published-file handle typedefs and enums; `STEAMREMOTESTORAGE_INTERFACE_VERSION010`; extensive callback set.
- **Dependencies:** `isteamclient.h`, shared Steam IDs/results/types.
- **Integration role:** Persistence layer for save data and content ecosystem integration.
- **Risks:** Very broad surface with mixed sync and async ops; filename case normalization can surprise callers; platform-specific sync flow differs on PS3/server.
- **Study notes:** Keep clear separation between basic cloud file APIs and Workshop publishing lifecycle APIs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamscreenshots.h`
- **Purpose:** Add/trigger/tag screenshots via Steam screenshot library and overlay hooks.
- **Important symbols/configuration:** `ISteamScreenshots`; `ScreenshotHandle`; limits (`k_nScreenshotMaxTaggedUsers`, `k_ScreenshotThumbWidth`); `STEAMSCREENSHOTS_INTERFACE_VERSION001`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`, `CSteamID`, `EResult`.
- **Integration role:** Integrates capture UX with overlay and metadata tagging.
- **Risks:** Hooked mode shifts responsibility to game; thumbnail constraints and file format expectations can cause rejected entries.
- **Study notes:** Handle validity is process-lifetime scoped, not persistent storage identity.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamuser.h`
- **Purpose:** Per-user identity/session/auth, voice capture/compression, tickets, and connection state.
- **Important symbols/configuration:** `ISteamUser`; `CallbackMsg_t`; `STEAMUSER_INTERFACE_VERSION "SteamUser016"`; key callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `EncryptedAppTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h`, auth/voice enums and shared IDs.
- **Integration role:** Core client identity/auth endpoint used by gameplay networking and entitlement checks.
- **Risks:** Auth flows require strict lifecycle pairing (`Begin/EndAuthSession`, ticket cancelation); voice API demands frequent polling to avoid dropped data.
- **Study notes:** Contains both modern auth-ticket flow and older connection handshake APIs; callers must choose coherent path.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamuserstats.h`
- **Purpose:** Stats, achievements, friend stats, leaderboards, and global aggregated metrics.
- **Important symbols/configuration:** `ISteamUserStats`; leaderboard handle types and enums; `STEAMUSERSTATS_INTERFACE_VERSION011`; callback structs for stats/leaderboard/global flows.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t`).
- **Integration role:** Progression/competition data plane for client UI and backend sync.
- **Risks:** Many async call-result APIs; callback ID collision appears in-file (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`) and is noteworthy for compatibility concerns.
- **Study notes:** Distinguish local-user stats path (`RequestCurrentStats`) from per-friend async fetch path.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/isteamutils.h`
- **Purpose:** Cross-cutting utility APIs: timing, region, images, overlay status, async call inspection, file signature check, Big Picture text input.
- **Important symbols/configuration:** `ISteamUtils`; `ESteamAPICallFailure`; `ECheckFileSignature`; `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`; utility callbacks (`SteamAPICallCompleted_t`, `SteamShutdown_t`, etc.).
- **Dependencies:** `isteamclient.h`; shared callback infrastructure.
- **Integration role:** Support layer used by many subsystems for diagnostics and UI/system integration.
- **Risks:** Some methods are frame-loop dependent (`RunFrame`, overlay present needs); platform-specific paths complicate portability.
- **Study notes:** `GetAPICallResult` correctness depends on matching expected callback type exactly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/matchmakingtypes.h`
- **Purpose:** Shared data types/constants for server browser and matchmaking filters.
- **Important symbols/configuration:** max string constants for server fields; `MatchMakingKeyValuePair_t`; `EMatchMakingServerResponse`; `servernetadr_t`; `gameserveritem_t`.
- **Dependencies:** C stdlib headers; optional `NETADR_H`; `CSteamID`.
- **Integration role:** Data model used by `ISteamMatchmakingServers` query APIs and responses.
- **Risks:** Uses static rotating buffers in `servernetadr_t::ToString` (not thread-safe); fixed-size C strings require careful truncation handling.
- **Study notes:** Filter “key” is actually opcode semantic, not simple dictionary key.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/steam_api.h`
- **Purpose:** Main client-side exported API surface, init/shutdown, interface accessors, callback helpers/templates.
- **Important symbols/configuration:** `SteamAPI_Init/Shutdown/RunCallbacks`; global accessors `SteamUser()`, etc.; callback machinery `CCallbackBase`, `CCallback`, `CCallResult`; `VERSION_SAFE_STEAM_API_INTERFACES` branch with `CSteamAPIContext`.
- **Dependencies:** Includes most interface headers and platform/export macros.
- **Integration role:** Primary integration header apps include; bridges DLL ABI and user callback dispatch.
- **Risks:** ABI-sensitive templates/macros and callback registration lifecycle errors can cause hard-to-debug crashes.
- **Study notes:** Version-safe context path explicitly fetches each interface by version string and fails fast on mismatch.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_122/steam_gameserver.h`
- **Purpose:** Game-server-side bootstrap and wrappers around server interfaces and callbacks.
- **Important symbols/configuration:** `EServerMode`; `SteamGameServer_Init*`, `SteamGameServer_RunCallbacks`, accessors (`SteamGameServer()`, etc.); `STEAM_GAMESERVER_CALLBACK`; version-safe `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- **Integration role:** Server counterpart to `steam_api.h`, including distinct callback domain (`bGameServer=true`).
- **Risks:** Initialization arguments and mode selection govern auth/security behavior; context init has a likely typo bug (`m_pSteamHTTP` check mistakenly tests `m_pSteamGameServerStats`).
- **Study notes:** Understand distinction between client and game-server callback registration paths when debugging mixed binaries.

