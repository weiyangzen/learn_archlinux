# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteammasterserverupdater.h

Source group: `group-017988-b6249ed03c39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteamapps.h`
- **Purpose:** Minimal app-entitlement/language interface for a logged-in Steam user.
- **Important symbols/config:** `ISteamApps`; ownership checks (`BIsSubscribed`, `BIsSubscribedApp`), environment flags (`BIsLowViolence`, `BIsCybercafe`, `BIsVACBanned`), language getters; interface ID `STEAMAPPS_INTERFACE_VERSION002`.
- **Dependencies:** Uses `AppId_t` from base Steam types (indirectly via broader include graph).
- **Integration role:** Retrieved via `ISteamClient::GetISteamApps`; used by game runtime to gate DLC/demo/full ownership and locale behavior.
- **Risks:** Returned `const char*` lifetimes are not guaranteed long-term; version mismatch causes null interface retrieval.
- **Study notes:** Ownership of “related” apps is explicitly called out (e.g., demo/full pair), so entitlement logic likely depends on cross-app checks.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteamclient.h`
- **Purpose:** Root factory/session manager for all Steamworks client and gameserver interfaces.
- **Important symbols/config:** Handle types `HSteamPipe`, `HSteamUser`; interface getters (`GetISteamUser`, `GetISteamFriends`, etc.); lifecycle (`CreateSteamPipe`, `ConnectToGlobalUser`, `ReleaseUser`); performance metric `GetIPCCallCount`; warning hook `SteamAPIWarningMessageHook_t`; interface ID `SteamClient007`; callback ID base constants (`k_iSteam*Callbacks`).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all major subsystem interfaces.
- **Integration role:** Central ABI boundary used by `steam_api.h` wrappers and version-safe context initialization.
- **Risks:** Strict ordering/lifecycle requirements (pipe/user creation and release); heavy IPC usage can regress frame time; wrong version string returns incompatible/null interface.
- **Study notes:** Callback base IDs define global callback namespace partitioning for all subsystems.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteamfriends.h`
- **Purpose:** Friend graph, persona presence, clans/sources, and overlay control.
- **Important symbols/config:** Enums `EFriendRelationship`, `EPersonaState`, `k_EFriendFlags`; max constants (`k_cchPersonaNameMax`, `k_cubChatMetadataMax`); major methods for friend iteration, persona info, source membership, voice flagging, overlay activation; callbacks `PersonaStateChange_t`, `GameOverlayActivated_t`, `GameServerChangeRequested_t`; interface ID `SteamFriends003`.
- **Dependencies:** Includes `isteamclient.h`; relies on `CSteamID`, callback base IDs.
- **Integration role:** Supplies social presence and in-lobby/user identity data used by matchmaking/chat UX.
- **Risks:** Asynchronous persona availability (names/avatars may arrive later); pointer-returned strings not safe to persist; flag misuse can produce incorrect friend filtering.
- **Study notes:** Overlay/game-server-change callbacks imply game-side pause/resume and connect-flow hooks.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteamgameserver.h`
- **Purpose:** Game server auth, registration metadata, player validation, VAC/security state.
- **Important symbols/config:** Auth flow (`SendUserConnectAndAuthenticate`, `SendUserDisconnect`, `CreateUnauthenticatedUserConnection`); server presence (`BSetServerType`, `UpdateServerStatus`, `SetGameType`); flags `k_unServerFlag*`; callbacks `GSClientApprove_t`, `GSClientDeny_t`, `GSClientKick_t`, `GSClientAchievementStatus_t`, `GSPolicyResponse_t`; interface ID `SteamGameServer005`.
- **Dependencies:** Includes `isteamclient.h`; uses `EDenyReason`, `CSteamID`.
- **Integration role:** Server-side counterpart to `ISteamUser::InitiateGameConnection`; feeds master server/browser state.
- **Risks:** Incorrect auth handling can admit/deny players incorrectly; callback 4/5 reserved gap warns against ID reuse; LAN/private flags change enforcement behavior.
- **Study notes:** Header comments note `BSetServerType` is semi-legacy and intertwined with `SteamGameServer_Init`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteammasterserverupdater.h`
- **Purpose:** Publish server heartbeat/metadata to Steam master servers.
- **Important symbols/config:** Activation/heartbeat controls (`SetActive`, `SetHeartbeatInterval`, `ForceHeartbeat`); GameSocketShare APIs (`HandleIncomingPacket`, `GetNextOutgoingPacket`); metadata setters (`SetBasicServerData`, `SetKeyValue`); lifecycle (`NotifyShutdown`); master server list edit/query; interface ID `SteamMasterServerUpdater001`; constant `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Works with dedicated server runtime and matchmaking server browser visibility.
- **Risks:** In GameSocketShare mode, packet pump order is mandatory; wrong host-byte-order IP/port handling breaks communication; missing shutdown notification may leave stale listings.
- **Study notes:** Explicitly designed to reduce firewall port burden by multiplexing on game UDP socket.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteammatchmaking.h`
- **Purpose:** Client-side favorites/history, lobby lifecycle/chat/metadata, and server list query interfaces.
- **Important symbols/config:** `ISteamMatchmaking` lobby APIs (`RequestLobbyList`, `CreateLobby`, `JoinLobby`, `SetLobbyData`, `SendLobbyChatMsg`, etc.); server-query callback interfaces (`ISteamMatchmakingServerListResponse`, `PingResponse`, `PlayersResponse`, `RulesResponse`); `ISteamMatchmakingServers`; `HServerQuery`; flags/constants (`k_unFavoriteFlag*`, `EChatMemberStateChange`, `BChatMemberStateChangeRemoved`); many lobby callbacks (`LobbyEnter_t`, `LobbyDataUpdate_t`, etc.); interface IDs `SteamMatchMaking002` and `SteamMatchMakingServers001`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core multiplayer discovery/pregame coordination layer between social graph and game-server connect handoff.
- **Risks:** Many calls are async and callback-ordered; failure to `CancelQuery`/`CancelServerQuery` before handler destruction can crash; lobby data and member persona may be stale until callbacks arrive.
- **Study notes:** Interface mixes two callback models: normal Steam callback structs and direct virtual callback handlers for large server-list operations.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteamnetworking.h`
- **Purpose:** Legacy socket-style P2P/direct UDP messaging and listen/connection management.
- **Important symbols/config:** Handle types `SNetSocket_t`, `SNetListenSocket_t`; socket states `ESNetSocketState`; connection APIs (`CreateListenSocket`, `CreateP2PConnectionSocket`, `CreateConnectionSocket`); send/receive APIs; info getters; callback `SocketStatusCallback_t`; interface ID `SteamNetworking001`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; uses `CSteamID`.
- **Integration role:** Transport channel for game data and NAT-traversed peer comms, surfaced through Steamworks callback loop.
- **Risks:** UDP payload guidance (~1200 bytes) and “reliable over UDP” caveat imply potential stalls/loss; partial receive semantics require careful buffer handling; destroy-with-notify affects teardown timing.
- **Study notes:** API is message-oriented (packetized), not stream-oriented like TCP.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteamuser.h`
- **Purpose:** User identity/session status and client-side multiplayer auth ticket initiation.
- **Important symbols/config:** `CallbackMsg_t`, `HSteamCall`; methods `BLoggedOn`, `GetSteamID`, `InitiateGameConnection`, `TerminateGameConnection`, legacy `TrackAppUsageEvent`; callbacks for Steam backend connectivity and deny/failure events; interface ID `SteamUser010`.
- **Dependencies:** Includes `isteamclient.h`; depends on `CSteamID`, `EResult`, `CGameID` (comment references).
- **Integration role:** Entry point for user session state and auth blob generation consumed by `ISteamGameServer`.
- **Risks:** Auth blob buffer sizing is caller responsibility; missing `TerminateGameConnection` symmetry can desync session tracking; network loss events disable real-time features until reconnection.
- **Study notes:** Callback-pipe failure advises full local Steam state reset/reconnect.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteamuserstats.h`
- **Purpose:** Stats/achievements read-write and persistence.
- **Important symbols/config:** `k_cchStatNameMax`; methods `RequestCurrentStats`, `GetStat`/`SetStat`, `UpdateAvgRateStat`, achievement getters/setters, `StoreStats`, progress indication; callbacks `UserStatsReceived_t`, `UserStatsStored_t`, `UserAchievementStored_t`; interface ID `STEAMUSERSTATS_INTERFACE_VERSION003`.
- **Dependencies:** Includes `isteamclient.h`; uses `EResult`.
- **Integration role:** Gameplay telemetry/achievement subsystem tied to backend persistence.
- **Risks:** Must request current stats before reliable access; store is async and result-driven; achievement progress indication does not unlock by itself.
- **Study notes:** Callback payloads include game ID, enabling multi-title/module separation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/isteamutils.h`
- **Purpose:** User-independent utility queries (time, region, app id, images, battery, etc.).
- **Important symbols/config:** Methods for app/computer activity seconds, `GetConnectedUniverse`, server time, `GetIPCountry`, image APIs (`GetImageSize`/`GetImageRGBA`), `GetCSERIPPort`, battery, `GetAppID`; callbacks `IPCountry_t`, `LowBatteryPower_t`; interface ID `SteamUtils002`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Cross-cutting helper interface used by client and gameserver contexts.
- **Risks:** Image buffer sizing is caller-managed; country/time semantics come from backend/environment and can change mid-session.
- **Study notes:** Server time comment specifies PST-based unix time convention in this SDK vintage.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser data types and helper classes.
- **Important symbols/config:** `MatchMakingKeyValuePair_t` (256-byte key/value buffers); enums `EMatchMakingServerResponse`, `EMatchMakingType`; `servernetadr_t` (IP/query/connection ports, string render); `gameserveritem_t` (server metadata, tags, name helpers).
- **Dependencies:** Includes `<stdio.h>`, `<string.h>`; POSIX `_snprintf` alias.
- **Integration role:** Data model passed through `ISteamMatchmakingServers` callbacks and query results.
- **Risks:** `strncpy` may not null-terminate on exact-length inputs; `ToString` uses rotating static buffers (not thread-safe, pointer lifetime short); IP byte-order assumptions are explicit.
- **Study notes:** `gameserveritem_t::GetName` falls back to connection address if no server name is set.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/steam_api.h`
- **Purpose:** Public C API entrypoints, callback registration helpers, and optional version-safe context wrapper.
- **Important symbols/config:** Export macro `S_API`; init/shutdown (`SteamAPI_Init`, `SteamAPI_Shutdown`), interface accessors (`SteamUser`, `SteamFriends`, etc.), callback pump/registration (`SteamAPI_RunCallbacks`, `SteamAPI_RegisterCallback`); callback utility template `CCallback<T,P,bGameServer>` and `STEAM_CALLBACK`; private wrapper funcs (`Steam_RunCallbacks`, `Steam_RegisterInterfaceFuncs`, pipe/user getters); `CSteamAPIContext` under `VERSION_SAFE_STEAM_API_INTERFACES`.
- **Dependencies:** Includes all main interface headers.
- **Integration role:** Main integration surface most games use; hides `ISteamClient` plumbing unless version-safe mode is enabled.
- **Risks:** ABI-sensitive (no virtual dtor in callback base by design); callback registration misuse can leak/unregister incorrectly; interface version mismatches cause context init failure.
- **Study notes:** Version-safe mode centralizes per-module interface negotiation via explicit version strings.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/steam_gameserver.h`
- **Purpose:** Game-server bootstrap/shutdown wrappers plus server-side interface access.
- **Important symbols/config:** `EServerMode`; `SteamGameServer_Init`/`InitSafe`; interface getters (`SteamGameServer`, `SteamMasterServerUpdater`, etc.); callbacks pump `SteamGameServer_RunCallbacks`; helper macro `STEAM_GAMESERVER_CALLBACK`; version-safe `CSteamGameServerAPIContext`; external `g_pSteamClientGameServer`.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- **Integration role:** Server executable’s entrypoint layer analogous to `steam_api.h` for clients.
- **Risks:** Query-port/GameSocketShare config errors can break listing/heartbeat; global `g_pSteamClientGameServer` dependency means init ordering is critical.
- **Study notes:** Safe context resolves interfaces with explicit version constants just like client context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/steamclientpublic.h`
- **Purpose:** Core public protocol/domain model: result codes, identity/account/game IDs, chat enums, and shared constants.
- **Important symbols/config:** `EResult`, `EDenyReason`, `EUniverse`, `EAccountType`, `ESteamUserStatType`, `EChatEntryType`, `EChatRoomEnterResponse`; packed `CSteamID` with bitfields and conversion helpers; `CGameID`; constants for invalid IDs and query-port sentinels.
- **Dependencies:** Includes `steamtypes.h`; optional compile-time paths gated by macros (`CHECKSUM_CRC_H`, `NETADR_H`, etc.).
- **Integration role:** Foundational type system used by almost every Steamworks interface in this SDK.
- **Risks:** Bitfield/packing and platform/compiler differences are ABI-sensitive; hidden constructors prevent accidental `uint32`→`CSteamID` conversions but can surprise callers; some helper APIs rely on static buffers.
- **Study notes:** `CSteamID` encodes universe/type/instance/account in 64 bits; many validity checks depend on account-type semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101/steamtypes.h`
- **Purpose:** Cross-platform primitive typedefs and global ID/type aliases for Steamworks headers.
- **Important symbols/config:** Fixed-width aliases (`uint8`…`uint64`, `intp`/`uintp`), POSIX detection for GCC, crypto-size constants (`k_cubDigestSize`, `k_cubSaltSize`), core IDs (`PackageId_t`, `AppId_t`, `GID_t`, `RTime32`, `CellID_t`), invalid constants (`k_uPackageIdInvalid`, `k_uAppIdInvalid`).
- **Dependencies:** None beyond compiler/platform macros.
- **Integration role:** Lowest-level include base; all higher headers assume these canonical types.
- **Risks:** Compiler/platform macro paths must match target ABI; duplicated `uint8` typedef guard pattern is slightly inconsistent (`WCHARTYPES_H` plus unconditional typedef).
- **Study notes:** `AppId_t` invalid value is `0x0` in this SDK version (not `-1`), which matters for validation logic.

