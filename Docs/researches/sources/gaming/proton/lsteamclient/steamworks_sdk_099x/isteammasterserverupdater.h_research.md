# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteammasterserverupdater.h

Source group: `group-017985-4eb6b3b9262f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteamapps.h`
- Purpose: Minimal app-metadata interface (`ISteamApps`) with `GetAppData(AppId_t, key, outBuf, max)` and a callback (`AppDataChanged_t`) for async cache updates.
- Important symbols/configuration: `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION001"`; callback id uses `k_iSteamAppsCallbacks + 1`.
- Dependencies: Relies on `AppId_t`, `uint32`, and callback base constants defined elsewhere (`steamtypes.h` / `isteamclient.h` include chain).
- Integration role: Used by client-side code to query per-app key/value data and react when backend/UI updates app data.
- Risks: First read can legitimately fail (returns `0`) until data is cached; consumers must handle eventual consistency and callback-driven retry.
- Study notes: This is intentionally tiny in this SDK snapshot; app metadata lifecycle is callback-first, not synchronous guaranteed-read.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteamclient.h`
- Purpose: Root factory/connection interface (`ISteamClient`) for pipes/users and retrieving all other Steam interfaces by version string.
- Important symbols/configuration: `HSteamPipe`, `HSteamUser`, `SteamAPIWarningMessageHook_t`; `STEAMCLIENT_INTERFACE_VERSION` = `"SteamClient006"`; callback category bases (`k_iSteamUserCallbacks=100` ... `k_iSteamNetworkingCallbacks=1200`).
- Dependencies: Includes `steamtypes.h` and `steamclientpublic.h`; forward-declares most interface classes.
- Integration role: Central ABI boundary; games create/connect user+pipe then fetch interfaces (`GetISteamUser`, `GetISteamFriends`, etc.) and run frame/callback pumping.
- Risks: Version-string mismatch can return null interface pointers; handle lifecycle mistakes (`ReleaseUser`, `BReleaseSteamPipe`) can leak/invalid-handle; IPC-heavy usage can hurt frame time (`GetIPCCallCount` exists for this).
- Study notes: This file defines the callback-id namespace map that other headers depend on for `k_iCallback` constants.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteamfriends.h`
- Purpose: Friends/persona/chat-facing interface (`ISteamFriends`) plus persona and overlay/server-join callbacks.
- Important symbols/configuration: Enums `EFriendRelationship`, `EPersonaState`, friend flags, `k_cchPersonaNameMax=128`, `k_cubChatMetadataMax=4096`; `STEAMFRIENDS_INTERFACE_VERSION` = `"SteamFriends001"`.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `EChatEntryType`.
- Integration role: Supports social graph operations, presence, direct friend messaging, and friend-game presence for matchmaking UX.
- Risks: Returned `const char*` pointers are transient per comments (must not cache long-term); API includes deprecated/legacy paths (`Deprecated_GetFriendGamePlayed`), and overloaded `SendMsgToFriend` variants can be misused.
- Study notes: `PersonaStateChange_t` flags (`EPersonaChange`) drive incremental UI refresh; overlay activation callback is gameplay-state-sensitive (pause/resume logic).

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteamgameserver.h`
- Purpose: Dedicated game-server Steam interface (`ISteamGameServer`) for logon, auth handshakes, status publishing, and server identity/security.
- Important symbols/configuration: `STEAMGAMESERVER_INTERFACE_VERSION` = `"SteamGameServer002"`; server flags (`k_unServerFlagSecure`, `Dedicated`, `Private`, etc.); callbacks like `GSClientApprove_t`, `GSClientDeny_t`, `GSPolicyResponse_t`.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `EDenyReason`.
- Integration role: Server-side counterpart to client auth APIs; reports player/map/server metadata and enforces secure/auth policy.
- Risks: Mix of Steam2/Steam3 auth methods and obsolete methods increases compatibility complexity; callback base for `GSPolicyResponse_t` uses `k_iSteamUserCallbacks + 15` (not game-server base), easy to misroute if assumptions are wrong.
- Study notes: Distinguish public-listing behavior from auth behavior (`k_unServerFlagPrivate` semantics are explicit).

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteammasterserverupdater.h`
- Purpose: Interface for advertising servers to master server browser infrastructure.
- Important symbols/configuration: `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE = (uint16)-1`; `STEAMMASTERSERVERUPDATER_INTERFACE_VERSION` = `"SteamMasterServerUpdater001"`.
- Dependencies: Includes `isteamclient.h`.
- Integration role: Lets engine set heartbeat/metadata/rules and optionally multiplex updater traffic over game UDP socket (`HandleIncomingPacket`/`GetNextOutgoingPacket`).
- Risks: GameSocketShare requires strict per-frame packet pump ordering; missing `NotifyShutdown` can leave stale listings; host-order IP/port requirement can cause subtle byte-order bugs.
- Study notes: Rules advertised here (`SetKeyValue`) are consumed by matchmaking server-rules queries.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteammatchmaking.h`
- Purpose: Client matchmaking APIs for favorites/history, lobbies, and separate server-browser querying interfaces.
- Important symbols/configuration: `STEAMMATCHMAKING_INTERFACE_VERSION`/`STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION`; `HServerQuery`, `HSERVERQUERY_INVALID`; many lobby and favorites callbacks.
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- Integration role: High-level multiplayer discovery + lobby coordination + low-level direct server query callbacks.
- Risks: Heavy async/callback lifecycle; comments repeatedly warn to cancel queries before callback receiver destruction (crash risk); metadata/chat buffers require caller sizing discipline.
- Study notes: Two callback models coexist: Steam global callback bus (lobby/favorites structs) and direct interface callback objects for server-list/ping/player/rules.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteamnetworking.h`
- Purpose: Legacy Steam socket abstraction for P2P/direct connections with NAT traversal support.
- Important symbols/configuration: `SNetSocket_t`, `SNetListenSocket_t`, `ESNetSocketState`, `STEAMNETWORKING_INTERFACE_VERSION = "SteamNetworking001"`, `SocketStatusCallback_t`.
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`; uses `CSteamID`.
- Integration role: Runtime transport layer for game data exchange (packetized messages, listen sockets, connection sockets).
- Risks: Reliability flag can cause receive stalls per comments; max practical packet sizing constraints; socket state machine handling required to avoid broken/timeout misbehavior.
- Study notes: API is message-oriented (not stream-oriented), and supports polling by socket or by listen-socket fan-in.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteamuser.h`
- Purpose: Per-user account/session/auth interface (`ISteamUser`) and connectivity/auth callbacks.
- Important symbols/configuration: `CallbackMsg_t`, `HSteamCall`, `STEAMUSER_INTERFACE_VERSION = "SteamUser007"`; includes a placeholder `enum EConfigSubTree { stub };`.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `CGameID`, `EResult`.
- Integration role: User login state, SteamID retrieval, config registry access, and game-server authentication token handshake (`InitiateGameConnection`/`TerminateGameConnection`).
- Risks: `EConfigSubTree` is stubbed here (incomplete enum context); auth blob sizing/transport must be correct; disconnect/deny callbacks must be handled to keep client state valid.
- Study notes: Connection callbacks (`SteamServersConnected/Disconnected/ConnectFailure`) model backend availability independently from game transport.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteamuserstats.h`
- Purpose: User stats and achievements interface (`ISteamUserStats`) scoped by `CGameID`.
- Important symbols/configuration: `k_cchStatNameMax=128`; `STEAMUSERSTATS_INTERFACE_VERSION = "STEAMUSERSTATS_INTERFACE_VERSION001"`; callbacks `UserStatsReceived_t`, `UserStatsStored_t`, `UserAchievementStored_t`.
- Dependencies: Includes `isteamclient.h`; uses `CGameID`, `ESteamUserStatType`, `EResult`.
- Integration role: Pull current stats, mutate stats/achievements, then persist via `StoreStats`.
- Risks: Strongly async pipeline (`RequestCurrentStats` then callbacks); name-based stat lookup is stringly-typed and error-prone; overloaded `GetStat/SetStat` requires correct stat type.
- Study notes: Interface includes group achievements and average-rate stat helper, indicating older but broad stat model coverage.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/isteamutils.h`
- Purpose: User-independent utility surface (`ISteamUtils`) for timing, region, images, power, app id.
- Important symbols/configuration: `STEAMUTILS_INTERFACE_VERSION = "SteamUtils002"`; callbacks `IPCountry_t`, `LowBatteryPower_t`.
- Dependencies: Includes `isteamclient.h`.
- Integration role: Shared helper data for UX/runtime adaptation (idle time, battery, locale/country, server time, image decoding).
- Risks: Country and server-time assumptions can drift from local OS values; image buffer sizing must be exact RGBA size.
- Study notes: `GetCSERIPPort` is explicitly Source-engine-oriented in comments, signaling partial engine-specific legacy scope.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/matchmakingtypes.h`
- Purpose: Shared data structures/enums for matchmaking and server browser (`MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`).
- Important symbols/configuration: `EMatchMakingServerResponse`, `EMatchMakingType`; POSIX `_snprintf` alias; fixed-size char buffers for keys/values and server fields.
- Dependencies: C std headers (`stdio.h`, `string.h`); optional `NETADR_H` conditional integration.
- Integration role: Underpins `isteammatchmaking.h` server query APIs and callback payload handling.
- Risks: `strncpy` usage may omit explicit null-termination on full-length inputs; `ToString` returns rotating static buffers (non-thread-safe, short-lived pointer semantics); many small fixed buffers can truncate data.
- Study notes: `gameserveritem_t::GetName()` falls back to address string if name unset, useful for UI fallback logic.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/steam_api.h`
- Purpose: Public client-side loader/entry API (init/shutdown, interface getters, callback registration helpers).
- Important symbols/configuration: `S_API` export macro by platform/build mode; `SteamAPI_Init` vs `SteamAPI_InitSafe` path; callback helper template `CCallback<T,P,bGameServer>`; `STEAM_CALLBACK` macro.
- Dependencies: Pulls most interface headers (`isteam*` set).
- Integration role: Primary integration point for games; centralizes access to global interface singletons and callback dispatch.
- Risks: ABI/version mismatch if interface versions differ; callback object lifetime is critical (auto-unregister in destructor, but registration order/state still matters); `VERSION_SAFE_STEAM_API_INTERFACES` changes access pattern significantly.
- Study notes: `CSteamAPIContext::Init()` documents exact interface acquisition order and failure behavior.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/steam_gameserver.h`
- Purpose: Game-server-side entry API wrapping server init/shutdown/callback pump and server-specific interface getters.
- Important symbols/configuration: `EServerMode` auth/security levels; `SteamGameServer_Init(...)` includes ports, mode, app id, game dir, version; `STEAM_GAMESERVER_CALLBACK` macro.
- Dependencies: Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- Integration role: Server bootstrap counterpart to `steam_api.h`; connects game server process to Steam backend and master-server updater.
- Risks: Port/mode configuration errors can disable listing/auth/VAC expectations; GameSocketShare mode requires additional packet plumbing from the host app.
- Study notes: Explicitly ties `usQueryPort == MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE` to updater multiplexing behavior.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/steamclientpublic.h`
- Purpose: Core public type/system header: result codes, deny reasons, universes, account/chat enums, `CSteamID`, `CGameID`, and related constants.
- Important symbols/configuration: Large `EResult` enum; `CSteamID` 64-bit layout with bitfields (accountID/instance/type/universe); special IDs (`k_steamIDNil`, LAN/out-of-date GS IDs); `CGameID` typed encoding.
- Dependencies: Includes `steamtypes.h`; optional compile-time paths with `STEAM`, `CHECKSUM_CRC_H`, `NETADR_H`.
- Integration role: Foundational identity and status semantics used across virtually all other interfaces.
- Risks: Bitfield/packing/endianness/compiler behavior sensitivity; implicit conversion traps intentionally blocked for `CSteamID(uint32/int32)`; validity checks are lightweight and may not enforce all semantic constraints.
- Study notes: This is the canonical place to understand SteamID/GameID binary representation and cross-interface enum vocabulary.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_099x/steamtypes.h`
- Purpose: Portable primitive type definitions and low-level shared constants (`AppId_t`, `PackageId_t`, hashes, `RTime32`).
- Important symbols/configuration: Platform split for `_WIN32` vs others; `X64BITS` detection; `POSIX` definition under GCC; invalid IDs (`k_uAppIdInvalid`, `k_uPackageIdInvalid`).
- Dependencies: None beyond compiler/platform macros.
- Integration role: Base typedef layer for all Steam headers in this SDK snapshot.
- Risks: Redundant `uint8` typedef appears twice (guarded only partially), and platform/compiler assumptions are legacy; changes here ripple ABI-wide.
- Study notes: Keep this file stable in research/migration work, since many interface signatures are ABI-coupled to these exact typedef widths.

