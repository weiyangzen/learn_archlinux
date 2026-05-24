# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteammasterserverupdater.h

Source group: `group-017996-f9bb0ee3b8e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteamapps.h`
- **Purpose:** Minimal app-ownership/runtime context API (subscription, DLC install state, language, VAC/cybercafe/low-violence flags).
- **Important symbols/config:**
  - `ISteamApps` methods: `BIsSubscribed*`, `BIsDlcInstalled`, language getters.
  - `STEAMAPPS_INTERFACE_VERSION = "STEAMAPPS_INTERFACE_VERSION003"`.
  - `DlcInstalled_t` callback id: `k_iSteamAppsCallbacks + 5`.
- **Dependencies:** Uses `AppId_t` and callback base ids from shared Steam headers (`steamtypes.h`, `isteamclient.h` indirectly).
- **Integration role:** Accessed via `ISteamClient::GetISteamApps(...)` / `SteamApps()`; often used for gating features/DLC.
- **Risks:** Ownership vs install semantics can be misread; raw `const char*` return lifetimes are not stable.
- **Study notes:** Pair with `isteamuser.h` license checks (`UserHasLicenseForApp`) for server-authoritative flows.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteamclient.h`
- **Purpose:** Root factory/connection interface to Steam subsystems via user+pipe handles.
- **Important symbols/config:**
  - Handle types: `HSteamPipe`, `HSteamUser`.
  - Interface getters: `GetISteamUser/Friends/Utils/Matchmaking/...`.
  - Lifecycle: `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, `ReleaseUser`.
  - `STEAMCLIENT_INTERFACE_VERSION = "SteamClient008"`.
  - Callback-domain base constants (`k_iSteamUserCallbacks`, etc.) define global callback ID ranges.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all subsystem interfaces.
- **Integration role:** Central ABI contract; all other interfaces are retrieved through this.
- **Risks:** Version-string mismatch breaks interface acquisition; incorrect handle pairing (`HSteamUser/HSteamPipe`) causes subtle failures.
- **Study notes:** Understand this first when tracing how `SteamAPI_Init` wires globals.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteamfriends.h`
- **Purpose:** Friend graph, persona state, clan/group visibility, and overlay activation APIs.
- **Important symbols/config:**
  - Enums: `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`.
  - `FriendGameInfo_t`, `k_cchPersonaNameMax`, `k_cubChatMetadataMax`.
  - Overlay functions: `ActivateGameOverlay*`.
  - `STEAMFRIENDS_INTERFACE_VERSION = "SteamFriends005"`.
  - Callbacks: `PersonaStateChange_t`, `GameOverlayActivated_t`, join-request structs.
- **Dependencies:** Includes `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `CGameID`, `AppId_t`.
- **Integration role:** Social data source for lobby UX, invites, names/avatars referenced by matchmaking/userstats.
- **Risks:** Persona data is async and partial; pointers from name getters are ephemeral; relationship flags are bitmasks (easy misuse).
- **Study notes:** Cross-read with matchmaking callbacks (`LobbyInvite_t`, `GameLobbyJoinRequested_t`) for join flows.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteamgameserver.h`
- **Purpose:** Dedicated/listen server-facing auth, server listing metadata, and VAC policy interactions.
- **Important symbols/config:**
  - Auth flow: `SendUserConnectAndAuthenticate`, `SendUserDisconnect`, `UserHasLicenseForApp`.
  - Server metadata: `BSetServerType`, `UpdateServerStatus`, `SetGameType`, `SetGameData`.
  - `STEAMGAMESERVER_INTERFACE_VERSION = "SteamGameServer009"`.
  - Server flags: `k_unServerFlag*`.
  - Callbacks: `GSClientApprove_t`, `GSClientDeny_t`, `GSPolicyResponse_t`, etc.
- **Dependencies:** Includes `isteamclient.h`; uses many enums/types from `steamclientpublic.h`.
- **Integration role:** Core server authority path paired with `steam_gameserver.h` bootstrap and master updater.
- **Risks:** Deprecated/commented ambiguity around `BSetServerType`; async approval/deny must be handled or auth holes appear.
- **Study notes:** Compare client-side auth ticket APIs in `isteamuser.h` to understand full handshake.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteammasterserverupdater.h`
- **Purpose:** Server browser publication heartbeat and GameSocketShare packet multiplexing.
- **Important symbols/config:**
  - `ISteamMasterServerUpdater` with `SetActive`, heartbeat controls, key-value rule publishing.
  - GameSocketShare: `HandleIncomingPacket`, `GetNextOutgoingPacket`.
  - `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE = (uint16)-1`.
  - Interface version: `"SteamMasterServerUpdater001"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Server discoverability bridge; usually used from `SteamGameServer` side.
- **Risks:** If GameSocketShare loop is incomplete (not forwarding all packets), listing/query behavior breaks.
- **Study notes:** Pair with `ISteamMatchmakingServers::ServerRules` and rules key/value design.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteammatchmaking.h`
- **Purpose:** Favorites/history server storage, lobby lifecycle, and server-list query callback interfaces.
- **Important symbols/config:**
  - Lobby enums: `ELobbyType`, `ELobbyComparison`.
  - `ISteamMatchmaking` async APIs (`RequestLobbyList`, `CreateLobby`, `JoinLobby`) and metadata/chat functions.
  - Separate callback interfaces for server lists/ping/player/rules (`ISteamMatchmakingServerListResponse`, etc.).
  - `STEAMMATCHMAKING_INTERFACE_VERSION = "SteamMatchMaking007"`, servers version `"SteamMatchMakingServers002"`.
  - Many callbacks: `LobbyEnter_t`, `LobbyChatUpdate_t`, `LobbyCreated_t`, etc.
- **Dependencies:** Includes `matchmakingtypes.h`, `isteamfriends.h`, `steamclientpublic.h`.
- **Integration role:** Main multiplayer discovery and lobby state machine; tightly coupled with friends and master updater.
- **Risks:** Heavy async/callback lifecycle; destructing callback handlers without canceling requests can crash (explicitly documented).
- **Study notes:** Distinguish “Steam callback structs” vs “custom callback interfaces” patterns used here.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/session and socket-like networking interfaces.
- **Important symbols/config:**
  - Enums: `EP2PSessionError`, `EP2PSend`, `ESNetSocketState`, `ESNetSocketConnectionType`.
  - Struct: `P2PSessionState_t`.
  - APIs: `SendP2PPacket`/`ReadP2PPacket` plus old listen/connect socket API.
  - `STEAMNETWORKING_INTERFACE_VERSION = "SteamNetworking003"`.
  - Callbacks: `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport layer for peer comms; older path preserved for compatibility.
- **Risks:** API itself flags older socket model as deprecated; packet size/ordering/reliability semantics are easy to misuse.
- **Study notes:** Track migration pressure toward newer Steam Networking APIs in later SDKs when modernizing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteamremotestorage.h`
- **Purpose:** Basic remote file storage (Steam Cloud-like) read/write/list/quota API.
- **Important symbols/config:**
  - `FileWrite`, `FileRead`, `FileExists`, iteration (`GetFileCount`, `GetFileNameAndSize`), `GetQuota`.
  - Case-insensitive filename behavior documented in header comments.
  - `STEAMREMOTESTORAGE_INTERFACE_VERSION = "STEAMREMOTESTORAGE_INTERFACE_VERSION002"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Save/config sync surface used by client code through `SteamRemoteStorage()`.
- **Risks:** Case normalization can cause collisions on case-sensitive local assumptions; no explicit async/error detail beyond bool/int.
- **Study notes:** Validate data-size and overwrite behavior in implementation when auditing reliability.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteamuser.h`
- **Purpose:** Per-user identity/session/auth, voice, auth tickets, and connection-state callbacks.
- **Important symbols/config:**
  - `ISteamUser` core: `BLoggedOn`, `GetSteamID`, auth handshake methods, voice methods, session ticket methods.
  - `STEAMUSER_INTERFACE_VERSION = "SteamUser013"`.
  - Callback structs: connection lifecycle, deny/failure, `ValidateAuthTicketResponse_t`.
- **Dependencies:** Includes `isteamclient.h`; relies on many shared enums (`EResult`, `EVoiceResult`, auth enums).
- **Integration role:** Entry point for player identity/auth on client; mirrors server auth API in `ISteamGameServer`.
- **Risks:** Ticket/session lifecycle misuse (not ending/canceling) can leak auth state; voice APIs require frequent polling semantics.
- **Study notes:** Map `InitiateGameConnection` ↔ `SendUserConnectAndAuthenticate` sequence end-to-end.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteamuserstats.h`
- **Purpose:** Stats, achievements, and leaderboard APIs with async call-result patterns.
- **Important symbols/config:**
  - Constants: `k_cchStatNameMax`, leaderboard name/detail limits.
  - Types: `SteamLeaderboard_t`, `SteamLeaderboardEntries_t`, `LeaderboardEntry_t`.
  - Async-heavy methods: find/create boards, download/upload scores, player count.
  - `STEAMUSERSTATS_INTERFACE_VERSION = "STEAMUSERSTATS_INTERFACE_VERSION006"`.
  - Callbacks/call-results: `UserStatsReceived_t`, `LeaderboardScoresDownloaded_t`, etc.
- **Dependencies:** Includes `isteamclient.h`; uses `CSteamID`, `SteamAPICall_t`, `EResult`.
- **Integration role:** Progression/telemetry plane, often tied to friends/profile display.
- **Risks:** Async result handling and temporary leaderboard entry handle lifecycle are easy failure points.
- **Study notes:** Use `CCallResult` pattern from `steam_api.h` as canonical handling model.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/isteamutils.h`
- **Purpose:** User-independent utility API (time, country, image decode, async call polling, overlay state).
- **Important symbols/config:**
  - `ESteamAPICallFailure` and async result helpers.
  - Overlay-related controls (`SetOverlayNotificationPosition`, `IsOverlayEnabled`, `BOverlayNeedsPresent`).
  - `STEAMUTILS_INTERFACE_VERSION = "SteamUtils005"`.
  - Callback structs: `IPCountry_t`, `LowBatteryPower_t`, `SteamAPICallCompleted_t`, `SteamShutdown_t`.
- **Dependencies:** Includes `isteamclient.h`; shares warning hook typedef with client header.
- **Integration role:** Glue utility surface used by many higher-level systems.
- **Risks:** Duplicate `RunFrame`/`GetIPCCallCount` concepts with `ISteamClient`; potential confusion about which loop owns callback pumping.
- **Study notes:** Overlay-present requirement matters for event-driven render loops.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/matchmakingtypes.h`
- **Purpose:** Shared matchmaking data structures for filters, server addressing, and server item metadata.
- **Important symbols/config:**
  - `MatchMakingKeyValuePair_t` fixed-size key/value buffers.
  - `EMatchMakingServerResponse`.
  - `servernetadr_t` and inline methods for address formatting/ordering.
  - `gameserveritem_t` with server metadata fields.
- **Dependencies:** C stdlib headers plus Steam scalar/id types.
- **Integration role:** Core data contract used by matchmaking/server browser APIs.
- **Risks:** `strncpy` may omit null terminator if input fits/exceeds buffer; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe).
- **Study notes:** Good candidate for defensive wrappers in modern codebases.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/steam_api.h`
- **Purpose:** Public Steam client bootstrap header: init/shutdown, global getters, callback framework templates.
- **Important symbols/config:**
  - Export macro `S_API` platform logic.
  - Init APIs (`SteamAPI_Init`, safe variants), singleton getters (`SteamUser()`, etc.).
  - Callback infrastructure: `CCallbackBase`, `CCallback`, `CCallResult`, helper macros.
  - Private wrapper functions (`Steam_RunCallbacks`, pipe/user getters).
  - Optional `VERSION_SAFE_STEAM_API_INTERFACES` with `CSteamAPIContext`.
- **Dependencies:** Includes all primary client-side interface headers.
- **Integration role:** Main consumer-facing integration point; most game code touches this first.
- **Risks:** ABI sensitivity (no virtual dtor note, template callback ownership), callback unregister discipline required.
- **Study notes:** This file explains most control flow patterns seen in upstream game integrations.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/steam_gameserver.h`
- **Purpose:** Game-server bootstrap wrapper paralleling `steam_api.h` for dedicated/server context.
- **Important symbols/config:**
  - `EServerMode` auth/security modes.
  - `SteamGameServer_Init`, getters (`SteamGameServer()`, `SteamMasterServerUpdater()`), callback macro for game-server context.
  - Safe-context variant `CSteamGameServerAPIContext` under `VERSION_SAFE_STEAM_API_INTERFACES`.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- **Integration role:** Entry point for server process initialization and callback pumping.
- **Risks:** Misconfigured ports/modes lead to auth or listing failures; global `g_pSteamClientGameServer` dependence in safe path.
- **Study notes:** Read with `isteamgameserver.h` + `isteammasterserverupdater.h` for complete server startup model.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/steamclientpublic.h`
- **Purpose:** Core shared public type system and enums for Steam client/server API contracts.
- **Important symbols/config:**
  - Large enum catalog: `EResult`, auth/session enums, account/universe enums, chat/notification enums.
  - `CSteamID` bitfield representation and validation logic.
  - `CGameID` packed representation for app/mod/shortcut/P2P IDs.
  - Query-port constants and assorted typedefs.
- **Dependencies:** Includes `steamtypes.h`; intentionally minimizes additional includes.
- **Integration role:** Foundational semantic layer used by nearly every interface header.
- **Risks:** Bitfield/packing assumptions are ABI-sensitive; legacy constructors/parsers and hidden overload traps require care.
- **Study notes:** Essential reference for interpreting callback payload fields and ID validity checks.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_107/steamtypes.h`
- **Purpose:** Platform-portable primitive type definitions and baseline Steam scalar aliases.
- **Important symbols/config:**
  - Fixed-width integer typedefs across Win32/non-Windows.
  - `AppId_t`, `DepotId_t`, `PackageId_t`, `RTime32`, `SteamAPICall_t`, invalid constants.
  - POSIX/GCC detection and `X64BITS` branch for pointer-sized ints.
- **Dependencies:** Standalone low-level header, included everywhere.
- **Integration role:** ABI foundation for all higher headers.
- **Risks:** Old compiler/platform assumptions (GCC 4 era, manual typedefs) may conflict with modern toolchains if mixed with standard `<cstdint>` conventions.
- **Study notes:** Treat as immutable ABI layer when reviewing compatibility patches.

