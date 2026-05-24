# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteammasterserverupdater.h

Source group: `group-017997-346c1c1e8580`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamapps.h`
- **Purpose:** Minimal app-ownership/content interface for client runtime checks (subscription, region/violence mode, DLC install state, language).
- **Important symbols/config:** `ISteamApps`; `BIsSubscribedApp(AppId_t)`; `BIsDlcInstalled(AppId_t)`; `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION003"`; callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** `AppId_t` and callback base constant `k_iSteamAppsCallbacks` from core client headers.
- **Integration role:** Used by game code to gate features/content and react to post-install DLC entitlement changes.
- **Risks:** Entitlement checks are split between ownership and install status; wrong assumption can unlock UI for uninstalled DLC. Interface-version mismatch can null interface pointers.
- **Study notes:** Track distinction: base-subscription vs per-app subscription vs DLC installed.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamclient.h`
- **Purpose:** Central factory/connection manager for all Steam interfaces via user/pipe handles.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`; methods `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, `GetISteam*`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient009"`; callback-ID namespace constants (`k_iSteamUserCallbacks`, `k_iSteamFriendsCallbacks`, etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward declarations for all major interfaces.
- **Integration role:** Root of dynamic interface retrieval; every subsystem depends on this object and exact version strings.
- **Risks:** Lifetime bugs around pipe/user release; wrong `pchVersion` returns invalid pointers; callback ID collisions avoided only if constants remain stable.
- **Study notes:** Treat this as ABI boundary contract; interface acquisition path is key for debugging init failures.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamfriends.h`
- **Purpose:** Social graph + persona + overlay + clan/lobby member visibility APIs.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EAvatarSize`, `FriendGameInfo_t`, `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends005"`; callbacks `PersonaStateChange_t`, `GameOverlayActivated_t`, join-request structs.
- **Dependencies:** Includes `isteamclient.h`, `steamclientpublic.h` for `CSteamID`, callback bases, chat entry enums.
- **Integration role:** Feeds UI presence/avatars and handles overlay/game-invite flows.
- **Risks:** Returned `const char*` buffers are non-owning/transient; persona data is asynchronous and may be unavailable initially; source-membership visibility rules can surprise consumers.
- **Study notes:** Separate “known user” constraints from friend-list-only assumptions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamgameserver.h`
- **Purpose:** Dedicated-server auth, listing metadata, VAC/security state, and reputation/group checks.
- **Important symbols/config:** `ISteamGameServer`; `SendUserConnectAndAuthenticate`; `BSetServerType`/`UpdateServerStatus`; `GetServerReputation`; `UserHasLicenseForApp`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer010"`; server flags (`k_unServerFlag*`); callbacks `GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`.
- **Dependencies:** `isteamclient.h` for core types/callback bases.
- **Integration role:** Server-side equivalent of user auth path; drives server browser presence and enforcement behavior.
- **Risks:** Auth flow is multi-step and async (approve/deny arrives later); private/LAN flags alter enforcement and visibility; policy callback base (`k_iSteamUserCallbacks + 15`) differs from most GS callbacks.
- **Study notes:** Map exact auth handshake between client ticket generation and server validation callbacks.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of player stats/achievements for official servers.
- **Important symbols/config:** `ISteamGameServerStats`; `RequestUserStats`, `SetUserStat`, `StoreUserStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h` for `SteamAPICall_t`, `CSteamID`, `EResult`.
- **Integration role:** Lets trusted game servers synchronize player progression without client-only ownership.
- **Risks:** Writes are accepted only for Steamworks-authorized server IP ranges; stale/constraint violations return `k_EResultInvalidParam`.
- **Study notes:** Distinguish server-stats callback namespace from user-stats namespace (`GSStatsUnloaded_t` uses user-stats base + 8).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamgamestats.h`
- **Purpose:** Session/event telemetry API (session lifecycle + table-row attributes).
- **Important symbols/config:** `ISteamGameStats`; session APIs `GetNewSession`, `EndSession`; typed attribute setters; row APIs `AddNewRow`, `CommitRow`; `STEAMGAMESTATS_INTERFACE_VERSION "SteamGameStats001"`; callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** `isteamclient.h`; `RTime32`, `EResult`.
- **Integration role:** Structured gameplay analytics channel separate from user achievement/stats.
- **Risks:** Session/row IDs must be tracked correctly; misspelling method `AddRowAtributeString` is ABI-significant and must not be “fixed” in compatible wrappers.
- **Study notes:** Compare with `ISteamUserStats` to avoid mixing telemetry vs progression semantics.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteammasterserverupdater.h`
- **Purpose:** Server->master-server advertisement, heartbeat, and query rule management.
- **Important symbols/config:** `ISteamMasterServerUpdater`; `SetActive`, `SetHeartbeatInterval`, `SetBasicServerData`, `SetKeyValue`, `NotifyShutdown`, `ForceHeartbeat`; `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`; version `"SteamMasterServerUpdater001"`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Backbone for discoverability in internet server browsers and GameSocketShare multiplexing.
- **Risks:** GameSocketShare mode requires strict packet forwarding order (`HandleIncomingPacket` then drain `GetNextOutgoingPacket`); misconfig causes invisible/broken listings.
- **Study notes:** Keep host-order IP/port requirement in mind when integrating networking stack.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteammatchmaking.h`
- **Purpose:** Client matchmaking: favorites/history, lobby lifecycle, lobby metadata/chat, and server-list query APIs.
- **Important symbols/config:** `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`; `ISteamMatchmaking` + `ISteamMatchmakingServers`; response callback interfaces (`ISteamMatchmakingServerListResponse`, etc.); interface versions `"SteamMatchMaking008"` and `"SteamMatchMakingServers002"`; many lobby callbacks (`LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyCreated_t`...).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** High-level multiplayer discovery and party/lobby orchestration, plus lower-level server browser queries.
- **Risks:** Heavy async/callback lifecycle; failing to `CancelQuery`/`CancelServerQuery` before callback target destruction can crash; request filters reset per `RequestLobbyList`.
- **Study notes:** Treat lobby operations as eventual-consistency; many fields arrive via callbacks after join/create.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P transport and socket-like APIs (sessionless packet and listen/connect models).
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`; socket handles/types (`SNetSocket_t`, `SNetListenSocket_t`), `ESNetSocketState`; interface version `"SteamNetworking003"`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Enables NAT traversal/relay-mediated communication and older socket abstraction.
- **Risks:** MTU constraints and reliability modes can cause drops/stalls; `AcceptP2PSessionWithUser` gate is required for inbound peers; API itself marks listen/connect model as older/deprecated direction.
- **Study notes:** Prefer newer packet path in this header when reading historical code choices.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamremotestorage.h`
- **Purpose:** Cloud-save style remote file read/write + quota enumeration.
- **Important symbols/config:** `ISteamRemoteStorage`; `FileWrite`, `FileRead`, `GetFileCount`, `GetFileNameAndSize`, `GetQuota`; version `"STEAMREMOTESTORAGE_INTERFACE_VERSION002"`; filename normalization is case-insensitive and lowercased.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Persistence layer for per-user game data mirrored/cached by Steam.
- **Risks:** Case-insensitive normalization can collide files unexpectedly on case-sensitive filesystems; no explicit async in this old interface may hide sync latency assumptions.
- **Study notes:** Audit existing game code for filename canonicalization assumptions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamuser.h`
- **Purpose:** Logged-in user identity, auth ticket lifecycle, voice capture/decompression, and client connection status.
- **Important symbols/config:** `ISteamUser`; auth methods `GetAuthSessionTicket`, `BeginAuthSession`, `EndAuthSession`, `CancelAuthTicket`; server connect token flow (`InitiateGameConnection`/`TerminateGameConnection`); voice APIs; version `"SteamUser013"`; callback structs for Steam connectivity and auth responses.
- **Dependencies:** `isteamclient.h`; many enums/types from `steamclientpublic.h`.
- **Integration role:** Security-critical client-side identity/auth root used by game servers and peer auth.
- **Risks:** Ticket lifecycle misuse can cause duplicate/invalid session responses; voice buffers are frame-sensitive and dropped if not consumed.
- **Study notes:** Follow exact auth sequencing between this interface and `ISteamGameServer`.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamuserstats.h`
- **Purpose:** Player stats, achievements, and leaderboard management (local + friend/user fetch).
- **Important symbols/config:** stat/leaderboard limits (`k_cchStatNameMax`, `k_cchLeaderboardNameMax`, `k_cLeaderboardDetailsMax`); `ISteamUserStats`; async leaderboard calls (`FindOrCreateLeaderboard`, `DownloadLeaderboardEntries`, `UploadLeaderboardScore`); interface version `"STEAMUSERSTATS_INTERFACE_VERSION007"`; callback/result structs.
- **Dependencies:** `isteamclient.h` plus core Steam types.
- **Integration role:** Main progression/ranking API exposed to game logic and UI.
- **Risks:** Must call `RequestCurrentStats` before local stat use; downloaded leaderboard-entry handles are temporary; incorrect callback/result wiring leads to silent data flow failures.
- **Study notes:** Distinguish callback-based events vs call-result (`SteamAPICall_t`) completions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/isteamutils.h`
- **Purpose:** Cross-cutting utility API: timing, geo, images, app id, overlay, async-call inspection, IPC metrics.
- **Important symbols/config:** `ESteamAPICallFailure`; `ISteamUtils`; `GetAPICallResult` triad (`IsAPICallCompleted`, failure reason, result retrieval); overlay controls (`IsOverlayEnabled`, `BOverlayNeedsPresent`); interface version `"SteamUtils005"`.
- **Dependencies:** `isteamclient.h`; warning hook typedef shared with client header.
- **Integration role:** Diagnostics and helper service used by most subsystems.
- **Risks:** Mis-typed callback ID in `GetAPICallResult` triggers mismatched-callback failure; server real time is PST-based Unix seconds (historical wording may confuse timezone assumptions).
- **Study notes:** Useful for debugging callback stalls and overlay event-loop issues.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/matchmakingtypes.h`
- **Purpose:** Shared value types for matchmaking/server-browser queries and server metadata.
- **Important symbols/config:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`; inline helpers for IP/port formatting and ordering.
- **Dependencies:** C stdlib headers; optionally `netadr_t` when `NETADR_H` is present; relies on `CSteamID` type presence.
- **Integration role:** Data contract between `ISteamMatchmakingServers` queries and consumer UI/browser code.
- **Risks:** `strncpy` may omit null termination on exact-length input; `ToString` uses static rotating buffers (not thread-safe, overwrite-prone).
- **Study notes:** Address string helpers are convenient but unsafe for long-lived/multi-thread consumption.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/steam_api.h`
- **Purpose:** Public client-side entrypoint/wrapper around `steamclient` loading, init/shutdown, interface accessors, callback registration templates.
- **Important symbols/config:** `S_API` export macro; `SteamAPI_Init/Shutdown/RunCallbacks`; global accessors (`SteamUser()`, `SteamFriends()`, etc.); callback framework (`CCallbackBase`, `CCallResult`, `CCallback`, macros); optional `VERSION_SAFE_STEAM_API_INTERFACES` and `CSteamAPIContext`.
- **Dependencies:** Includes most `isteam*` headers; depends on interface version constants.
- **Integration role:** Primary integration surface games compile against; mediates ABI boundaries and callback dispatch.
- **Risks:** Template callback objects must outlive registrations; missing `RunCallbacks` starves async flows; version-safe and non-version-safe modes must not be mixed incorrectly.
- **Study notes:** Critical to understand registration/unregistration semantics for crash-free teardown.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/steam_gameserver.h`
- **Purpose:** Server-side parallel to `steam_api.h` for game-server initialization, interface access, and callback dispatch.
- **Important symbols/config:** `EServerMode`; `SteamGameServer_Init` params including query/game/spectator ports; accessors (`SteamGameServer()`, `SteamMasterServerUpdater()`, etc.); `STEAM_GAMESERVER_CALLBACK` macro; optional `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- **Integration role:** Single include for dedicated-server binaries to bootstrap Steam server APIs.
- **Risks:** Wrong `EServerMode`/port setup affects auth, VAC, and listing; GameSocketShare requires matching updater behavior in runtime loop.
- **Study notes:** Context init shows exact interface-version negotiation for server processes.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/steamclientpublic.h`
- **Purpose:** Core public protocol/types header: result enums, auth enums, account/universe types, `CSteamID`, `CGameID`, chat enums, notification positions.
- **Important symbols/config:** `EResult`, `EVoiceResult`, `EAuthSessionResponse`, `EUserHasLicenseForAppResult`, `EUniverse`, `EAccountType`; `CSteamID` bitfield layout and validators; `CGameID` 64-bit encoding; constants for special SteamIDs.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Foundational semantic layer all high-level interfaces rely on.
- **Risks:** Bitfield/packing assumptions (`#pragma pack(push,1)`) are ABI-sensitive; implicit constructor misuse prevented deliberately; special IDs/universes are easy to misuse in validation logic.
- **Study notes:** Master this file first when tracing identity/auth/account bugs.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_108/steamtypes.h`
- **Purpose:** Portable primitive typedefs and base Steam scalar IDs/handles.
- **Important symbols/config:** fixed-width aliases (`int32`, `uint64`, etc.), platform `POSIX`/`X64BITS` handling, fundamental IDs (`AppId_t`, `DepotId_t`, `PackageId_t`, `SteamAPICall_t`, `RTime32`), invalid constants.
- **Dependencies:** None beyond compiler/platform macros.
- **Integration role:** Lowest-level type bedrock for every SDK header in this group.
- **Risks:** Cross-platform type-size assumptions are central; changing these typedefs breaks ABI and serialized protocol compatibility.
- **Study notes:** Treat as immutable compatibility layer; validate target compiler macro paths when porting.

