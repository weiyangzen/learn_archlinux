# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteammasterserverupdater.h

Source group: `group-017983-b7371e2aa096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteamapps.h`
- **Purpose:** Minimal app-metadata interface for querying key/value app data from Steam.
- **Important symbols/config:**
  - `class ISteamApps` with `GetAppData(AppId_t, key, valueBuf, maxLen)`.
  - `STEAMAPPS_INTERFACE_VERSION = "STEAMAPPS_INTERFACE_VERSION001"`.
  - `AppDataChanged_t` callback (`k_iSteamAppsCallbacks + 1`).
- **Dependencies:** Relies on `AppId_t` and callback base constants from shared Steam headers.
- **Integration role:** Accessed via `ISteamClient::GetISteamApps`; async freshness signaled through `AppDataChanged_t`.
- **Risks:** First call may return missing data before local cache warmup; caller must handle retry after callback.
- **Study notes:** Treat `GetAppData` as cache-backed + eventually consistent, not immediate authoritative state.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteamclient.h`
- **Purpose:** Core factory/session interface for all Steam subsystem interfaces.
- **Important symbols/config:**
  - Handle types: `HSteamPipe`, `HSteamUser`.
  - `ISteamClient` methods for pipe/user lifecycle and `GetISteam*` interface retrieval.
  - `STEAMCLIENT_INTERFACE_VERSION = "SteamClient006"`.
  - Callback ID ranges (`k_iSteamUserCallbacks`, `k_iSteamFriendsCallbacks`, etc.).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all subsystem interfaces.
- **Integration role:** Root ABI entry used by `steam_api.h` wrappers to bind per-version interfaces.
- **Risks:** Wrong interface version strings return null; pipe/user lifecycle misuse can leak handles or break callbacks.
- **Study notes:** Callback range constants are cross-file contract anchors for all `*_t::k_iCallback` structs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteamfriends.h`
- **Purpose:** Friend graph, persona state, direct friend chat, and overlay/game-join signals.
- **Important symbols/config:**
  - Enums: `EFriendRelationship`, `EPersonaState`, `k_EFriendFlags`, `EPersonaChange`.
  - `ISteamFriends` methods for persona, friend list, friend metadata, chat history/message APIs.
  - `STEAMFRIENDS_INTERFACE_VERSION = "SteamFriends001"`.
  - Callbacks: `PersonaStateChange_t`, `GameOverlayActivated_t`, `GameServerChangeRequested_t`.
- **Dependencies:** Includes `isteamclient.h`; uses `CSteamID`, `EChatEntryType`.
- **Integration role:** Social layer used by client UI/game to react to presence, overlay, and invites/join requests.
- **Risks:** Returned `const char*` data is transient; overloaded/legacy APIs (`Deprecated_GetFriendGamePlayed`) complicate compatibility.
- **Study notes:** Name/state change flags are bitmasks; startup can emit many persona-change events.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteamgameserver.h`
- **Purpose:** Game-server-side auth/session/status interface toward Steam backend.
- **Important symbols/config:**
  - `ISteamGameServer` methods: logon/off, user connect/disconnect auth, status updates, server type/config.
  - `STEAMGAMESERVER_INTERFACE_VERSION = "SteamGameServer002"`.
  - Server flags `k_unServerFlag*` (secure, dedicated, private, etc.).
  - Callbacks: `GSClientApprove_t`, `GSClientDeny_t`, `GSClientKick_t`, `GSClientAchievementStatus_t`, `GSPolicyResponse_t`.
- **Dependencies:** Includes `isteamclient.h`; uses `CSteamID`, `EDenyReason`.
- **Integration role:** Backbone for dedicated server registration, VAC/security signaling, and per-client auth flow.
- **Risks:** Mixed Steam2/Steam3 connect paths and obsolete methods increase migration/behavior drift risk.
- **Study notes:** `GSPolicyResponse_t` callback ID is under user callback range (`k_iSteamUserCallbacks + 15`), not game-server range.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteammasterserverupdater.h`
- **Purpose:** Server browser publication/heartbeat control for dedicated servers.
- **Important symbols/config:**
  - `ISteamMasterServerUpdater` methods for active state, heartbeat interval, key/value rules, shutdown notify.
  - GameSocketShare packet bridge: `HandleIncomingPacket` / `GetNextOutgoingPacket`.
  - `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
  - `STEAMMASTERSERVERUPDATER_INTERFACE_VERSION = "SteamMasterServerUpdater001"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Registers server metadata and query responses with Steam master server listing.
- **Risks:** Incorrect packet forwarding in GameSocketShare mode breaks discoverability; stale key/value rules misrepresent server.
- **Study notes:** IP/port parameters are documented as host byte order.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteammatchmaking.h`
- **Purpose:** Client matchmaking: favorites/history + lobbies + server browser/query interfaces.
- **Important symbols/config:**
  - `ISteamMatchmaking` for favorites and lobby operations.
  - Async callback interfaces:
    - `ISteamMatchmakingServerListResponse`
    - `ISteamMatchmakingPingResponse`
    - `ISteamMatchmakingPlayersResponse`
    - `ISteamMatchmakingRulesResponse`
  - `ISteamMatchmakingServers` for list queries and direct server queries.
  - Interface versions: `SteamMatchMaking001`, `SteamMatchMakingServers001`.
  - Callback structs: `LobbyInvite_t`, `LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyChatMsg_t`, etc.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Main multiplayer discovery + lobby orchestration API surface.
- **Risks:** Explicit warning about canceling outstanding queries before callback-handler destruction; otherwise use-after-free crash risk.
- **Study notes:** Distinguish two callback systems here: virtual callback interfaces for server queries vs standard Steam callback structs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteamnetworking.h`
- **Purpose:** Legacy Steam socket API for P2P/direct networking with packetized send/receive.
- **Important symbols/config:**
  - Types: `SNetSocket_t`, `SNetListenSocket_t`.
  - Enum `ESNetSocketState` with connect/progress/failure phases.
  - `ISteamNetworking` methods for listen/connect/destroy/send/receive/socket info.
  - `STEAMNETWORKING_INTERFACE_VERSION = "SteamNetworking001"`.
  - Callback: `SocketStatusCallback_t`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport layer API used by game runtime for custom net channels over Steam.
- **Risks:** Packet size guidance (8k max, ~1300 recommended UDP) and reliable mode caveat (stall potential) indicate performance pitfalls.
- **Study notes:** API is message-oriented (complete packets), not stream-oriented.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteamuser.h`
- **Purpose:** User account/session interface including auth state, registry-like config, connection tickets, and legacy guest-pass flows.
- **Important symbols/config:**
  - `CallbackMsg_t`, `HSteamCall`.
  - Placeholder enums: `EConfigSubTree_stub`, `ELogonState_stub` (incomplete in this header set).
  - `ISteamUser` methods for logon/logoff, SteamID, VAC, game connection ticket, guest pass operations.
  - `STEAMUSER_INTERFACE_VERSION = "SteamUser005"`.
  - Callbacks: connection lifecycle (`SteamServersConnected_t`, failures/disconnect), server deny, callback pipe failure.
- **Dependencies:** Includes `isteamclient.h`; uses `CSteamID`, `CGameID`, `EResult`, time/id typedefs.
- **Integration role:** Primary identity/session API backing most authenticated client operations.
- **Risks:** Stub enums suggest partial SDK snapshot; registry APIs and legacy guest-pass methods may be dead/compat-only.
- **Study notes:** `InitiateGameConnection`/`TerminateGameConnection` are critical auth ticket handshake boundary with game servers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteamuserstats.h`
- **Purpose:** Stats and achievements read/write/store interface per game.
- **Important symbols/config:**
  - `k_cchStatNameMax = 128`.
  - `ISteamUserStats` methods for stat schema introspection, current values, updates, achievements, storage.
  - `STEAMUSERSTATS_INTERFACE_VERSION = "STEAMUSERSTATS_INTERFACE_VERSION001"`.
  - Callbacks: `UserStatsReceived_t`, `UserStatsStored_t`, `UserAchievementStored_t`.
- **Dependencies:** Includes `isteamclient.h`; uses `CGameID`, `ESteamUserStatType`, `EResult`.
- **Integration role:** Achievement/stat progression subsystem for game telemetry and unlock UX.
- **Risks:** Requires explicit `RequestCurrentStats` and `StoreStats`; otherwise stale reads or unsaved progress.
- **Study notes:** Group achievements are first-class in this older API (`Get/Set/ClearGroupAchievement`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/isteamutils.h`
- **Purpose:** User-independent utility API (timing, region, images, battery, app ID).
- **Important symbols/config:**
  - `ISteamUtils` methods: active time, universe, server time, IP country, image decode, battery, current app id.
  - `STEAMUTILS_INTERFACE_VERSION = "SteamUtils002"`.
  - Callbacks: `IPCountry_t`, `LowBatteryPower_t`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Shared support utilities frequently used by UI/system layers.
- **Risks:** Image APIs require caller-managed buffer sizing; country lookup is IP-based and not authoritative locale.
- **Study notes:** `GetServerRealTime` explicitly describes PST unix-time semantics in comments.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser value types and lightweight utility classes.
- **Important symbols/config:**
  - `MatchMakingKeyValuePair_t` fixed-size key/value arrays (256 each).
  - Enums: `EMatchMakingServerResponse`, `EMatchMakingType`.
  - `servernetadr_t` for IP/query/connection ports with string rendering.
  - `gameserveritem_t` for server metadata snapshot.
- **Dependencies:** C headers `<stdio.h>`, `<string.h>`; optional `NETADR_H`.
- **Integration role:** Common data model used by `isteammatchmaking.h` server-list APIs.
- **Risks:** Uses `strncpy` without guaranteed null-termination on truncation; `ToString` uses rotating static buffers (thread-safety/reentrancy issues).
- **Study notes:** Network address fields are stored in host-order semantics in this abstraction.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/steam_api.h`
- **Purpose:** Public C-style entrypoint/wrapper for Steam client API init, global interface access, and callback plumbing.
- **Important symbols/config:**
  - Export macro `S_API` with platform-specific visibility/dll import-export.
  - Init/shutdown and callback APIs: `SteamAPI_Init`, `SteamAPI_Shutdown`, `SteamAPI_RunCallbacks`.
  - Global interface accessors: `SteamUser()`, `SteamFriends()`, etc. (non-version-safe mode).
  - Callback helper: `CCallbackBase`, template `CCallback<T,P,bGameServer>`, `STEAM_CALLBACK` macro.
  - Optional `VERSION_SAFE_STEAM_API_INTERFACES` path with `CSteamAPIContext::Init()` version-bound binding.
- **Dependencies:** Includes all major `isteam*.h` interfaces.
- **Integration role:** Main integration header used by client games; hides raw `ISteamClient` complexity in common path.
- **Risks:** ABI-sensitive callback base intentionally lacks virtual destructor; incorrect lifetime management can cause callback crashes.
- **Study notes:** Version-safe mode relies on inlined interface-version strings at compile time to reduce mixed-DLL mismatch risk.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/steam_gameserver.h`
- **Purpose:** Game-server convenience entrypoints mirroring `steam_api.h` but for server context.
- **Important symbols/config:**
  - `EServerMode` auth/VAC mode enum.
  - `SteamGameServer_Init` with ports, mode, app/game dir/version.
  - Accessors: `SteamGameServer()`, `SteamGameServerUtils()`, `SteamMasterServerUpdater()`, `SteamGameServerNetworking()`.
  - `STEAM_GAMESERVER_CALLBACK` macro (game-server callback flag true).
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- **Integration role:** One-stop bootstrap for dedicated server process setup and callback loop.
- **Risks:** Incorrect port/mode config affects listing/auth/VAC behavior; GameSocketShare requires extra packet handling coordination.
- **Study notes:** Designed as the server-side parallel to client `SteamAPI_*` usage pattern.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/steamclientpublic.h`
- **Purpose:** Foundational shared protocol/identity/public enums and structures used across interfaces.
- **Important symbols/config:**
  - Core enums: `EResult`, `EDenyReason`, `EUniverse`, `EAccountType`, `ESteamUserStatType`, chat-related enums.
  - `CSteamID` bitfield-based 64-bit ID packing/unpacking + validity/type helpers.
  - `CGameID` app/mod/shortcut/P2P identity packing.
  - Constants for invalid IDs and query-port sentinels.
- **Dependencies:** Includes `steamtypes.h`; optional behavior under feature macros (`STEAM`, `CHECKSUM_CRC_H`, etc.).
- **Integration role:** Shared ABI contract layer for nearly every other Steam header here.
- **Risks:** Bitfield layout and conditional union handling are compiler/ABI sensitive; implicit-conversion prevention constructors indicate frequent misuse risk.
- **Study notes:** This is the key type-semantics file; understand `CSteamID`/`CGameID` packing before debugging cross-interface ID issues.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099v/steamtypes.h`
- **Purpose:** Base primitive typedefs and SDK-wide scalar constants.
- **Important symbols/config:**
  - Fixed-width integer typedefs with Win32 vs non-Win32 branches.
  - `POSIX` detection for GCC builds.
  - Core typedefs/constants: `GID_t`, `PackageId_t`, `AppId_t`, `RTime32`, digest/salt sizes.
- **Dependencies:** Standalone low-level type header.
- **Integration role:** Root type dependency for all higher headers (`AppId_t`, `uint32`, etc.).
- **Risks:** Platform/compiler macro paths can change type assumptions if build flags are inconsistent.
- **Study notes:** This file anchors binary compatibility; type width drift would cascade into all interfaces.

