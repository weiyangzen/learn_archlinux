# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteammasterserverupdater.h

Source group: `group-018005-ba73db75e1bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamapps.h`
- **Purpose:** Client-side app ownership/runtime metadata (`ISteamApps`), mainly subscription/DLC/language checks.
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION004"`; callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** Relies on `AppId_t`, `uint32`, and callback base ranges from `isteamclient.h`/shared types.
- **Integration role:** Accessed via `ISteamClient::GetISteamApps` or `SteamApps()`, used by game startup/feature gating/UI for DLC.
- **Risks:** Many APIs are entitlement-sensitive and async state-sensitive (ownership vs installed state can diverge); pointer-returned strings are transient.
- **Study notes:** Track DLC flow across `BIsDlcInstalled` + `DlcInstalled_t`; verify interface version matching in wrappers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamappticket.h`
- **Purpose:** Minimal interface to extract app ownership ticket data for stronger ownership/identity checks.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** Includes `steamtypes.h`; uses raw buffer + offsets (`piAppId`, `piSteamId`, `piSignature`).
- **Integration role:** Likely consumed by DRM/validation layers rather than regular gameplay code.
- **Risks:** Raw buffer/index contract is brittle across versions; caller must size buffers and interpret offsets correctly.
- **Study notes:** Compare with encrypted app ticket helpers in `steamencryptedappticket.h` to map trust model differences.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamclient.h`
- **Purpose:** Root factory/session interface for creating pipes/users and fetching all Steam subsystem interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`; `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient010"`; callback base enums (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward-declared subsystem interfaces.
- **Integration role:** Underpins `SteamAPI_Init` path and versioned interface retrieval across modules.
- **Risks:** Lifetime/order errors (pipe/user release), wrong `pchVersion` strings causing null interfaces, callback ID coupling.
- **Study notes:** This header is the callback namespace authority; all callback structs in other headers depend on these base ranges.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamfriends.h`
- **Purpose:** Friends graph, persona state, overlays, clan/member queries, rich presence, invites/coplay.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EUserRestriction`; `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends009"`; many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `AppId_t`, `SteamAPICall_t`.
- **Integration role:** Social UX backbone and invite/join plumbing for lobby/server transitions.
- **Risks:** Heavy async behavior (persona/avatar not immediately available), transient string pointers, callback ordering assumptions.
- **Study notes:** Separate immediate getters from request/response APIs (`RequestUserInformation`, `RequestClanOfficerList`) when tracing bugs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamgamecoordinator.h`
- **Purpose:** Thin message queue API to app-specific Game Coordinator backend.
- **Important symbols/config:** `EGCResults`; `ISteamGameCoordinator`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Used by titles with custom GC protocols (inventory/match/state services).
- **Risks:** Manual framing/buffer sizing; queue-head retention on undersized receive can stall consumers.
- **Study notes:** Treat `unMsgType` protocol as external contract; map message IDs elsewhere in codebase.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamgameserver.h`
- **Purpose:** Dedicated server authentication, listing/status updates, server reputation/group checks, newer auth session APIs.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer010"`; server flags (`k_unServerFlag*`); callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`; shared enums from `steamclientpublic.h` (deny/auth/license/result types).
- **Integration role:** Core server runtime API; pairs with `steam_gameserver.h` wrappers and master server updater.
- **Risks:** Mixing legacy and new auth flows is explicitly discouraged; incorrect connect/disconnect bookkeeping causes auth/listing inconsistencies.
- **Study notes:** Trace user lifecycle: `SendUserConnectAndAuthenticate` → approval/deny callbacks → `SendUserDisconnect`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamgameserverstats.h`
- **Purpose:** Server-authoritative mutation/storage of player stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`; result and ID types from shared headers.
- **Integration role:** Complements `ISteamGameServer` for official server stat writes.
- **Risks:** Writes only allowed for configured “official” servers/IP ranges; `k_EResultInvalidParam` requires re-sync logic.
- **Study notes:** Compare method set with `ISteamUserStats` to understand client vs server ownership boundaries.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamgamestats.h`
- **Purpose:** Session/row telemetry-style game statistics API (separate from achievements/stats).
- **Important symbols/config:** `ISteamGameStats`; `STEAMGAMESTATS_INTERFACE_VERSION001`; account type enum `EGameStatsAccountType`; callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Structured session + row attribute logging interface.
- **Risks:** High-cardinality attributes/rows could explode backend/event volume; typoed API (`AddRowAtributeString`) is fixed ABI.
- **Study notes:** Model is “open session → add attrs/rows → commit/end”; useful for backend analytics migration mapping.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamhttp.h`
- **Purpose:** Async HTTP client wrapper with request handles and completion callback.
- **Important symbols/config:** `HTTPRequestHandle`; `ISteamHTTP`; `STEAMHTTP_INTERFACE_VERSION001`; `HTTPRequestCompleted_t` with success + HTTP status.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Game-side web calls inside Steam runtime, including offline cache behavior notes.
- **Risks:** Resource leaks if `ReleaseHTTPRequest` omitted; body/header buffer-size choreography required; comments conflict on http/https support wording.
- **Study notes:** Flow is create→configure→send→callback→read headers/body→release; track `m_ulContextValue` for correlation.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteammasterserverupdater.h`
- **Purpose:** Publish and maintain dedicated server presence in master server listings.
- **Important symbols/config:** `ISteamMasterServerUpdater`; `STEAMMASTERSERVERUPDATER_INTERFACE_VERSION "SteamMasterServerUpdater001"`; `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Server-browser discoverability path; especially important for Source-style GameSocketShare UDP multiplexing.
- **Risks:** Incorrect packet forwarding in GameSocketShare mode breaks listing/heartbeats; stale keyvalues can mislead filters.
- **Study notes:** Pair with `ISteamMatchmakingServers` query side and `SetBasicServerData`/`SetKeyValue` semantics.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteammatchmaking.h`
- **Purpose:** Favorites/history server storage plus full lobby APIs; also includes server-list query interfaces/callback contracts.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`; enums `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`; interface versions `"SteamMatchMaking008"`/`"SteamMatchMakingServers002"`; extensive lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Primary multiplayer discovery/join surface (lobby metadata, invites, chat, server lists, direct ping/rules/player queries).
- **Risks:** Callback-object lifetime hazards are called out explicitly (must cancel/release queries before destruction); many async state transitions.
- **Study notes:** Distinguish two planes: lobby backend (`ISteamMatchmaking`) vs server browser transport/query (`ISteamMatchmakingServers`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamnetworking.h`
- **Purpose:** P2P messaging/session management and legacy socket-style networking APIs.
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, `ESNetSocketState`, `ISteamNetworking`, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer/client connectivity under Steam NAT traversal/relay; also older socket compatibility layer.
- **Risks:** MTU-size constraints and channel handling; forgetting accept/close lifecycle leaks state; legacy socket API marked for eventual removal.
- **Study notes:** Prefer top “session-less” APIs per comments; relay policy and callback diagnostics are key debugging hooks.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only overlay render host contract between game engine and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; gradient enum; ARGB extraction macros.
- **Dependencies:** `cell/pad.h`; PS3 platform build guards.
- **Integration role:** Game supplies texture/render/input hooks so Steam overlay can draw and consume controller input.
- **Risks:** Texture lifetime contract is strict (“must not evict” uploaded textures); input handling must gate game controls while overlay active.
- **Study notes:** Not relevant for non-PS3 builds; still important for understanding `_PS3` branches across SDK.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs and UGC handle download/read/share interfaces.
- **Important symbols/config:** `UGCHandle_t`, `EResolveConflict`, `ERemoteStoragePlatform`, `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION004`; sync/share/download callbacks.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Save/config cloud persistence + user-shared file handles consumed by other systems (e.g., leaderboards UGC attach).
- **Risks:** Case-insensitive filename normalization can surprise cross-platform code; transient filename pointers in callbacks; conflict handling needed.
- **Study notes:** Distinguish `FileWrite` cache behavior from server persistence (`FilePersisted`, sync callbacks).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamuser.h`
- **Purpose:** Per-user session identity, connection state, auth tickets, voice capture, encrypted app ticket request flow.
- **Important symbols/config:** `ISteamUser`; `STEAMUSER_INTERFACE_VERSION "SteamUser016"`; callback structs (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `EncryptedAppTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h`; shared auth/license/result enums from `steamclientpublic.h`.
- **Integration role:** Central user-auth API for clients; feeds server auth, DLC/license checks, invites, voice, and app tickets.
- **Risks:** Auth ticket lifecycle misuse (`GetAuthSessionTicket`/`CancelAuthTicket`), voice read cadence requirements, async ticket completion assumptions.
- **Study notes:** Compare `InitiateGameConnection` legacy handshake vs `BeginAuthSession` path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamuserstats.h`
- **Purpose:** Client stats/achievements and leaderboard APIs (including global stats/achievement percentages).
- **Important symbols/config:** `ISteamUserStats`; leaderboard handle types; enums for request/sort/display/upload modes; `STEAMUSERSTATS_INTERFACE_VERSION010`; many callbacks (`UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t` linkage).
- **Integration role:** Core progression/leaderboard backend interface for client runtime.
- **Risks:** Async-heavy sequence dependencies; one callback ID collision risk is visible (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12` in this header).
- **Study notes:** Track “request then read” pattern strictly; note 100-user cap on `DownloadLeaderboardEntriesForUsers`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/isteamutils.h`
- **Purpose:** Utility/environment APIs (time, country, images, overlay state, async call inspection, IPC metrics).
- **Important symbols/config:** `ISteamUtils`; `ESteamAPICallFailure`; `ECheckFileSignature`; `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`; callbacks (`IPCountry_t`, `SteamAPICallCompleted_t`, etc.).
- **Dependencies:** `isteamclient.h`; callback failure semantics connect to broader async API usage.
- **Integration role:** Cross-cutting support interface used by many subsystems for diagnostics and overlay coordination.
- **Risks:** Misinterpreting `GetServerRealTime` timezone note; over-reliance on polling vs callback model; platform-conditional methods.
- **Study notes:** Pair `IsAPICallCompleted`/`GetAPICallResult` semantics with `CCallResult` helper in `steam_api.h`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser data structs and helpers.
- **Important symbols/config:** `MatchMakingKeyValuePair_t`; `EMatchMakingServerResponse`; `servernetadr_t`; `gameserveritem_t`.
- **Dependencies:** `<stdio.h>`, `<string.h>`; optional `NETADR_H` integration; uses `CSteamID`.
- **Integration role:** Data model for `ISteamMatchmakingServers` responses and filters.
- **Risks:** Uses fixed-size C strings and `strncpy`; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe/reentrant).
- **Study notes:** Useful locus for understanding query-vs-connection-port distinctions and server identity formatting.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/steam_api.h`
- **Purpose:** Primary public client wrapper: init/shutdown, global interface accessors, callback registration, callback helper templates.
- **Important symbols/config:** `S_API` export macro; `SteamAPI_Init/Shutdown/RunCallbacks`; global getters (`SteamUser()`, etc.); `CCallbackBase`, `CCallResult`, `CCallback`; optional `VERSION_SAFE_STEAM_API_INTERFACES` with `CSteamAPIContext`.
- **Dependencies:** Aggregates most interface headers; platform-specific export/PS3 handling.
- **Integration role:** Entry point most games integrate against; abstracts direct `ISteamClient` handling.
- **Risks:** Callback registration lifetime bugs are common; ABI-sensitive no-virtual-destructor patterns intentionally used.
- **Study notes:** Version-safe mode inlines interface-version binding into each consumer module to reduce mismatches.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/steam_gameserver.h`
- **Purpose:** Public game-server wrapper around server-side Steam APIs.
- **Important symbols/config:** `EServerMode`; `SteamGameServer_Init*`, `SteamGameServer_RunCallbacks`; getters (`SteamGameServer()`, `SteamMasterServerUpdater()`, etc.); `STEAM_GAMESERVER_CALLBACK` macro; optional `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- **Integration role:** Mirrors client wrapper pattern for dedicated server binaries.
- **Risks:** Init parameter confusion (`usPort`/`usGamePort`/query port/GameSocketShare); version-safe and non-version-safe modes diverge.
- **Study notes:** Pair with `isteamgameserver.h` lifecycle; callback dispatch uses game-server flag path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/steamclientpublic.h`
- **Purpose:** Core public type system/enums shared across interfaces (results, auth, account/universe, chat, IDs, `CSteamID`, `CGameID`).
- **Important symbols/config:** `EResult`, auth enums (`EBeginAuthSessionResult`, `EAuthSessionResponse`), `EAccountType`, `EChatEntryType`, `CSteamID`, `CGameID`, `ENotificationPosition`.
- **Dependencies:** `steamtypes.h`; optional feature-guarded conversions/utilities.
- **Integration role:** Fundamental ABI/contracts used by nearly all other headers.
- **Risks:** Bitfield layout and endian assumptions; many values persisted/protocol-stable (“do not renumber” class of enums).
- **Study notes:** Understanding `CSteamID` validity/type/instance semantics is critical for debugging identity-related issues.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/steamencryptedappticket.h`
- **Purpose:** C-style helpers for decrypting and inspecting encrypted app tickets from `ISteamUser`.
- **Important symbols/config:** `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`; decrypt/validate/accessor functions (`SteamEncryptedAppTicket_BDecryptTicket`, `_GetTicketSteamID`, etc.).
- **Dependencies:** `steam_api.h` for types (`AppId_t`, `CSteamID`, `RTime32`).
- **Integration role:** Server/backend or trusted component can validate ticket contents without full Steam client interface usage.
- **Risks:** Key management is external and security-critical; incorrect buffer sizes can invalidate processing.
- **Study notes:** Complements `RequestEncryptedAppTicket`/`GetEncryptedAppTicket` flow in `ISteamUser`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/steamhttpenums.h`
- **Purpose:** Shared HTTP method and status-code enums.
- **Important symbols/config:** `EHTTPMethod` (GET/HEAD/POST exposed), `EHTTPStatusCode` (standard HTTP codes).
- **Dependencies:** None beyond basic guards.
- **Integration role:** Type layer for `ISteamHTTP` request/response APIs.
- **Risks:** Limited method support at this SDK version; callers must not assume full REST verb coverage.
- **Study notes:** Status enum maps directly to RFC categories; useful for response handling normalization.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/steamps3params.h`
- **Purpose:** PS3-specific initialization and memory configuration structs for Steam runtime.
- **Important symbols/config:** `SteamPS3Params_t` path/NP fields and subsystem init flags; `SteamPS3Memory_t` allocator hooks; multiple max constants.
- **Dependencies:** `uint32` etc. from global type context.
- **Integration role:** Required parameter payload when loading/initializing PS3 Steam API.
- **Risks:** Large fixed buffers and platform API coupling; incorrect allocator contract can destabilize runtime.
- **Study notes:** Only relevant under `_PS3`; explains many PS3 branches elsewhere in SDK headers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_114/steamtypes.h`
- **Purpose:** Primitive type aliases, platform detection macros, and base Steam identifier typedefs/constants.
- **Important symbols/config:** `uint*`/`int*` aliases; `POSIX`, `X64BITS`, `VALVE_BIG_ENDIAN`; `AppId_t`, `DepotId_t`, `SteamAPICall_t`, `RTime32`, `k_uAPICallInvalid`.
- **Dependencies:** None; this is the foundation header.
- **Integration role:** Base ABI type layer consumed by all higher-level SDK headers.
- **Risks:** Compile-time platform macro assumptions; duplicated `uint8` typedef guarded but easy to conflict in mixed codebases.
- **Study notes:** Start here when reconciling type-size/ABI mismatches across compilers/platforms.

