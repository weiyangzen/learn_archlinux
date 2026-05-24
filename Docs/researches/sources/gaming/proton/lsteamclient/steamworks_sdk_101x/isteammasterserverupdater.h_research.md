# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteammasterserverupdater.h

Source group: `group-017989-de8b4f9708fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteamapps.h`
- Purpose: Minimal app-entitlement/config interface (`ISteamApps`) for subscription, language, VAC/cybercafe/low-violence state.
- Important symbols/config: `BIsSubscribedApp(AppId_t)` for cross-title checks (demo/full-game); `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION002"`.
- Dependencies: Relies on `AppId_t` from `steamtypes.h` transitively via client headers.
- Integration role: Accessed through `ISteamClient::GetISteamApps(...)` or `SteamApps()` wrappers.
- Risks: Version-string mismatch breaks interface acquisition; language getters return raw `const char*` with ownership/lifetime managed by Steam.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteamclient.h`
- Purpose: Root factory/transport interface for all Steam subsystems and callback plumbing.
- Important symbols/config: handle types `HSteamPipe`, `HSteamUser`; `STEAMCLIENT_INTERFACE_VERSION` = `"SteamClient007"`; callback ID base constants (`k_iSteam*Callbacks`).
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all subsystem interfaces.
- Integration role: Creates pipe/user context, then resolves versioned interfaces (`GetISteamUser`, `GetISteamFriends`, etc.); central in both client and game-server paths.
- Risks: Incorrect pipe/user lifecycle (`Create*/Release*`) can leak/break IPC; high IPC call volume (`GetIPCCallCount`) impacts frame time; warning hook callback executes inline after triggering API call.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteamfriends.h`
- Purpose: Friends/persona/clan/source membership APIs plus overlay activation.
- Important symbols/config: enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; callbacks `PersonaStateChange_t`, `GameOverlayActivated_t`, `GameServerChangeRequested_t`; `STEAMFRIENDS_INTERFACE_VERSION` = `"SteamFriends004"`.
- Dependencies: Includes `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `EChatEntryType`-adjacent concepts.
- Integration role: Used by matchmaking/lobby UX for persona data and by game UI for overlay/friend actions.
- Risks: Many results are asynchronous/incomplete initially (persona names, lobby members); returned `char*` pointers are transient; source/member iteration assumptions can fail for large/inaccessible groups.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteamgameserver.h`
- Purpose: Dedicated server auth/presence/status API with VAC/auth callbacks.
- Important symbols/config: `ISteamGameServer`, flags `k_unServerFlag*`, `STEAMGAMESERVER_INTERFACE_VERSION` = `"SteamGameServer005"`, callbacks `GSClientApprove_t`, `GSClientDeny_t`, `GSPolicyResponse_t`.
- Dependencies: Includes `isteamclient.h`; uses `EDenyReason`, `CSteamID`.
- Integration role: Server-side counterpart to `ISteamUser::InitiateGameConnection`; publishes server metadata for browser/matchmaking.
- Risks: Auth is multi-step async (initial ticket check != final approval); misordered startup/config (`BSetServerType`) can desync advertised state; private mode disables normal auth enforcement.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteammasterserverupdater.h`
- Purpose: Server browser publication/heartbeat/update interface.
- Important symbols/config: `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, `ISteamMasterServerUpdater`, interface version `"SteamMasterServerUpdater001"`.
- Dependencies: Includes `isteamclient.h`.
- Integration role: Feeds master-server listing and query-response metadata/rules; optional GameSocketShare multiplexes onto game UDP socket.
- Risks: In GameSocketShare mode, game must forward all relevant packets correctly each frame; stale key/value or missed `NotifyShutdown()` can leave bad listing state.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteammatchmaking.h`
- Purpose: Client favorites, lobby lifecycle/metadata/chat APIs, and server-list query interfaces/callback contracts.
- Important symbols/config: `ISteamMatchmaking`, `ISteamMatchmakingServers`, query callback interfaces, `HServerQuery`, callback structs (`Lobby*`, `FavoritesListChanged_t`), interface versions `"SteamMatchMaking003"` / `"SteamMatchMakingServers001"`.
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- Integration role: Core for lobby-driven multiplayer flow and server-browser UX; bridges to friends/persona and master-server data.
- Risks: Heavy async behavior requires strict callback sequencing; failure to `CancelQuery/CancelServerQuery` before handler destruction can crash; chat payloads are binary-capable and need size/type handling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteamnetworking.h`
- Purpose: Legacy Steam socket abstraction for P2P/direct UDP-like messaging.
- Important symbols/config: handle types `SNetSocket_t`, `SNetListenSocket_t`; `ESNetSocketState`; callback `SocketStatusCallback_t`; version `"SteamNetworking001"`.
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`.
- Integration role: Supports connection setup, packet send/receive, socket status for client/server networking layers.
- Risks: Payload guidance (~1200 bytes) implies fragmentation/loss risk if ignored; partial read semantics require caller discipline; reliability flag may introduce latency/stalls; destroy-with-notify affects teardown timing.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteamuser.h`
- Purpose: Per-user identity, login state, auth-ticket generation, userdata path, voice capture/compression.
- Important symbols/config: `CallbackMsg_t`, `HSteamCall`, `ISteamUser`, callbacks for backend connectivity (`SteamServersConnected_t`, failures/disconnect), version `"SteamUser011"`.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `EVoiceResult`, `EResult`.
- Integration role: Entry point for authenticated gameplay (`InitiateGameConnection`/`TerminateGameConnection`) and user-scoped services.
- Risks: Auth blob size requirements (recommended >=2048) and handshake coupling with server; voice APIs require start/stop polling contract; disconnect callbacks imply service degradation handling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteamuserstats.h`
- Purpose: Stats/achievements fetch, mutate, and persist API.
- Important symbols/config: `k_cchStatNameMax`, methods `RequestCurrentStats`, `StoreStats`, `IndicateAchievementProgress`; callbacks `UserStatsReceived_t`, `UserStatsStored_t`, `UserAchievementStored_t`; version `"STEAMUSERSTATS_INTERFACE_VERSION003"`.
- Dependencies: Includes `isteamclient.h`.
- Integration role: Game progression backend sync and achievement UX metadata.
- Risks: Must request stats before reliable reads/writes; async callbacks are authoritative for completion/errors; achievement progress indication does not auto-unlock.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/isteamutils.h`
- Purpose: User-independent utilities (timing, universe, IP country, image decode, battery, app ID, overlay notification position).
- Important symbols/config: `ISteamUtils`, callbacks `IPCountry_t`, `LowBatteryPower_t`, version `"SteamUtils002"`.
- Dependencies: Includes `isteamclient.h`; uses `EUniverse`, `ENotificationPosition`.
- Integration role: Shared helper service used by client and gameserver contexts.
- Risks: Country/time values are service-derived and not gameplay-authoritative; image APIs require exact buffer sizing.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/matchmakingtypes.h`
- Purpose: Common matchmaking/server-browser data types and lightweight utilities.
- Important symbols/config: `MatchMakingKeyValuePair_t`, enums `EMatchMakingServerResponse`, `EMatchMakingType`, classes `servernetadr_t`, `gameserveritem_t`.
- Dependencies: `<stdio.h>`, `<string.h>`; optional `NETADR_H` branch; POSIX macro remap `_snprintf`.
- Integration role: Shared payload schema for `ISteamMatchmakingServers` and server browser logic.
- Risks: `strncpy` use may omit null-termination on full-length input; `ToString` uses rotating static buffers (not thread-safe); host-order/IP byte-order assumptions are easy to misuse.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/steam_api.h`
- Purpose: Public C API entrypoints, interface getters, callback registration helpers/templates, and optional version-safe context.
- Important symbols/config: `S_API` export macro matrix, `SteamAPI_Init` vs `SteamAPI_InitSafe`, `SteamAPI_RunCallbacks`, `CCallback` template, `CSteamAPIContext`.
- Dependencies: Pulls all major interface headers (`isteam*`) and relies on version macros from each.
- Integration role: Primary SDK integration surface for game clients.
- Risks: Mixing safe/non-safe patterns across modules can create ABI/version mismatch; callback objects auto-register/unregister, so lifetime order matters; `RunCallbacks` must be pumped regularly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/steam_gameserver.h`
- Purpose: Gameserver bootstrap/wrappers mirroring `steam_api.h`, plus server-mode policy.
- Important symbols/config: `EServerMode`, `SteamGameServer_Init`/`InitSafe`, getters (`SteamGameServer`, `SteamMasterServerUpdater`, etc.), `STEAM_GAMESERVER_CALLBACK`, `CSteamGameServerAPIContext`.
- Dependencies: Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- Integration role: Canonical entry for dedicated server process initialization and callbacks.
- Risks: Wrong `EServerMode` changes auth/VAC/listing behavior materially; `g_pSteamClientGameServer` must be valid before context `Init`; same callback-pump/lifetime constraints as client side.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/steamclientpublic.h`
- Purpose: Core shared public model: result enums, account/universe/chat types, `CSteamID`, `CGameID`, and miscellaneous constants.
- Important symbols/config: `EResult`, `EVoiceResult`, `EDenyReason`, `EUniverse`, `EAccountType`, `EChatEntryType`, `ENotificationPosition`, `CSteamID` bit layout, `CGameID` packed layout.
- Dependencies: Includes `steamtypes.h`; optional compile-time branches (`STEAM`, `CHECKSUM_CRC_H`, `VSTFILEID_H`).
- Integration role: ABI-critical foundational types consumed by virtually all other headers.
- Risks: Bitfield/packing assumptions are compiler/platform sensitive; implicit-conversion guards in `CSteamID` prevent common mistakes but can trigger confusing compile errors; some static/buffered render helpers imply non-thread-safe string usage.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_101x/steamtypes.h`
- Purpose: Portable fixed-width primitive typedefs and baseline Steam scalar IDs.
- Important symbols/config: platform split for integer typedefs (`_WIN32` vs POSIX), `POSIX` auto-define for GCC, core typedefs (`AppId_t`, `PackageId_t`, `RTime32`, etc.), invalid constants.
- Dependencies: None beyond compiler/platform macros.
- Integration role: Lowest-level type contract underpinning all Steamworks headers in this SDK slice.
- Risks: ABI depends on consistent compile environment/macros (`X64BITS`, compiler detection); duplicate `uint8` typedef appears intentionally but can conflict in unusual include orders.

