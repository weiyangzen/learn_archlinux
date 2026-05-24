# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteammasterserverupdater.h

Source group: `group-017993-929f4e1631c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteamapps.h`
- **Purpose:** Minimal app-ownership and DLC-status interface for client-side entitlement checks.
- **Important symbols/configuration:** `ISteamApps`, `BIsSubscribed*` methods, `BIsDlcInstalled`, `STEAMAPPS_INTERFACE_VERSION003`, callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** Uses `AppId_t` and callback base constants defined elsewhere (`steamtypes.h`, `isteamclient.h` enum block).
- **Integration role:** Queried through `ISteamClient::GetISteamApps(...)` or `SteamApps()` wrapper; often gates features/content unlock paths.
- **Risks:** Boolean-only API can hide reason for failure (offline vs not owned). DLC status may be stale until callbacks processed.
- **Study notes:** Track callback ID family alignment with `k_iSteamAppsCallbacks=1000` in `isteamclient.h`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteamclient.h`
- **Purpose:** Root factory/transport interface to Steam client IPC and versioned sub-interfaces.
- **Important symbols/configuration:** `HSteamPipe`, `HSteamUser`, `ISteamClient` methods (`CreateSteamPipe`, `ConnectToGlobalUser`, `GetISteam*`), `STEAMCLIENT_INTERFACE_VERSION "SteamClient008"`, callback base ID enums (`k_iSteamUserCallbacks`, etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward declares all major interfaces.
- **Integration role:** Central entrypoint used by `steam_api.h`/`steam_gameserver.h` context initializers to bind concrete interface versions.
- **Risks:** Incorrect `pchVersion` strings return null interfaces; mishandled user/pipe lifecycle causes invalid handles and callback routing issues.
- **Study notes:** Callback ID namespace is globally coordinated here; all callback structs in other headers depend on these bases.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteamfriends.h`
- **Purpose:** Friends/persona/group presence, overlay invocation, and related social callbacks.
- **Important symbols/configuration:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends005"`, callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, join-request structs).
- **Dependencies:** Includes `isteamclient.h` and `steamclientpublic.h` for IDs/types (`CSteamID`, `AppId_t`).
- **Integration role:** Supplies identity/presence data used by matchmaking UI and lobby member display.
- **Risks:** Returned `const char*` buffers are transient; async persona propagation means stale/unknown names early in sessions.
- **Study notes:** Overlay entrypoints are stringly-typed (`"Friends"`, `"chat"`, etc.), so invalid strings fail silently at runtime.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteamgameserver.h`
- **Purpose:** Dedicated/listen server auth, policy, player validation, and server status reporting API.
- **Important symbols/configuration:** `ISteamGameServer`, auth flow (`SendUserConnectAndAuthenticate`, `BUpdateUserData`), server metadata (`BSetServerType`, `UpdateServerStatus`), flags (`k_unServerFlag*`), interface version `"SteamGameServer008"`, callbacks (`GSClientApprove_t`, `GSClientDeny_t`, etc.).
- **Dependencies:** `isteamclient.h` for shared types/enums (`CSteamID`, `EResult`, `EDenyReason`).
- **Integration role:** Server-side counterpart to `ISteamUser` auth ticket workflow; feeds master server browser presence.
- **Risks:** Auth is async; allowing player before `GSClientApprove_t` can create security gaps. Port/IP config mistakes break discoverability.
- **Study notes:** Note callback ID anomaly: `GSPolicyResponse_t` uses `k_iSteamUserCallbacks + 15`, not game-server base.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteammasterserverupdater.h`
- **Purpose:** Advertises game servers to Steam master servers and handles heartbeat/query protocol.
- **Important symbols/configuration:** `ISteamMasterServerUpdater`, `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, packet bridge APIs (`HandleIncomingPacket`, `GetNextOutgoingPacket`), `"SteamMasterServerUpdater001"`.
- **Dependencies:** `isteamclient.h` for core numeric types.
- **Integration role:** Used by servers (directly or via engine wrapper) to appear in browser lists and publish rule key/values.
- **Risks:** In GameSocketShare mode, incorrect packet routing/order can starve updater traffic; stale key/value state if not cleared.
- **Study notes:** Requires per-frame outgoing packet drain loop until 0-length return.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteammatchmaking.h`
- **Purpose:** Client matchmaking: favorites/history, lobby creation/join/data/chat, and server list/query interfaces.
- **Important symbols/configuration:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, `ELobbyType`, `ELobbyComparison`, callback interfaces (`ISteamMatchmaking*Response`), many callback structs (`LobbyEnter_t`, `LobbyCreated_t`, etc.), interface versions `"SteamMatchMaking006"` and `"SteamMatchMakingServers001"`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Bridges social layer (`ISteamFriends`) and backend discovery; supplies async lobby/server browsing core.
- **Risks:** Heavy async/callback complexity; failure to cancel outstanding queries before object destruction risks use-after-free (explicitly warned in comments).
- **Study notes:** Filters reset every `RequestLobbyList()` call; code must rebuild filters per request.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteamnetworking.h`
- **Purpose:** Legacy Steam socket abstraction for P2P/direct UDP messaging with NAT traversal assistance.
- **Important symbols/configuration:** `SNetSocket_t`, `SNetListenSocket_t`, `ESNetSocketState`, `ESNetSocketConnectionType`, `ISteamNetworking`, callback `SocketStatusCallback_t`, version `"SteamNetworking002"`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport layer for game data exchange tied to Steam identity and relay fallback.
- **Risks:** UDP packet-size guidance (~1200 bytes) must be respected; reliable mode can stall. Requires polling/read loops to avoid queue growth.
- **Study notes:** Socket lifecycle and state machine are callback-driven; interpret `m_eSNetSocketState` against enum for failure diagnostics.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteamremotestorage.h`
- **Purpose:** Basic cloud-save style file API with local cache abstraction.
- **Important symbols/configuration:** `ISteamRemoteStorage`, `FileWrite/FileRead/FileExists`, file iteration, `GetQuota`, interface version `"STEAMREMOTESTORAGE_INTERFACE_VERSION002"`.
- **Dependencies:** `isteamclient.h` for base types.
- **Integration role:** Accessed from `ISteamClient`/`SteamRemoteStorage()` for save/config synchronization.
- **Risks:** Case-insensitive filename canonicalization to lowercase can cause collisions for case-distinct naming schemes.
- **Study notes:** API is minimal and synchronous-looking; caller must handle conflict/version semantics externally.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteamuser.h`
- **Purpose:** Per-user identity/session state, auth tickets, voice capture/compression, and account-local paths.
- **Important symbols/configuration:** `ISteamUser`, `HSteamCall`, `CallbackMsg_t`, auth APIs (`GetAuthSessionTicket`, `BeginAuthSession`, `CancelAuthTicket`), version `"SteamUser012"`, connectivity/auth callbacks (`SteamServersDisconnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` plus shared enums/types from `steamclientpublic.h`.
- **Integration role:** Client-side source of auth blobs/tickets consumed by `ISteamGameServer`.
- **Risks:** Ticket/session lifecycle misuse can leak trust state (not ending sessions/canceling tickets). Voice APIs require continuous polling and buffer sizing discipline.
- **Study notes:** `InitiateGameConnection`/`TerminateGameConnection` are legacy but central in this SDK generation.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteamuserstats.h`
- **Purpose:** Stats, achievements, and leaderboard async API surface.
- **Important symbols/configuration:** `ISteamUserStats`, leaderboard handles (`SteamLeaderboard_t`, `SteamLeaderboardEntries_t`), enums for sort/display/request, `k_cchStatNameMax`, version `"STEAMUSERSTATS_INTERFACE_VERSION005"`, callbacks (`UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, etc.).
- **Dependencies:** `isteamclient.h` for core ids/callback bases.
- **Integration role:** Gameplay progression persistence and ranking integration; heavily call-result based (`SteamAPICall_t` + `CCallResult` pattern).
- **Risks:** Many operations async; consuming downloaded leaderboard entries after handle invalidation leads to bad reads. Detail count limits (`k_cLeaderboardDetailsMax`) must be enforced.
- **Study notes:** `RequestCurrentStats()` is prerequisite pattern before local stat reads/writes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/isteamutils.h`
- **Purpose:** User-independent utility API: timing, universe/location, images, async call inspection, overlay, IPC diagnostics.
- **Important symbols/configuration:** `ISteamUtils`, `ESteamAPICallFailure`, `SetWarningMessageHook`, `IsOverlayEnabled`, callbacks (`SteamAPICallCompleted_t`, `SteamShutdown_t`), version `"SteamUtils004"`.
- **Dependencies:** `isteamclient.h`; repeats warning hook typedef pattern.
- **Integration role:** Shared utility used by both game client and server wrappers; supports callback pump/perf metrics (`RunFrame`, `GetIPCCallCount`).
- **Risks:** Duplicated hook typedef across headers can cause confusion in mixed include ordering. `GetServerRealTime` documented as PST Unix-time wording may be misinterpreted.
- **Study notes:** `RunFrame` here overlaps with top-level `SteamAPI_RunCallbacks`; avoid double/incorrect pumping logic.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/matchmakingtypes.h`
- **Purpose:** Matchmaking/server-browser data structures and lightweight helpers.
- **Important symbols/configuration:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `EMatchMakingType`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C runtime headers (`stdio.h`, `string.h`), platform macro `_snprintf` remap on POSIX.
- **Integration role:** Shared payload and filtering types consumed by `ISteamMatchmakingServers` and related callbacks.
- **Risks:** `strncpy` without explicit null-termination after full-length input can leave unterminated buffers. `ToString()` uses rotating static buffers (not thread-safe).
- **Study notes:** `gameserveritem_t::GetName()` falls back to address string when server name not set, useful for UI defaults.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/steam_api.h`
- **Purpose:** Primary public client-side Steam API wrapper: init/shutdown, interface accessors, callback wiring templates.
- **Important symbols/configuration:** `S_API` export macro, `SteamAPI_Init/Shutdown`, `SteamUser()/SteamFriends()/...`, `SteamAPI_RunCallbacks`, `CCallbackBase`, templated `CCallResult` and `CCallback`, optional `VERSION_SAFE_STEAM_API_INTERFACES` + `CSteamAPIContext`.
- **Dependencies:** Includes all major interface headers.
- **Integration role:** Main integration surface used by games; abstracts `ISteamClient` plumbing and callback registration protocol.
- **Risks:** Callback object lifetime errors cause invalid callbacks; version-safe and non-version-safe paths must not be mixed incorrectly across modules.
- **Study notes:** `CSteamAPIContext::Init()` shows canonical interface acquisition order and required version string constants.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/steam_gameserver.h`
- **Purpose:** Server-side Steam wrapper parallel to `steam_api.h` for dedicated/listen server runtime.
- **Important symbols/configuration:** `EServerMode`, `SteamGameServer_Init`, server interface getters (`SteamGameServer()`, `SteamMasterServerUpdater()`), callback macro `STEAM_GAMESERVER_CALLBACK`, optional `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- **Integration role:** Bootstraps server auth/presence/networking and callback pump (`SteamGameServer_RunCallbacks`).
- **Risks:** Wrong `EServerMode` choice can silently disable authentication/VAC or listing; global `g_pSteamClientGameServer` reliance in version-safe path can create init-order coupling.
- **Study notes:** Supports GameSocketShare through passthrough query port constant from master server updater header.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/steamclientpublic.h`
- **Purpose:** Core shared protocol/public types for Steam client API boundary (results, enums, IDs, ID classes).
- **Important symbols/configuration:** `EResult`, auth/deny enums, `EUniverse`, `EAccountType`, chat/notification enums, packed `CSteamID`, packed `CGameID`, constants (`k_unSteamAccountIDMask`, `QUERY_PORT_*`).
- **Dependencies:** `steamtypes.h`; optional behavior behind feature macros (`STEAM`, `CHECKSUM_CRC_H`, etc.).
- **Integration role:** Semantic backbone used by nearly every interface header; defines ID validity and conversion behavior.
- **Risks:** Bitfield/packing and platform/compiler differences can break ABI if pragmas/macros diverge. Some constructors intentionally hidden to prevent accidental `uint32`→`CSteamID` conversion.
- **Study notes:** `CSteamID::IsValid()` logic is worth memorizing for debugging invalid-account edge cases.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_104/steamtypes.h`
- **Purpose:** Fundamental cross-platform primitive typedefs and Steam-wide scalar handles/constants.
- **Important symbols/configuration:** integer typedefs (`int32`, `uint64`, etc.), pointer-sized types (`intp`, `uintp`), `AppId_t`, `PackageId_t`, `SteamAPICall_t`, POSIX detection macro.
- **Dependencies:** None external beyond compiler/platform predefs.
- **Integration role:** Lowest-level type base for all SDK headers; enforces stable wire/ABI sizes.
- **Risks:** Conditional platform typedefs can mismatch if compile flags/environment differ from assumptions (notably POSIX detection and 64-bit branches).
- **Study notes:** `k_uAppIdInvalid = 0x0` differs from many APIs that use `-1` sentinel; avoid generic invalid-ID assumptions.

