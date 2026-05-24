# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteammasterserverupdater.h

Source group: `group-017987-d0425f8d057a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteamapps.h`
- **Purpose:** Minimal app-metadata interface (`ISteamApps`) for querying key/value app data from Steam.
- **Important symbols/config:** `ISteamApps::GetAppData`, `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION001"`, callback `AppDataChanged_t` (`k_iSteamAppsCallbacks + 1`).
- **Dependencies:** Uses `AppId_t`, `uint32`, and callback base constants defined in other headers (`steamtypes.h`/`isteamclient.h` transitively).
- **Integration role:** Consumed via `ISteamClient::GetISteamApps` and exposed in `steam_api.h` as `SteamApps()`.
- **Risks:** First read may fail due to cache miss; callers must handle async refresh (`AppDataChanged_t`) and retry. Buffer sizing for `pchValue/cchValueMax` must be correct.
- **Study notes:** This version is intentionally tiny; app metadata model is callback-driven, not strongly typed.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteamclient.h`
- **Purpose:** Root factory/transport interface to Steam client APIs (users, friends, matchmaking, stats, apps, networking, etc.).
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `SteamAPIWarningMessageHook_t`, `ISteamClient` methods (`CreateSteamPipe`, `ConnectToGlobalUser`, `GetISteam*`), `STEAMCLIENT_INTERFACE_VERSION` = `"SteamClient007"`, callback base ID ranges (`k_iSteamUserCallbacks` ... `k_iSteamNetworkingCallbacks`).
- **Dependencies:** Includes `steamtypes.h` and `steamclientpublic.h`; forward-declares all subsystem interfaces.
- **Integration role:** Central handshake and interface version negotiation layer; every major interface is obtained through this class.
- **Risks:** Handle lifecycle mistakes (pipe/user release ordering), wrong interface version strings, IPC overuse (`GetIPCCallCount` indicates performance sensitivity), and missed `RunFrame/RunCallbacks`.
- **Study notes:** Callback ID base constants here are foundational for all `*_t::k_iCallback` values across the SDK.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteamfriends.h`
- **Purpose:** Friend graph, persona state, clan/source membership, and overlay control API.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `k_EFriendFlags`, `k_cchPersonaNameMax`, `k_cubChatMetadataMax`, `ISteamFriends` methods, callbacks `PersonaStateChange_t`, `GameOverlayActivated_t`, `GameServerChangeRequested_t`, and change-bitmask `EPersonaChange`.
- **Dependencies:** Includes `isteamclient.h`; relies on `CSteamID` and callback base IDs.
- **Integration role:** Social/presence data plane for lobbies and UI features; lobby member persona info is resolved through this interface.
- **Risks:** Returned `const char*` pointers are non-owning/ephemeral; persona data may be unavailable initially and arrive async; misuse of friend-flag filters can produce inconsistent iteration assumptions.
- **Study notes:** Overlay activation callback is commonly used to pause/resume single-player state.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteamgameserver.h`
- **Purpose:** Server-side Steam auth/session/status interface for dedicated/listed game servers.
- **Important symbols/config:** `ISteamGameServer` auth flow (`SendUserConnectAndAuthenticate`, `SendUserDisconnect`, `BUpdateUserData`), server setup/status methods (`BSetServerType`, `UpdateServerStatus`), `STEAMGAMESERVER_INTERFACE_VERSION` = `"SteamGameServer004"`, server flags (`k_unServerFlag*`), callbacks `GSClientApprove_t`, `GSClientDeny_t`, `GSClientKick_t`, `GSClientAchievementStatus_t`, `GSPolicyResponse_t`.
- **Dependencies:** Includes `isteamclient.h`; uses `CSteamID`, `EDenyReason`, callback IDs.
- **Integration role:** Game server identity/VAC/auth bridge; pairs with client `ISteamUser::InitiateGameConnection`.
- **Risks:** Auth callback handling is mandatory; unauthenticated/bot users bypass validation; mis-set server flags can expose private or insecure behavior.
- **Study notes:** Comments show historical uncertainty around `BSetServerType` API shape, signaling legacy surface quirks.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteammasterserverupdater.h`
- **Purpose:** Master server advertisement and query-response control for game servers.
- **Important symbols/config:** `ISteamMasterServerUpdater`, `SetActive`, heartbeat controls, GameSocketShare packet bridge (`HandleIncomingPacket`, `GetNextOutgoingPacket`), metadata/rules (`SetBasicServerData`, `SetKeyValue`), `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, interface version `"SteamMasterServerUpdater001"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Publishes server visibility and query metadata used by server browsers and matchmaking lists.
- **Risks:** In GameSocketShare mode, packet forwarding contract must be exact each frame; missing shutdown/heartbeat flows can leave stale listings.
- **Study notes:** Host-order IP/port requirement is explicit and easy to misuse.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteammatchmaking.h`
- **Purpose:** Client matchmaking for favorites/history, lobby lifecycle/chat/metadata, and separate server-browser query interfaces.
- **Important symbols/config:** `ISteamMatchmaking` (favorites + lobby APIs), `ISteamMatchmakingServers` (list and direct queries), response interfaces (`ISteamMatchmakingServerListResponse`, `...PingResponse`, `...PlayersResponse`, `...RulesResponse`), `HServerQuery`, interface versions `"SteamMatchMaking002"` and `"SteamMatchMakingServers001"`, many callbacks (`Lobby*`, `FavoritesListChanged_t`), favorite flags.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** High-level session discovery/orchestration layer tying social graph, lobby metadata, and server browser together.
- **Risks:** Async-heavy API; not canceling outstanding queries before callback-handler destruction can crash (explicitly documented); lobby state is invalid until callbacks confirm entry/updates.
- **Study notes:** Clear separation between “regular Steam callbacks” and custom large-list callback interfaces.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteamnetworking.h`
- **Purpose:** Legacy socket-style networking (P2P and direct IP) with Steam-mediated connection states.
- **Important symbols/config:** `SNetSocket_t`, `SNetListenSocket_t`, `ESNetSocketState`, `ISteamNetworking` (create/destroy sockets, send/receive, socket info), callback `SocketStatusCallback_t`, interface version `"SteamNetworking001"`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport option exposed through `ISteamClient`/`steam_api.h` and mirrored for game server access.
- **Risks:** Packet size guidance (8k hard mention, ~1300 UDP recommended); reliable mode may stall; partial-buffer retrieval semantics require careful size handling.
- **Study notes:** Message model is packetized (not stream), which impacts protocol framing design.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteamuser.h`
- **Purpose:** Per-user identity/session/login state and game-server authentication ticket flow.
- **Important symbols/config:** `CallbackMsg_t`, `HSteamCall`, `ISteamUser` (`BLoggedOn`, `GetSteamID`, `InitiateGameConnection`, `TerminateGameConnection`, legacy methods), interface version `"SteamUser009"`, connectivity/auth callbacks (`SteamServersConnected_t`, `SteamServerConnectFailure_t`, `SteamServersDisconnected_t`, `ClientGameServerDeny_t`, `CallbackPipeFailure_t`).
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Core client account surface and client half of server auth handshake.
- **Risks:** `InitiateGameConnection` requires adequately sized auth blob; disconnect/terminate symmetry must be maintained; callback-pipe failure implies state reset/reconnect.
- **Study notes:** Legacy APIs are still present, signaling compatibility burden with older titles.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteamuserstats.h`
- **Purpose:** Stats and achievements read/write/store interface with async result callbacks.
- **Important symbols/config:** `k_cchStatNameMax`, `ISteamUserStats` (`RequestCurrentStats`, `Get/SetStat`, achievement controls, `StoreStats`, metadata access, progress indication), interface version `"STEAMUSERSTATS_INTERFACE_VERSION003"`, callbacks `UserStatsReceived_t`, `UserStatsStored_t`, `UserAchievementStored_t`.
- **Dependencies:** Includes `isteamclient.h`; uses `EResult`, `uint64`.
- **Integration role:** Persistence layer for game progression tied to current user/game context.
- **Risks:** Must request stats before access; async store/achievement callbacks can arrive later; name buffer limits are strict.
- **Study notes:** `IndicateAchievementProgress` does not unlock achievement by itself; game must call `SetAchievement`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/isteamutils.h`
- **Purpose:** User-independent utility API (time, locale, images, battery, app ID, universe).
- **Important symbols/config:** `ISteamUtils` methods (`GetServerRealTime`, `GetIPCountry`, `GetImageRGBA`, `GetCurrentBatteryPower`, `GetAppID`), interface version `"SteamUtils002"`, callbacks `IPCountry_t`, `LowBatteryPower_t`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Shared support service used by both client/game code and UI overlays.
- **Risks:** Image buffer size contract must be respected; server time is documented as PST Unix seconds (legacy note worth validating in modern usage).
- **Study notes:** Useful for environment-aware UX (battery, country) and cross-interface image handles.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/matchmakingtypes.h`
- **Purpose:** Shared types/enums for matchmaking and server browser data models.
- **Important symbols/config:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `EMatchMakingType`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C stdlib headers (`stdio.h`, `string.h`), optional `NETADR_H` path; POSIX `_snprintf` alias.
- **Integration role:** Data contract consumed by `ISteamMatchmakingServers` callbacks and queries.
- **Risks:** `strncpy` may omit null terminator when input length matches/exceeds buffer; `servernetadr_t::ToString` uses static rotating buffers (not thread-safe/reentrant).
- **Study notes:** `gameserveritem_t::GetName` falls back to connection address if server name unset.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/steam_api.h`
- **Purpose:** Public high-level Steam API entrypoints, exports, callback helper templates, and optional version-safe context wrapper.
- **Important symbols/config:** `S_API` export macro variants, init/shutdown (`SteamAPI_Init`, `SteamAPI_Shutdown`), global interface getters (`SteamUser()`, etc.), callback plumbing (`SteamAPI_RunCallbacks`, `CCallbackBase`, `CCallback<T,P,bGameServer>`, `STEAM_CALLBACK`), private wrapper funcs (`Steam_RunCallbacks`, etc.), `CSteamAPIContext` for `VERSION_SAFE_STEAM_API_INTERFACES`.
- **Dependencies:** Aggregates most interface headers (`isteam*` files).
- **Integration role:** Canonical integration header for game clients; wraps `ISteamClient` complexity for typical use.
- **Risks:** Lifetime/registration hazards if callbacks outlive objects; ABI sensitivity (no virtual destructor on callback base by design); mismatched interface versions fail context init.
- **Study notes:** `CSteamAPIContext::Init()` inline path documents exact interface acquisition sequence.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/steam_gameserver.h`
- **Purpose:** High-level game-server bootstrap and accessors layered over `ISteamGameServer` + master updater.
- **Important symbols/config:** `EServerMode` auth/security modes, `SteamGameServer_Init/Shutdown/RunCallbacks`, server getters (`SteamGameServer`, `SteamMasterServerUpdater`, `SteamGameServerNetworking`), `STEAM_GAMESERVER_CALLBACK` macro.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- **Integration role:** Server-side counterpart to `steam_api.h`; simplifies setup and callback dispatch for dedicated servers.
- **Risks:** Mode/query-port choices affect authentication, VAC, and firewall behavior; callback loop must run regularly.
- **Study notes:** Explicitly documents GameSocketShare linkage to master-server updater behavior.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/steamclientpublic.h`
- **Purpose:** Core portable public data model/constants for Steam client protocol-facing interfaces.
- **Important symbols/config:** `EResult`, `EDenyReason`, `EUniverse`, `EAccountType`, stat/chat enums, packed `CSteamID`, `CGameID`, constants (`QUERY_PORT_*`, `k_steamID*` sentinels).
- **Dependencies:** Includes `steamtypes.h`; optional compile-path dependencies for extra constructors (`INCLUDED_STEAM_COMMON_STEAMCOMMON_H`, `CHECKSUM_CRC_H`, `STEAM`).
- **Integration role:** Foundational type system shared by virtually all interface headers.
- **Risks:** Bitfield/packing and platform-conditional union layout are ABI-sensitive; many helper methods assume correct universe/account-type semantics.
- **Study notes:** `CSteamID` and `CGameID` encode/decode logic is critical for any ID interop or serialization work.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_100/steamtypes.h`
- **Purpose:** Base fixed-width and Steam-specific primitive typedefs/constants for cross-platform builds.
- **Important symbols/config:** `uint8/int8/.../uint64`, pointer-sized `intp/uintp`, platform detection (`POSIX`, `X64BITS`), IDs (`PackageId_t`, `AppId_t`, `GID_t`, `RTime32`), invalid constants.
- **Dependencies:** Compiler/platform macros only; no heavy includes.
- **Integration role:** Lowest-level dependency imported by higher public headers.
- **Risks:** Assumes compiler/platform macro correctness; type-size mismatch would cascade into all ABI contracts.
- **Study notes:** `AppId_t`/`PackageId_t` are explicitly documented as wire/interface-stable 32-bit values.

