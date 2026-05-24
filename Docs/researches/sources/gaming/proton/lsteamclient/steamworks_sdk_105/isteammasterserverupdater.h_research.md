# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteammasterserverupdater.h

Source group: `group-017994-d4e8abdf42c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteamapps.h`
- **Purpose:** Minimal app-ownership/runtime state interface (subscription, DLC installed, language, VAC/cybercafe/low-violence flags).
- **Important symbols/config:** `ISteamApps`; `BIsSubscribedApp(AppId_t)`; `BIsDlcInstalled(AppId_t)`; interface string `STEAMAPPS_INTERFACE_VERSION003`; callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** Uses `AppId_t` and callback base values from core Steam headers (`steamtypes.h`/`isteamclient.h` chain).
- **Integration role:** Queried by client code to gate features/content and react to DLC installation events.
- **Risks:** Ownership vs installed-state confusion for DLC; interface-version mismatch breaks vtable binding; callback handling required for dynamic DLC install.
- **Study notes:** Track all `AppId_t` checks in call-sites; verify code paths that assume language strings persist (returned `char*` ownership is API-managed).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteamclient.h`
- **Purpose:** Root factory/connection interface to Steam client IPC, user handles, and per-domain interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`; `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`; `GetISteam*` family; `RunFrame`, `GetIPCCallCount`; `STEAMCLIENT_INTERFACE_VERSION` = `"SteamClient008"`; callback base enums (`k_iSteam*Callbacks`).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all major interfaces.
- **Integration role:** Central entry point for acquiring interface pointers with explicit version strings; callback ID namespace root.
- **Risks:** Handle lifecycle errors (`ReleaseUser`/`BReleaseSteamPipe`) can invalidate interfaces; wrong `pchVersion` yields null/wrong ABI; duplicated `RunFrame` usage with `SteamAPI_RunCallbacks` can create confusing callback timing.
- **Study notes:** Map every module’s requested interface version; verify callback ID uniqueness assumptions across headers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteamfriends.h`
- **Purpose:** Friends graph, persona state, clan/source membership, and overlay activation API.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EAvatarSize`; `FriendGameInfo_t`; `ISteamFriends`; interface `"SteamFriends005"`; callbacks `PersonaStateChange_t`, `GameOverlayActivated_t`, `GameServerChangeRequested_t`, `GameLobbyJoinRequested_t`.
- **Dependencies:** Includes `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `AppId_t`, callback base constants.
- **Integration role:** Supplies social presence and invite/overlay integration used by lobbies, server joins, and UI.
- **Risks:** Returned `const char*` pointers are transient; async persona population can make early reads stale/empty; incorrect friend-flag combinations can hide users unexpectedly.
- **Study notes:** Audit overlay activation calls and persona-change callback handling for race/order assumptions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteamgameserver.h`
- **Purpose:** Dedicated/listen server-side auth, status publishing, player tracking, and license checks.
- **Important symbols/config:** `ISteamGameServer`; auth flow `SendUserConnectAndAuthenticate` + `GSClientApprove_t/GSClientDeny_t`; `BSetServerType`, `UpdateServerStatus`; `UserHasLicenseForApp`; interface `"SteamGameServer009"`; server flags `k_unServerFlag*`.
- **Dependencies:** Includes `isteamclient.h`; uses enums/types from `steamclientpublic.h` (`EDenyReason`, `EResult`, `EUserHasLicenseForAppResult`, `CSteamID`).
- **Integration role:** Game server registration and anti-cheat/auth policy hinge; bridges client auth tickets to server acceptance.
- **Risks:** Authentication is asynchronous; accepting users before approve callback is unsafe; private/LAN flag misuse impacts auth enforcement/listing; stale status updates affect matchmaking visibility.
- **Study notes:** Document exact expected callback sequence and timeout/failure handling in server loop.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteammasterserverupdater.h`
- **Purpose:** Master-server advertisement/update channel for server browser visibility.
- **Important symbols/config:** `ISteamMasterServerUpdater`; `SetActive`, heartbeat tuning, GameSocketShare (`HandleIncomingPacket`/`GetNextOutgoingPacket`), key-values, `NotifyShutdown`; interface `"SteamMasterServerUpdater001"`; `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- **Dependencies:** Includes `isteamclient.h`; uses Steam primitive types.
- **Integration role:** Publishes server metadata and query/rules info consumed by matchmaking/server browsers.
- **Risks:** In GameSocketShare mode, missed packet forwarding breaks listings; stale key-values if not cleared/updated; missing `NotifyShutdown` can leave ghost listings.
- **Study notes:** Trace packet pump responsibilities per frame and shutdown path correctness.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteammatchmaking.h`
- **Purpose:** Client matchmaking: favorites/history servers, lobbies, lobby metadata/chat, and server-list query interfaces/callback contracts.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, callback interfaces (`ISteamMatchmaking*Response`), enums `ELobbyType`, `ELobbyComparison`, `EChatMemberStateChange`; interface strings `"SteamMatchMaking007"` and `"SteamMatchMakingServers001"`; many callback structs (`LobbyEnter_t`, `LobbyDataUpdate_t`, etc.).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core social session orchestration and server discovery; ties into friends/persona and master-server data.
- **Risks:** Heavy async surface with object-lifetime hazards (must cancel queries before destroying handlers); lobby filters reset each request; mixed callback + call-result paths can be mishandled.
- **Study notes:** Build a matrix of each async API to callback/call-result pair and required cancellation behavior.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/session transport and older socket-like API.
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`; socket handles `SNetSocket_t`/`SNetListenSocket_t`; `ESNetSocketState`, `ESNetSocketConnectionType`; interface `"SteamNetworking003"`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; uses `CSteamID`.
- **Integration role:** Peer communications for gameplay and lobby-linked data exchange; also supports direct IP/UDP style semantics.
- **Risks:** Packet size constraints/truncation; unreliable-first-packet drop behavior; resource leaks if sessions/sockets not closed; deprecated socket layer may diverge from newer networking stacks.
- **Study notes:** Verify send mode selection per traffic class and check session acceptance/teardown paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteamremotestorage.h`
- **Purpose:** Basic Steam Cloud-like remote file storage (read/write/list/quota).
- **Important symbols/config:** `ISteamRemoteStorage`; `FileWrite`, `FileRead`, `GetFileCount`, `GetFileNameAndSize`, `GetQuota`; interface `"STEAMREMOTESTORAGE_INTERFACE_VERSION002"`; filenames normalized to lowercase.
- **Dependencies:** Includes `isteamclient.h`; relies on Steam fundamental types.
- **Integration role:** Save/config synchronization layer between local cache and remote backend.
- **Risks:** Case-insensitive canonicalization can collide filenames; simple API lacks conflict/version resolution surface in this header; caller-managed buffers can under-read/truncate.
- **Study notes:** Inspect call-sites for filename casing assumptions and robust quota/error handling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteamuser.h`
- **Purpose:** Local user identity/session state, game-server auth handshake, voice, and auth tickets.
- **Important symbols/config:** `ISteamUser`; `BLoggedOn`, `GetSteamID`; `InitiateGameConnection`/`TerminateGameConnection`; `GetAuthSessionTicket`, `BeginAuthSession`, `EndAuthSession`, `CancelAuthTicket`; interface `"SteamUser012"`; callbacks `SteamServersConnected_t`, `SteamServersDisconnected_t`, `IPCFailure_t`, `ValidateAuthTicketResponse_t`.
- **Dependencies:** Includes `isteamclient.h`; uses many enums from `steamclientpublic.h` (`EVoiceResult`, `EBeginAuthSessionResult`, etc.).
- **Integration role:** Security-critical auth bridge between client and game server; source of user identity and connectivity state.
- **Risks:** Ticket/session lifecycle misuse can cause false denies or replay exposure; connectivity callbacks indicate transient backend loss that gameplay must tolerate; voice buffer sizing/state errors common.
- **Study notes:** Model full auth state machine and enforce paired start/stop semantics in client code.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteamuserstats.h`
- **Purpose:** Stats, achievements, and leaderboard API (local + friends + global).
- **Important symbols/config:** `ISteamUserStats`; stat getters/setters; achievement APIs; leaderboard handles (`SteamLeaderboard_t`, `SteamLeaderboardEntries_t`); async methods `FindOrCreateLeaderboard`, `DownloadLeaderboardEntries`, `UploadLeaderboardScore`; interface `"STEAMUSERSTATS_INTERFACE_VERSION006"`; callbacks `UserStatsReceived_t`, `Leaderboard*`.
- **Dependencies:** Includes `isteamclient.h`; uses `CSteamID`, `SteamAPICall_t`, `EResult`.
- **Integration role:** Progression and social ranking backend integration.
- **Risks:** Async result handling and entry-handle lifetime (`GetDownloadedLeaderboardEntry` data freed after use); mixed int/float stat name collisions; achievement progress does not unlock automatically.
- **Study notes:** Catalog every async call with expected callback and error path; verify stat type consistency by key.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/isteamutils.h`
- **Purpose:** User-independent utility surface: timing, universe/country, image decode, async call polling, overlay status.
- **Important symbols/config:** `ISteamUtils`; `GetServerRealTime`, `GetImageRGBA`, `IsAPICallCompleted/GetAPICallResult`, `SetOverlayNotificationPosition`, `IsOverlayEnabled`; `ESteamAPICallFailure`; interface `"SteamUtils004"`; callbacks `IPCountry_t`, `LowBatteryPower_t`, `SteamAPICallCompleted_t`, `SteamShutdown_t`.
- **Dependencies:** Includes `isteamclient.h`; shares warning hook typedef/signature.
- **Integration role:** Cross-cutting support for callback pumps, diagnostics (`GetIPCCallCount`), and UI overlay integration.
- **Risks:** Misusing polling APIs with wrong callback type yields failure; duplicate frame-pump patterns can complicate callback ordering; image buffer sizing must be exact.
- **Study notes:** Prefer one centralized callback/runframe strategy and consistent async-result retrieval pattern.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/matchmakingtypes.h`
- **Purpose:** Shared matchmaking structs/types for server list and addressing.
- **Important symbols/config:** `MatchMakingKeyValuePair_t` (256-byte key/value each); `EMatchMakingServerResponse`; `EMatchMakingType`; `servernetadr_t`; `gameserveritem_t`.
- **Dependencies:** C headers `<stdio.h>`, `<string.h>`; conditional `NETADR_H`; uses `CSteamID` (from included dependency chain in consumers).
- **Integration role:** Data model used by `ISteamMatchmakingServers` APIs and callbacks.
- **Risks:** `strncpy` may leave non-null-terminated strings if input too long; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe, pointer invalidation risk); host-byte-order assumptions can cause IP/port confusion.
- **Study notes:** Validate caller-side string length discipline and avoid long-lived storage of `ToString()` return pointers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/steam_api.h`
- **Purpose:** Main client-side C API exports plus callback helper templates (`CCallback`, `CCallResult`) and optional version-safe context.
- **Important symbols/config:** `SteamAPI_Init/Shutdown/RunCallbacks`; global accessors `SteamUser()`, `SteamFriends()`, etc.; export macro `S_API`; callback registration functions; `STEAM_CALLBACK` macros; `CSteamAPIContext` under `VERSION_SAFE_STEAM_API_INTERFACES`.
- **Dependencies:** Includes all primary `ISteam*` headers.
- **Integration role:** Standard integration layer most apps use instead of raw `ISteamClient` plumbing.
- **Risks:** Callback object lifetime bugs (must outlive registrations); call-result cancellation/unregister correctness critical; ABI/version mismatch if not using safe context in mixed-module builds.
- **Study notes:** Trace project’s callback ownership patterns; check if `VERSION_SAFE_STEAM_API_INTERFACES` is used consistently across modules.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/steam_gameserver.h`
- **Purpose:** Game-server bootstrap/wrappers around server-side Steam interfaces and callback utilities.
- **Important symbols/config:** `SteamGameServer_Init`/`Shutdown`/`RunCallbacks`; accessors `SteamGameServer()`, `SteamMasterServerUpdater()` etc.; `EServerMode`; `STEAM_GAMESERVER_CALLBACK`; `CSteamGameServerAPIContext` in version-safe mode.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- **Integration role:** Entry point for dedicated server binaries; binds server/user/pipe handles and per-server interfaces.
- **Risks:** Misconfigured ports/mode can break auth or listing; version-safe and non-safe paths must not be mixed inconsistently; global `g_pSteamClientGameServer` dependence in safe context.
- **Study notes:** Verify init parameters against deployment mode (LAN/private/secure) and ensure callback pumping occurs regularly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/steamclientpublic.h`
- **Purpose:** Core shared protocol/public data definitions: result codes, auth enums, IDs, `CSteamID`, `CGameID`, chat/account metadata.
- **Important symbols/config:** `EResult`, `EVoiceResult`, `EAuthSessionResponse`, `EAccountType`, `EUniverse`, `EChatEntryType`; packed `CSteamID` bit layout; `CGameID` type tagging; constants like `k_uAppIdInvalid`, `QUERY_PORT_*`.
- **Dependencies:** Includes `steamtypes.h`; optional behavior behind feature macros (`STEAM`, `CHECKSUM_CRC_H`, etc.).
- **Integration role:** Foundational ABI/types used by nearly every interface in this SDK.
- **Risks:** Bitfield/packing assumptions are ABI-sensitive; account-type/universe validation must be respected; hidden constructors prevent accidental 32-bit conversion (compile-time friction if code is careless).
- **Study notes:** Treat as canonical type semantics; review any serialization/interchange code for strict 64-bit ID handling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_105/steamtypes.h`
- **Purpose:** Cross-platform primitive type definitions and common Steam typedefs/constants.
- **Important symbols/config:** fixed-width aliases (`int32`, `uint64`, etc.), pointer-sized `intp/uintp`; platform detection (`POSIX`, `X64BITS`); identifiers `AppId_t`, `DepotId_t`, `PackageId_t`, `SteamAPICall_t`.
- **Dependencies:** Minimal; self-contained with compiler/platform conditionals.
- **Integration role:** Base layer that all other headers depend on for ABI-stable primitive types.
- **Risks:** Platform/compiler assumptions (older GCC checks, POSIX macro behavior) can conflict with modern build setups; duplicate `uint8` typedef guarded only partially.
- **Study notes:** Confirm compile environment macros and ensure no conflicting typedefs in surrounding codebase.

