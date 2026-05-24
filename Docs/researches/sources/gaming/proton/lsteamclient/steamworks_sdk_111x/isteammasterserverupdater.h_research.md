# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteammasterserverupdater.h

Source group: `group-018001-0044199430e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamapps.h`
- **Purpose:** App-ownership/runtime entitlement surface for client apps (subscription state, DLC, language, free-weekend status).
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION004`; callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** Uses `AppId_t`, `uint32`, and callback base IDs from `isteamclient.h`/`steamtypes.h`.
- **Integration role:** Consumed after Steam client init to gate features/content by license and install state.
- **Risks:** Pointer-returning language APIs are non-owning; free-weekend logic can be misused; DLC availability is async-sensitive.
- **Study notes:** Track interface version pinning and callback ID ranges when matching binary compatibility.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamappticket.h`
- **Purpose:** Minimal private interface to fetch ownership ticket bytes + offsets into signed ticket payload.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` primitives (`uint32`, `AppId_t`).
- **Integration role:** DRM/ownership verification path needing stronger provenance than simple entitlement calls.
- **Risks:** Caller manages buffer sizing and offset interpretation; interface-version assumptions encode field sizes.
- **Study notes:** Verify how consumers parse `piAppId/piSteamId/piSignature` offsets and validate bounds.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamclient.h`
- **Purpose:** Root factory/handle manager for obtaining all Steam subsystem interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`; `ISteamClient` methods (`CreateSteamPipe`, `GetISteam*`); `STEAMCLIENT_INTERFACE_VERSION "SteamClient010"`; callback base enum ranges (100..2100).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward declarations for all major interfaces.
- **Integration role:** Core bootstrap behind `SteamAPI_Init`; also supports multi-DLL/version-safe retrieval patterns.
- **Risks:** Handle lifecycle errors (`ReleaseUser`/`BReleaseSteamPipe`) can break callback routing; wrong version strings return null interfaces.
- **Study notes:** Callback namespace constants here are global coordination points used across all headers.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamfriends.h`
- **Purpose:** Friends graph, persona state, clans, overlays, avatars, and lobby-related user presence.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends008"`; callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h` for `CSteamID`, callback IDs, chat types.
- **Integration role:** Social UI + presence plumbing for matchmaking/lobbies and overlay-driven flows.
- **Risks:** Many returned `const char*` are transient; persona/avatars arrive asynchronously; callback-driven state must be debounced.
- **Study notes:** Overlay APIs use string command keys; treat as protocol constants for compatibility.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamgamecoordinator.h`
- **Purpose:** Message queue API for app-specific Game Coordinator communication.
- **Important symbols/config:** `EGCResults`; `ISteamGameCoordinator` (`SendMessage`, `IsMessageAvailable`, `RetrieveMessage`); `STEAMGAMECOORDINATOR_INTERFACE_VERSION`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin transport to game backend coordinator with callback nudges (`GCMessageAvailable_t`, `GCMessageFailed_t`).
- **Risks:** Buffer-too-small semantics keep message queued; caller must implement robust polling/drain logic.
- **Study notes:** Message type (`unMsgType`) is app protocol contract external to this header.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamgameserver.h`
- **Purpose:** Dedicated/hosted server identity, auth, listing, reputation, and client validation APIs.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer010"`; server flags (`k_unServerFlag*`); auth methods (`GetAuthSessionTicket`, `BeginAuthSession`); callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h` plus enums/types from `steamclientpublic.h`.
- **Integration role:** Server-side counterpart to `ISteamUser` client auth; ties into master listing and VAC/secure posture.
- **Risks:** Old/new auth systems explicitly must not be mixed; async approve/deny callbacks are authoritative, not immediate return values.
- **Study notes:** `BSetServerType` comment flags API design debt; initialization mostly expected through `SteamGameServer_Init`.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of player stats/achievements.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h` for callback IDs and shared types.
- **Integration role:** Lets official servers update eligible stats, then persist via `StoreUserStats`.
- **Risks:** Stat writes are permission-gated to configured official server ranges; invalid uploads require reconciliation.
- **Study notes:** Distinct callback base use (`k_iSteamGameServerStatsCallbacks` vs one unloaded callback under user-stats base) is easy to mis-handle.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamgamestats.h`
- **Purpose:** Session/row telemetry API for gameplay analytics-style event tables.
- **Important symbols/config:** `ISteamGameStats`; `STEAMGAMESTATS_INTERFACE_VERSION`; `EGameStatsAccountType`; callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** `isteamclient.h` and shared primitive/result types.
- **Integration role:** Structured pipeline: create session, add attributes/rows, commit, close.
- **Risks:** Manual commit semantics can leak/lose rows if lifecycle paths are incomplete.
- **Study notes:** Typo in method name `AddRowAtributeString` is ABI-significant; do not “fix” in compatibility layers.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteammasterserverupdater.h`
- **Purpose:** Server browser publication/update channel, including GameSocketShare mode.
- **Important symbols/config:** `ISteamMasterServerUpdater`; `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`; `STEAMMASTERSERVERUPDATER_INTERFACE_VERSION`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Dedicated server advertises metadata/heartbeats and handles master UDP traffic.
- **Risks:** GameSocketShare requires correct packet routing (`0xFFFFFFFF` path); stale key-values can misrepresent server.
- **Study notes:** `SetBasicServerData` and `SetKeyValue` define discoverability fields consumed by server browser queries.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteammatchmaking.h`
- **Purpose:** Lobbies, favorites/history, server-list callback interfaces, and direct server queries.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`, `HServerListRequest`, `HServerQuery`; interface versions `"SteamMatchMaking008"` / `"SteamMatchMakingServers002"`; many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Primary multiplayer discovery/orchestration layer bridging social graph and server browser.
- **Risks:** Heavy async/callback lifecycle; callback object destruction without canceling queries can crash (explicitly documented).
- **Study notes:** Filter APIs reset per `RequestLobbyList`; ordering of near-value filters affects ranking.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P transport + older listen/connect socket model.
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, `SNetSocket_t`, `SNetListenSocket_t`, `ESNetSocketState`; `ISteamNetworking`; `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking004"`; callbacks for session requests/failures/socket status.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer comms and NAT traversal used by client/server contexts in this SDK generation.
- **Risks:** Mixed reliability semantics and MTU limits can cause stalls/drops; older socket APIs marked for eventual removal.
- **Study notes:** Virtual ports multiplex over one underlying P2P path; good for subsystem separation.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs + UGC share/download handles.
- **Important symbols/config:** `UGCHandle_t`, `EResolveConflict`, `ERemoteStoragePlatform`; `ISteamRemoteStorage`; `STEAMREMOTESTORAGE_INTERFACE_VERSION003`; sync/share/download callbacks.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Save/config sync and content sharing integration with user account/app scope.
- **Risks:** Filenames auto-lowercased (case-insensitivity surprises); callback file-name pointers are not indefinitely valid.
- **Study notes:** Distinguish `FileForget` vs `FileDelete`; cloud enablement is both account-level and app-level.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamuser.h`
- **Purpose:** Per-user identity, connection status, game auth handshake, voice, tickets, and app-ticket operations.
- **Important symbols/config:** `CallbackMsg_t`; `ISteamUser`; `STEAMUSER_INTERFACE_VERSION "SteamUser014"`; callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `EncryptedAppTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared enums/types from `steamclientpublic.h`.
- **Integration role:** Core client-side account/auth entrypoint used by gameplay and security flows.
- **Risks:** Auth lifecycle must pair start/end/cancel correctly; voice buffers are time-sensitive and unread data is dropped.
- **Study notes:** Contains PS3-only logon variants behind `_PS3` macros.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamuserstats.h`
- **Purpose:** Player stats, achievements, and leaderboard APIs (local + friends).
- **Important symbols/config:** limits (`k_cchStatNameMax`, `k_cLeaderboardDetailsMax`), leaderboard handle types, `ISteamUserStats`; `STEAMUSERSTATS_INTERFACE_VERSION008`; callbacks for stats and leaderboard operations.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (UGC attachment).
- **Integration role:** Progression/competition subsystem and async backend synchronization.
- **Risks:** Need `RequestCurrentStats`/`RequestUserStats` before reads; leaderboard entry handles are temporary and invalid after consumption.
- **Study notes:** `GetAchievementAndUnlockTime` has historical caveat (pre-Dec-2009 unlock timestamps can be zero).

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/isteamutils.h`
- **Purpose:** User-independent utility API: time/country/image extraction, async call polling, overlay state, file signature check.
- **Important symbols/config:** `ESteamAPICallFailure`, `ISteamUtils`, `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`, callbacks (`SteamAPICallCompleted_t`, `SteamShutdown_t`, `CheckFileSignature_t`).
- **Dependencies:** `isteamclient.h`; redefines warning hook typedef used elsewhere.
- **Integration role:** Cross-cutting support functions used by most client integrations and callback pump logic.
- **Risks:** Redundant `RunFrame/GetIPCCallCount` can be misused with global callback loop; signature check availability depends on partner-site setup.
- **Study notes:** `GetServerRealTime` documented as PST unix-seconds; consumers should treat as server epoch time, not local wall clock.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/matchmakingtypes.h`
- **Purpose:** Shared data types for server browser/matchmaking requests and server descriptors.
- **Important symbols/config:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C stdlib (`stdio.h`, `string.h`), optional `NETADR_H`, and Steam types (`CSteamID`, fixed ints).
- **Integration role:** Value objects passed through `ISteamMatchmakingServers` callbacks/APIs.
- **Risks:** `strncpy` may leave non-null-terminated buffers when source is long; static rotating buffer in `ToString` is not thread-safe.
- **Study notes:** `gameserveritem_t::GetName()` falls back to connection address if no server name set.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/steam_api.h`
- **Purpose:** Public client-side loader/bootstrap API and callback helper templates (`CCallback`, `CCallResult`).
- **Important symbols/config:** `S_API` export macro matrix; `SteamAPI_Init/Shutdown/RunCallbacks`; interface accessors (`SteamUser()`, etc.); callback registration functions; optional `VERSION_SAFE_STEAM_API_INTERFACES` context class.
- **Dependencies:** Most interface headers (`isteam*`) and platform/compiler macros.
- **Integration role:** Main entrypoint games include to consume Steamworks APIs.
- **Risks:** Callback object lifetime/registration discipline is critical; template callbacks assume ABI-stable callback struct sizes/IDs.
- **Study notes:** Version-safe mode forces interface retrieval through `CSteamAPIContext::Init()` with pinned version strings.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/steam_gameserver.h`
- **Purpose:** Public game-server bootstrap wrappers around server-side interfaces.
- **Important symbols/config:** `EServerMode`, `SteamGameServer_Init*`, `SteamGameServer_RunCallbacks`, accessor functions, `STEAM_GAMESERVER_CALLBACK` macro, optional `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- **Integration role:** Dedicated server integration layer paralleling `steam_api.h` for clients.
- **Risks:** Mode/port setup errors impact auth/listing/VAC behavior; GameSocketShare requires explicit packet forwarding.
- **Study notes:** Uses separate global `g_pSteamClientGameServer` in version-safe context initialization.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/steamclientpublic.h`
- **Purpose:** Core shared ABI/types/enums for client-server protocol-facing API layer.
- **Important symbols/config:** Massive enum set (`EResult`, auth/session enums, account/universe enums, chat enums), `CSteamID`, `CGameID`, overlay notification positions, constants/masks.
- **Dependencies:** `steamtypes.h`; optional compile-time integrations (`CHECKSUM_CRC_H`, `INCLUDED_STEAM_COMMON_STEAMCOMMON_H`).
- **Integration role:** Foundational contract depended on by nearly all other headers.
- **Risks:** Bitfield layout and packing are ABI-sensitive across compilers/endianness; hidden constructors prevent accidental 32-bit-to-SteamID misuse.
- **Study notes:** `CSteamID::IsValid()` rules encode semantic invariants (individual instance=1, clan instance=0).

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/steamencryptedappticket.h`
- **Purpose:** C-style helper functions to decrypt/inspect encrypted app tickets from `ISteamUser`.
- **Important symbols/config:** `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`; `SteamEncryptedAppTicket_BDecryptTicket` and inspection helpers (`GetTicketSteamID`, `BUserOwnsAppInTicket`, etc.).
- **Dependencies:** `steam_api.h` for `S_API`, `AppId_t`, `CSteamID`, `RTime32`.
- **Integration role:** Consumer-side verification/parsing path after ticket retrieval.
- **Risks:** Cryptographic key length/management is caller responsibility; decrypted buffer validity must be checked before accessor calls.
- **Study notes:** Header has no include guard in snippet; likely intended as lightweight utility include in controlled contexts.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/steamps3params_internal.h`
- **Purpose:** Internal-only extension struct for reserved PS3 params.
- **Important symbols/config:** `SteamPS3ParamsInternal_t` (`m_nVersion`, `m_eUniverse`, `m_pchCMForce`), `STEAM_PS3_PARAMS_INTERNAL_VERSION`.
- **Dependencies:** Uses `EUniverse` type (expected via prior includes).
- **Integration role:** Valve-internal override channel for PS3 connection manager behavior.
- **Risks:** Not a public stable API; missing explicit include of defining enum means include-order dependence.
- **Study notes:** `m_pchCMForce` string format (`IP:port;...`) is protocol-like and fragile.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_111x/steamtypes.h`
- **Purpose:** Portable primitive typedefs and baseline Steam scalar/ID handle definitions.
- **Important symbols/config:** integer typedefs by platform, `AppId_t`, `DepotId_t`, `PackageId_t`, `RTime32`, `SteamAPICall_t`, invalid constants.
- **Dependencies:** Compiler/platform macros (`_WIN32`, `__GNUC__`, `_WIN64`, `_PS3`).
- **Integration role:** Lowest-level dependency used by almost every Steamworks header in this set.
- **Risks:** Compile-target macro differences affect type widths/ABI; duplicate `uint8` typedef guards are legacy-sensitive.
- **Study notes:** `POSIX` auto-definition for GCC paths and endian macro setup are key portability pivots.

