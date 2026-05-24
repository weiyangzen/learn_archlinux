# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteammasterserverupdater.h

Source group: `group-017995-bcf2520b3ee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteamapps.h`
- **Purpose:** App ownership/environment surface (subscription, violence mode, cybercafe, VAC ban, language, DLC install checks).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION003"`, callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** Uses `AppId_t` and callback base constants defined elsewhere (`steamtypes.h` / `isteamclient.h` include chain).
- **Integration role:** Client code uses this for entitlement gating and DLC-aware feature toggles.
- **Risks/study notes:** Pure virtual ABI + version-string matching is strict; DLC ownership is async in practice (pair with callback flow, don’t assume immediate consistency).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteamclient.h`
- **Purpose:** Root factory/transport interface to Steam client; creates pipes/users and returns all subsystem interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION` = `"SteamClient008"`, callback ID ranges (`k_iSteam*Callbacks` enums).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all feature interfaces.
- **Integration role:** Central bootstrap behind `SteamAPI_Init`; all other interfaces are acquired through this contract.
- **Risks/study notes:** Handle lifecycle correctness is critical (`Create/Release*` pairing). Callback ID base values are global coordination points across headers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteamfriends.h`
- **Purpose:** Friends/persona/clan presence API plus game overlay activation.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `FriendGameInfo_t`, `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION` = `"SteamFriends005"`, callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, join requests).
- **Dependencies:** Includes `isteamclient.h`, `steamclientpublic.h`; relies on `CSteamID`, `CGameID`, `AppId_t`.
- **Integration role:** Social graph + presence + overlay UI entry points used by matchmaking and lobby UX.
- **Risks/study notes:** Many returned `const char*` pointers are transient (must not persist). Persona data arrival is async; code must handle unknown names/avatar initially.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteamgameserver.h`
- **Purpose:** Dedicated/listen server-facing auth, identity, listing metadata, and policy hooks.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION` = `"SteamGameServer009"`, server flags (`k_unServerFlag*`), callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSPolicyResponse_t`, etc.).
- **Dependencies:** Includes `isteamclient.h`; uses enums/types from `steamclientpublic.h`.
- **Integration role:** Server auth handshake partner to client `ISteamUser::InitiateGameConnection`; drives VAC/ownership decisions.
- **Risks/study notes:** Authentication is asynchronous and callback-driven; must not treat `SendUserConnectAndAuthenticate` success as final authorization.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteammasterserverupdater.h`
- **Purpose:** Master-server heartbeat and query-response updater for server discoverability.
- **Important symbols/config:** `ISteamMasterServerUpdater`, `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, interface version `"SteamMasterServerUpdater001"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Server listing backend bridge; supports dedicated socket mode or GameSocketShare multiplexing.
- **Risks/study notes:** GameSocketShare requires strict packet pump order (`HandleIncomingPacket` then drain `GetNextOutgoingPacket` each frame) or listing health degrades.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteammatchmaking.h`
- **Purpose:** Lobby management + favorites/history + server-list query interfaces and related callbacks.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, `ELobbyType`, `ELobbyComparison`, `EChatMemberStateChange`, interface versions `"SteamMatchMaking007"` / `"SteamMatchMakingServers002"`, many lobby callbacks (`LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyCreated_t`, etc.).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core multiplayer discovery and session pre-game orchestration layer.
- **Risks/study notes:** Heavy async/callback semantics; object lifetime must outlive query callbacks or explicitly cancel (`CancelQuery`, `CancelServerQuery`) to avoid use-after-free.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteamnetworking.h`
- **Purpose:** Legacy P2P transport + older socket-like APIs for client/server data paths.
- **Important symbols/config:** `ISteamNetworking`, `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, socket handles `SNetSocket_t`/`SNetListenSocket_t`, `ESNetSocketState`, interface version `"SteamNetworking003"`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport fallback/legacy path for peer communication and NAT traversal.
- **Risks/study notes:** Clear packet-size and reliability semantics; misuse (e.g., first packet with `UnreliableNoDelay`) can cause silent drops. API marked as older/deprecated directionally.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteamremotestorage.h`
- **Purpose:** Minimal cloud file storage interface.
- **Important symbols/config:** `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION` = `"STEAMREMOTESTORAGE_INTERFACE_VERSION002"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Save/config sync abstraction used by game client features.
- **Risks/study notes:** Filenames are normalized case-insensitively to lowercase; collisions possible if app logic assumes case-sensitive paths.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteamuser.h`
- **Purpose:** Per-user identity/session, game auth tickets, voice capture/compression, and connection status callbacks.
- **Important symbols/config:** `ISteamUser`, `CallbackMsg_t`, `HSteamCall`, `STEAMUSER_INTERFACE_VERSION` = `"SteamUser013"`, callbacks (`SteamServersConnected_t`, `ClientGameServerDeny_t`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** Includes `isteamclient.h`; uses many `steamclientpublic.h` enums/types.
- **Integration role:** Auth root for player identity and secure server join flow.
- **Risks/study notes:** Ticket lifecycle must be balanced (`GetAuthSessionTicket`/`CancelAuthTicket`, `BeginAuthSession`/`EndAuthSession`). Voice APIs require frequent polling to avoid data loss.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteamuserstats.h`
- **Purpose:** Stats, achievements, friends stats, leaderboards, and concurrent-player count.
- **Important symbols/config:** `ISteamUserStats`, leaderboard handle types, enums (`ELeaderboard*`), interface version `"STEAMUSERSTATS_INTERFACE_VERSION006"`, callbacks (`UserStatsReceived_t`, `LeaderboardScoresDownloaded_t`, etc.).
- **Dependencies:** Includes `isteamclient.h`; relies on `CSteamID`, `SteamAPICall_t`, `EResult`.
- **Integration role:** Progression/telemetry-facing API with async backend operations.
- **Risks/study notes:** Call results are asynchronous; downloaded leaderboard entries are transient handles with stated invalidation after consumption.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/isteamutils.h`
- **Purpose:** User-independent utility surface (timing, locale, images, overlay, async-call polling).
- **Important symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, interface version `"SteamUtils004"`, callbacks (`IPCountry_t`, `LowBatteryPower_t`, `SteamAPICallCompleted_t`).
- **Dependencies:** Includes `isteamclient.h`; repeats warning hook typedef compatible with client header.
- **Integration role:** Shared support interface used across client/game-server contexts.
- **Risks/study notes:** API call completion can be polled manually but usually integrates with callback dispatcher; avoid mixed patterns without clear ownership.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/matchmakingtypes.h`
- **Purpose:** Shared data structures for server browser/matchmaking filters and server descriptors.
- **Important symbols/config:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** Includes `<stdio.h>`, `<string.h>`; conditional POSIX `_snprintf` mapping; relies on `CSteamID`.
- **Integration role:** Type layer consumed by `ISteamMatchmakingServers` callbacks and list APIs.
- **Risks/study notes:** `strncpy` use may leave non-null-terminated buffers when source length == buffer size; static rotating buffer in `ToString()` is not thread-safe.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/steam_api.h`
- **Purpose:** Public C/C++ entrypoint wrapper for Steam client runtime init/shutdown, interface getters, callback helpers.
- **Important symbols/config:** `S_API` export macro, `SteamAPI_Init`/`Shutdown`/`RunCallbacks`, interface accessors (`SteamUser()`, etc.), callback helper templates `CCallResult`/`CCallback`, optional `VERSION_SAFE_STEAM_API_INTERFACES` and `CSteamAPIContext`.
- **Dependencies:** Includes all major interface headers.
- **Integration role:** Main integration surface apps include; normalizes dynamic loading and callback multiplexing.
- **Risks/study notes:** ABI/version safety hinges on matching interface version strings. Callback registration lifetime errors can cause stale-callback crashes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/steam_gameserver.h`
- **Purpose:** Game-server bootstrap wrapper parallel to `steam_api.h`.
- **Important symbols/config:** `EServerMode`, `SteamGameServer_Init`, server getters (`SteamGameServer()`, `SteamMasterServerUpdater()`, etc.), callback macro `STEAM_GAMESERVER_CALLBACK`, optional `CSteamGameServerAPIContext`.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- **Integration role:** Simplified init/access path for dedicated server binaries.
- **Risks/study notes:** Query port mode (`MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`) changes runtime packet responsibilities; context init fails hard on version mismatch.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/steamclientpublic.h`
- **Purpose:** Core shared protocol/public types: result codes, auth/session enums, account/universe enums, `CSteamID`, `CGameID`, and chat/notification constants.
- **Important symbols/config:** `EResult`, `EVoiceResult`, `EAuthSessionResponse`, `EUserHasLicenseForAppResult`, `EUniverse`, `EAccountType`, `CSteamID` validity rules, `CGameID` bit layout, constants like `k_uAppIdInvalid`.
- **Dependencies:** Includes `steamtypes.h`; optional compile-time branches for Steam-internal integrations.
- **Integration role:** Foundational semantic layer used by nearly every interface.
- **Risks/study notes:** Bitfield-packed ID classes are ABI-sensitive; constructor overload traps intentionally block accidental 32-bit-to-`CSteamID` misuse.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_106/steamtypes.h`
- **Purpose:** Portable primitive typedefs and base IDs/handles for Steamworks headers.
- **Important symbols/config:** Integer aliases (`uint32`, `int64`, etc.), `AppId_t`, `DepotId_t`, `PackageId_t`, `RTime32`, `SteamAPICall_t`, platform switches (`_WIN32`, `POSIX`, `X64BITS`).
- **Dependencies:** None beyond compiler/platform macros.
- **Integration role:** Lowest-level type substrate; all higher headers depend on these exact widths.
- **Risks/study notes:** Cross-platform packing/size assumptions are explicit; any divergence in typedef widths would break wire/ABI compatibility.

