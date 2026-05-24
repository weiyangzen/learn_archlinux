# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteammasterserverupdater.h

Source group: `group-018002-d0121480a527`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamapps.h`
- **Purpose:** Client-facing app entitlement surface (subscription status, language, DLC ownership/install state, free-weekend status).
- **Key symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION004"`, callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** Uses `AppId_t`, `uint32`, and callback base IDs defined in `isteamclient.h`/`steamtypes.h`.
- **Integration role:** Consumed via `ISteamClient::GetISteamApps(...)` / `SteamApps()` to gate game features and DLC behavior.
- **Risks:** Entitlement checks are runtime/async-adjacent; treating DLC checks as static can desync UX from actual install/ownership state.
- **Study notes:** Trace where DLC callbacks are pumped (`SteamAPI_RunCallbacks`) and how `GetEarliestPurchaseUnixTime` is used for licensing logic.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamappticket.h`
- **Purpose:** Minimal private interface for extracting ownership ticket data for stronger DRM/ownership checks.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData(...)`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** Includes `steamtypes.h`; works with raw buffer offsets (`piAppId`, `piSteamId`, `piSignature`).
- **Integration role:** Lower-level ticket parser bridge for modules that validate signed ticket fields.
- **Risks:** Caller must manage buffer size/offset validity; misuse can cause incorrect parsing or security bugs.
- **Study notes:** Confirm expected ticket binary layout per interface version before consuming offsets.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamclient.h`
- **Purpose:** Core factory/connection interface to Steam client (pipes, users, and all major subsystem interfaces).
- **Key symbols/config:** `ISteamClient`, `HSteamPipe`, `HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient010"`, callback base enums (`k_iSteam*Callbacks` ranges).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward-declares all subsystem interfaces.
- **Integration role:** Root dependency for acquiring interface pointers by version string; central callback ID namespace source.
- **Risks:** Version-string mismatch returns null interfaces; lifecycle mistakes (`CreateSteamPipe`/`ReleaseUser`/`BReleaseSteamPipe`) can leak or break callback routing.
- **Study notes:** Map which modules call `GetISteamGenericInterface` vs typed getters; audit shutdown path via `BShutdownIfAllPipesClosed`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamfriends.h`
- **Purpose:** Friends/social graph, persona state, clan data, overlays, avatars, and related callbacks.
- **Key symbols/config:** `ISteamFriends`, enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends008"`.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `CGameID`, callback ID base from `isteamclient.h`.
- **Integration role:** Social presence and invite/lobby UX backbone; overlay control entrypoints.
- **Risks:** Many fields arrive asynchronously; assuming immediate availability of persona/avatar data causes stale or empty UI.
- **Study notes:** Follow callbacks (`PersonaStateChange_t`, `GameLobbyJoinRequested_t`, `AvatarImageLoaded_t`) and cache invalidation strategy.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamgamecoordinator.h`
- **Purpose:** App-specific message queue API to Steam Game Coordinator backend.
- **Key symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin transport layer for typed GC messages (send/poll/retrieve).
- **Risks:** Buffer sizing and queue handling errors (`k_EGCResultBufferTooSmall`) can stall processing if head message is never drained.
- **Study notes:** Verify message type framing conventions (`unMsgType`) used by callers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamgameserver.h`
- **Purpose:** Server-side auth, player validation, server listing metadata, VAC/reputation/group checks.
- **Key symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer010"`, server flags (`k_unServerFlag*`), many GS callbacks.
- **Dependencies:** `isteamclient.h`; relies on types/enums from `steamclientpublic.h` (`EDenyReason`, `EUserHasLicenseForAppResult`, auth enums).
- **Integration role:** Authoritative gameplay server integration point for identity and listing.
- **Risks:** Mixing old/new auth flows is explicitly warned against; incomplete session cleanup (`SendUserDisconnect`, `EndAuthSession`) can leave ghost state.
- **Study notes:** Audit connect/auth handshake sequence and callback-based approve/deny paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of player stats and achievements.
- **Key symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h` and shared stat/result types.
- **Integration role:** Dedicated-server pipeline for controlled stat mutation and persistence.
- **Risks:** Writes only valid for approved server ranges/stats; invalid uploads require re-sync logic after `k_EResultInvalidParam`.
- **Study notes:** Confirm retry/reconciliation behavior after rejected stat stores.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamgamestats.h`
- **Purpose:** Session/row-based gameplay telemetry API (session lifecycle + typed attributes).
- **Key symbols/config:** `ISteamGameStats`, `STEAMGAMESTATS_INTERFACE_VERSION "SteamGameStats001"`, `EGameStatsAccountType`, callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Structured analytics/event logging channel distinct from user stats.
- **Risks:** API exposes many manual commit steps (`AddNewRow`/`CommitRow`/`CommitOutstandingRows`); missed commits drop telemetry.
- **Study notes:** Track where session IDs are persisted and how reason codes are standardized.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteammasterserverupdater.h`
- **Purpose:** Master-server heartbeat/query update interface for dedicated servers.
- **Key symbols/config:** `ISteamMasterServerUpdater`, `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, `STEAMMASTERSERVERUPDATER_INTERFACE_VERSION "SteamMasterServerUpdater001"`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Publishes server availability, metadata/rules, and supports GameSocketShare packet multiplexing.
- **Risks:** In GameSocketShare mode, caller must correctly forward `0xFFFFFFFF` packets and drain outgoing packets each frame.
- **Study notes:** Verify firewall/port expectations and heartbeat interval tuning.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteammatchmaking.h`
- **Purpose:** Lobby APIs and server-browser query APIs/callback interfaces.
- **Key symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, enums for lobby type/comparison/distance/chat state; interface versions `SteamMatchMaking008` and `SteamMatchMakingServers002`; many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery/join flow hub (favorites, lobby metadata, invite flow, direct server queries).
- **Risks:** Async-heavy APIs require strict callback-object lifetime management; comments explicitly warn of crashes if queries aren’t canceled before object destruction.
- **Study notes:** Review query handle lifecycle (`ReleaseRequest`, `CancelQuery`, `CancelServerQuery`) and lobby metadata consistency rules.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamnetworking.h`
- **Purpose:** P2P packet transport plus legacy socket-style networking.
- **Key symbols/config:** `ISteamNetworking`, enums `EP2PSessionError`, `EP2PSend`, `ESNetSocketState`, `ESNetSocketConnectionType`; `P2PSessionState_t`; `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking004"`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer/client-server connectivity layer with NAT traversal/relay support.
- **Risks:** First-packet behavior differs by send mode; ignoring session requests/failures leads to silent message loss.
- **Study notes:** Prefer newer session-less P2P methods in this header; legacy socket API is marked for eventual removal.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamremotestorage.h`
- **Purpose:** Steam Cloud file API plus shared UGC handle upload/download/read.
- **Key symbols/config:** `ISteamRemoteStorage`, `UGCHandle_t`, `EResolveConflict`, `ERemoteStoragePlatform`, `STEAMREMOTESTORAGE_INTERFACE_VERSION004`, sync/share/download callbacks.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Save/config cloud sync and leaderboard/UGC attachment pipeline.
- **Risks:** Filenames are case-insensitive and normalized to lowercase; incorrect assumptions can cause collisions.
- **Study notes:** Validate cloud enablement checks (`IsCloudEnabledForAccount/App`) before read/write flows.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamuser.h`
- **Purpose:** Local user identity/session, game auth handshake, voice capture, auth tickets, encrypted app tickets.
- **Key symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION "SteamUser014"`, `CallbackMsg_t`, major user connectivity/auth callbacks.
- **Dependencies:** `isteamclient.h`; extensive enum/type usage from `steamclientpublic.h`.
- **Integration role:** Entry point for client auth and identity; coordinates with game server auth APIs.
- **Risks:** Auth/ticket lifecycle is stateful (`GetAuthSessionTicket`/`BeginAuthSession`/`EndAuthSession`/`CancelAuthTicket`); leaks or reuse errors can trigger invalid-session responses.
- **Study notes:** Map old `InitiateGameConnection` flow vs newer auth session flow in actual caller code.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamuserstats.h`
- **Purpose:** Client stats, achievements, friend stats, leaderboards, and player count query.
- **Key symbols/config:** `ISteamUserStats`, leaderboard handle types, sort/display/upload enums, `LeaderboardEntry_t`, interface version `"STEAMUSERSTATS_INTERFACE_VERSION009"`, rich callback set.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t` attachments).
- **Integration role:** Persistence and competitive ranking subsystem.
- **Risks:** Data is async and often snapshot-based; misuse of temporary leaderboard-entry handles after iteration can cause invalid access.
- **Study notes:** Check how callers coordinate `CCallResult` objects for find/download/upload callbacks.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/isteamutils.h`
- **Purpose:** Process-independent utility API (time, country, images, battery, async call status, overlay control, signature check).
- **Key symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, `ECheckFileSignature`, `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`, utility callbacks.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Shared support surface used across many subsystems for call completion and diagnostics.
- **Risks:** `GetAPICallResult` requires correct expected callback ID/type; mismatch yields `k_ESteamAPICallFailureMismatchedCallback`.
- **Study notes:** Compare `RunFrame`/`GetIPCCallCount` usage here vs same methods on `ISteamClient`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/matchmakingtypes.h`
- **Purpose:** Shared matchmaking data models and lightweight helpers.
- **Key symbols/config:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C stdlib headers plus `CSteamID`/Steam types (implicitly from surrounding include graph).
- **Integration role:** Common payload types for server list filters/responses and browser display.
- **Risks:** Uses `strncpy` without explicit null-termination guards when source is oversized.
- **Study notes:** `servernetadr_t::ToString` uses rotating static buffers (not thread-safe); safe only for immediate use patterns.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/steam_api.h`
- **Purpose:** Public C export layer for Steam client-side initialization, interface getters, callback registration, and helper templates.
- **Key symbols/config:** `S_API` export macro matrix, `SteamAPI_Init/Shutdown/RunCallbacks`, `SteamUser()/SteamFriends()/...`, `CCallbackBase`, `CCallResult`, `CCallback`, optional `VERSION_SAFE_STEAM_API_INTERFACES`.
- **Dependencies:** Includes all major client interface headers.
- **Integration role:** Main integration header for game code; abstracts steamclient DLL linkage and callback dispatch.
- **Risks:** Callback/callresult object lifetime and registration correctness are critical; non-virtual-destructor comments indicate ABI constraints.
- **Study notes:** Study `CSteamAPIContext::Init()` version binding sequence for failure points.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/steam_gameserver.h`
- **Purpose:** Public C export layer for dedicated server initialization and game-server interface access.
- **Key symbols/config:** `EServerMode`, `SteamGameServer_Init*`, `SteamGameServer_RunCallbacks`, getters for GS interfaces, `STEAM_GAMESERVER_CALLBACK` macro, optional `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- **Integration role:** Server-side equivalent of `steam_api.h`; binds to `ISteamClient` game-server handles.
- **Risks:** Query-port/GameSocketShare mode must align with updater behavior; mismatched init params can break listing/auth.
- **Study notes:** Inspect how `g_pSteamClientGameServer` is set and whether safe-interface mode is enabled.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/steamclientpublic.h`
- **Purpose:** Fundamental public type system and enums for Steamworks client protocol-facing APIs.
- **Key symbols/config:** `EResult`, auth enums, `EUniverse`, `EAccountType`, `EChatEntryType`, `EChatRoomEnterResponse`, `CSteamID`, `CGameID`, various constants and callback-related typedefs.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Core ABI contract used by almost every interface header.
- **Risks:** Bitfield-based ID structs and platform endianness branches are ABI-sensitive; accidental implicit conversions to `CSteamID` are explicitly guarded.
- **Study notes:** `CSteamID::IsValid()` and `CGameID::IsValid()` logic define many downstream validity assumptions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/steamencryptedappticket.h`
- **Purpose:** Utility C API for decrypting and inspecting encrypted app tickets.
- **Key symbols/config:** `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`, functions `SteamEncryptedAppTicket_BDecryptTicket`, `..._BIsTicketForApp`, ownership/VAC/issue-time extractors.
- **Dependencies:** Includes `steam_api.h` for types (`AppId_t`, `CSteamID`, `RTime32`).
- **Integration role:** Post-processing companion to `ISteamUser::RequestEncryptedAppTicket` / `GetEncryptedAppTicket`.
- **Risks:** Caller-owned buffers and key length must be exact; API is raw-pointer-heavy.
- **Study notes:** Verify key management and decrypted buffer lifetime in any integration.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/steamps3params_internal.h`
- **Purpose:** Internal-only extension payload for PS3 init reserved pointer.
- **Key symbols/config:** `SteamPS3ParamsInternal_t` (`m_nVersion`, `m_eUniverse`, `m_pchCMForce`), `STEAM_PS3_PARAMS_INTERNAL_VERSION 1`.
- **Dependencies:** Uses `EUniverse` type from broader Steam headers.
- **Integration role:** Valve-internal PS3 bootstrap tuning hook, not typical public integration path.
- **Risks:** Internal contract/version mismatch risk if consumed externally.
- **Study notes:** Treat as opaque unless explicitly targeting legacy PS3-specific builds.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_112/steamtypes.h`
- **Purpose:** Base primitive typedefs and globally shared Steam scalar IDs/constants.
- **Key symbols/config:** platform-sized integer typedefs, `AppId_t`, `DepotId_t`, `SteamAPICall_t`, `GID_t`, `RTime32`, invalid constants, POSIX/GCC detection macros.
- **Dependencies:** None beyond compiler/platform macros.
- **Integration role:** Lowest-level type foundation for entire SDK header graph.
- **Risks:** Cross-platform size assumptions and macro-controlled branches (`X64BITS`, `VALVE_BIG_ENDIAN`) directly affect ABI compatibility.
- **Study notes:** Confirm target platform macro set matches expected ABI in build system.

