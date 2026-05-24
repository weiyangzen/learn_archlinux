# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteammasterserverupdater.h

Source group: `group-017984-9d32468861bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteamapps.h`
- Purpose: Minimal app-metadata interface (`ISteamApps`) plus app-data-change callback payload.
- Important symbols/configuration: `ISteamApps::GetAppData(...)`, `STEAMAPPS_INTERFACE_VERSION` (`...001`), `AppDataChanged_t` with callback ID `k_iSteamAppsCallbacks + 1`.
- Dependencies: Uses `AppId_t`, `k_iSteamAppsCallbacks` from shared Steam headers.
- Integration role: Consumer code queries keyed app data and should retry after `AppDataChanged_t` when cache is cold.
- Risks: `GetAppData` returns `0` both for missing key and not-yet-cached data path; caller must disambiguate via callback timing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteamclient.h`
- Purpose: Primary factory/router for Steam interfaces and lifecycle handles (`HSteamPipe`, `HSteamUser`).
- Important symbols/configuration: `ISteamClient` methods to create/release users/pipes, per-interface getters by version string, `RunFrame`, `GetIPCCallCount`; `STEAMCLIENT_INTERFACE_VERSION` (`SteamClient006`); callback base ranges (`k_iSteamUserCallbacks`, etc.).
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all major interface types.
- Integration role: Central access point used by `steam_api.h` wrappers and version negotiation across modules.
- Risks: Handle misuse (wrong user/pipe pairing) can break callback routing; frequent interface calls may raise IPC overhead.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteamfriends.h`
- Purpose: Friend graph, persona state, direct messaging, and friend/game presence lookup API.
- Important symbols/configuration: `EFriendRelationship`, `EPersonaState`, `k_EFriendFlags`, `k_cchPersonaNameMax`, `k_cubChatMetadataMax`, `ISteamFriends` methods, callbacks `PersonaStateChange_t`, `GameOverlayActivated_t`, `GameServerChangeRequested_t`, flags enum `EPersonaChange`.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `EChatEntryType`.
- Integration role: Social layer for UI, invites, chat history, and join-flow triggers.
- Risks: Several APIs return transient `const char*` pointers (not ownership-safe); older/deprecated methods coexist with newer overloads and can confuse integration.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteamgameserver.h`
- Purpose: Server-side auth, status reporting, VAC/security state, and server identity API.
- Important symbols/configuration: `ISteamGameServer` login/auth/connect methods (`GSSendSteam2/3UserConnect`), server-type/status setters, `STEAMGAMESERVER_INTERFACE_VERSION` (`...002`), `k_unServerFlag*`, callbacks `GSClientApprove_t`, `GSClientDeny_t`, `GSClientKick_t`, `GSClientAchievementStatus_t`, `GSPolicyResponse_t`.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `EDenyReason`.
- Integration role: Multiplayer authoritative server hooks into Steam auth + listing/security reporting.
- Risks: Mix of obsolete/new methods (`Obsolete_GSSetStatus`) increases compatibility burden; incorrect flaging (`Private`, `Secure`) changes auth/listing semantics.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteammasterserverupdater.h`
- Purpose: API for advertising game servers to Steam master servers.
- Important symbols/configuration: `ISteamMasterServerUpdater` control methods (`SetActive`, heartbeat), GameSocketShare packet bridge (`HandleIncomingPacket`, `GetNextOutgoingPacket`), metadata (`SetBasicServerData`, `SetKeyValue`), `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, interface version `...001`.
- Dependencies: Includes `isteamclient.h`.
- Integration role: Bridges dedicated server runtime with server browser discoverability.
- Risks: GameSocketShare mode requires strict packet pump ordering each frame; missing `NotifyShutdown` can leave stale listings.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteammatchmaking.h`
- Purpose: Client matchmaking for favorites/history, lobbies, and server list/query APIs.
- Important symbols/configuration: `ISteamMatchmaking`, `ISteamMatchmakingServers`, callback-response interfaces (`ISteamMatchmakingServerListResponse`, `...PingResponse`, `...PlayersResponse`, `...RulesResponse`), `HServerQuery`, constants `k_unFavoriteFlag*`, many lobby callback structs (`LobbyEnter_t`, `LobbyChatMsg_t`, etc.), interface versions `SteamMatchMaking001` / `SteamMatchMakingServers001`.
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- Integration role: High-level multiplayer discovery and lobby state/event system.
- Risks: Explicit warnings about canceling queries before callback object destruction; failure leads to use-after-free style crashes. Async callback-heavy flow is easy to misuse.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteamnetworking.h`
- Purpose: Legacy socket-style Steam networking (P2P and direct IP).
- Important symbols/configuration: socket handle typedefs, `ESNetSocketState`, `ISteamNetworking` create/destroy/send/receive/info methods, packet-size guidance (<8k, ~1300 recommended UDP), `STEAMNETWORKING_INTERFACE_VERSION` (`...001`), `SocketStatusCallback_t`.
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`; uses `CSteamID`.
- Integration role: Transport abstraction for game client/server messaging with NAT traversal support.
- Risks: Message-buffer sizing and partial-read semantics require careful handling; reliable mode can stall receive path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteamuser.h`
- Purpose: Per-user account/session API, registry config access, and game auth handshake initiation.
- Important symbols/configuration: `CallbackMsg_t`, `HSteamCall`, placeholder `EConfigSubTree { stub }`, `ISteamUser` methods (`LogOn`, `BLoggedOn`, `GetSteamID`, registry setters/getters, `InitiateGameConnection`, `TerminateGameConnection`), `STEAMUSER_INTERFACE_VERSION` (`SteamUser006`), connectivity/deny/failure callback structs.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `CGameID`, `EResult`.
- Integration role: User identity root for client-side authenticated gameplay.
- Risks: `EConfigSubTree` is stubbed in this snapshot, signaling incomplete or sanitized header content; registry API usage may be non-portable/legacy.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteamuserstats.h`
- Purpose: Stats/achievements read/write/store API scoped by `CGameID`.
- Important symbols/configuration: `k_cchStatNameMax`, `ISteamUserStats` methods for stat type/query/update, achievement/group achievement controls, interface version `STEAMUSERSTATS_INTERFACE_VERSION001`, callbacks `UserStatsReceived_t`, `UserStatsStored_t`, `UserAchievementStored_t`.
- Dependencies: Includes `isteamclient.h`; uses `CGameID`, `ESteamUserStatType`, `EResult`.
- Integration role: Progression telemetry and achievement state sync with backend.
- Risks: Async update model means writes should be sequenced with callback results; overloads (`GetStat` int/float) require exact type pairing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/isteamutils.h`
- Purpose: User-independent utility API (timing, locale, image retrieval, battery, app id).
- Important symbols/configuration: `ISteamUtils` methods (`GetServerRealTime`, `GetIPCountry`, `GetImageRGBA`, `GetAppID`), `STEAMUTILS_INTERFACE_VERSION` (`SteamUtils002`), callbacks `IPCountry_t`, `LowBatteryPower_t`.
- Dependencies: Includes `isteamclient.h`.
- Integration role: Shared utility services used by both game logic and UI/overlay adaptation.
- Risks: Image API requires caller-managed RGBA buffer sizing; country/time values are client/backend derived and not authoritative for gameplay security decisions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/matchmakingtypes.h`
- Purpose: Shared data types for matchmaking/server-browser APIs.
- Important symbols/configuration: `MatchMakingKeyValuePair_t`, enums `EMatchMakingServerResponse`, `EMatchMakingType`; utility classes `servernetadr_t` and `gameserveritem_t` with inline methods and address-string conversion.
- Dependencies: C std headers (`stdio.h`, `string.h`), optional `NETADR_H`.
- Integration role: Common contract objects exchanged by matchmaking interfaces and callbacks.
- Risks: `strncpy` use can omit explicit null-termination when input is long; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe/reentrant).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/steam_api.h`
- Purpose: Public C-style entrypoint/wrapper layer over `ISteamClient` interfaces, init/shutdown, and callback registration helpers.
- Important symbols/configuration: `S_API` export macro per platform, `SteamAPI_Init`/`Shutdown`, interface singleton accessors (`SteamUser`, `SteamFriends`, etc.), callback machinery (`CCallbackBase`, template `CCallback`, `STEAM_CALLBACK`), optional `VERSION_SAFE_STEAM_API_INTERFACES` + `CSteamAPIContext`.
- Dependencies: Includes all major interface headers.
- Integration role: Main header most client code consumes; bridges raw interface-version plumbing.
- Risks: Callback registration lifetime must match object lifetime (destructor unregister helps but misuse still possible); version-safe vs non-version-safe mode divergence can cause ABI mismatch if mixed.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/steam_gameserver.h`
- Purpose: Game-server-focused wrapper API analogous to `steam_api.h`.
- Important symbols/configuration: `EServerMode`, `SteamGameServer_Init(...)`, shutdown/callback pump, server interface getters (`SteamGameServer`, `SteamMasterServerUpdater`, etc.), `STEAM_GAMESERVER_CALLBACK` macro.
- Dependencies: Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- Integration role: Convenience layer for dedicated/listen server bootstrap and callback routing.
- Risks: Init parameters tightly coupled (IP/ports/mode/appid/version); wrong query-port strategy can break listing or packet flow.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/steamclientpublic.h`
- Purpose: Core shared public model: result/error enums, account/chat types, Steam ID and Game ID value objects, and chat/deny/stat enums.
- Important symbols/configuration: `EResult`, `EDenyReason`, `EUniverse`, `EAccountType`, `ESteamUserStatType`, `EChatEntryType`, `EChatRoomEnterResponse`; full `CSteamID` bitfield packing/conversion helpers; `CGameID` packed representation and type flags; constants (`QUERY_PORT_*`, account masks).
- Dependencies: Includes `steamtypes.h`; optional behaviors under compile flags (`STEAM`, `CHECKSUM_CRC_H`, `INCLUDED_STEAM_COMMON_STEAMCOMMON_H`).
- Integration role: Foundational types used across almost every interface in this SDK.
- Risks: Bitfield/packing/endianness assumptions are ABI-sensitive; heavy conditional compilation means behavior can differ by build environment.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_099w/steamtypes.h`
- Purpose: Base primitive typedefs and platform abstraction layer for Steam headers.
- Important symbols/configuration: compiler/OS detection (`POSIX`, `_WIN32`, `X64BITS`), fixed-width integer aliases, pointer-width ints (`intp`/`uintp`), cryptographic size constants (`k_cubDigestSize`, `k_cubSaltSize`), IDs (`PackageId_t`, `AppId_t`, `RTime32`).
- Dependencies: standalone; designed to be minimal and portable.
- Integration role: Lowest-level type contract that all other headers rely on.
- Risks: Redefinition overlap (`uint8` appears twice in this file) and legacy compiler assumptions can trigger warnings/conflicts in modern toolchains.



