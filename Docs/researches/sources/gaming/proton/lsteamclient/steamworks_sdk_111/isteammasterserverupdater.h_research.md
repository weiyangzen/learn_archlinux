# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteammasterserverupdater.h

Source group: `group-018000-985e20c4e34b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamapps.h`
- **Purpose:** Minimal app-ownership surface (subscription state, language, DLC ownership/install state).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION003"`, callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** Uses `AppId_t` and callback base IDs defined elsewhere (`steamtypes.h` / `isteamclient.h` path).
- **Integration role:** Consumed by game code for entitlement gates and DLC unlock flow; pairs with callback pump (`SteamAPI_RunCallbacks`).
- **Risks:** `const char*` return lifetimes are not stable across calls; DLC checks can be stale if callbacks are not pumped.
- **Study notes:** Treat this as a tiny ABI contract; version string must match exactly when fetched via `ISteamClient`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamclient.h`
- **Purpose:** Root factory/router for Steam interfaces; owns user/pipe handles and interface-version dispatch.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION` = `"SteamClient009"`, callback domain bases (`k_iSteam*Callbacks` enums).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all sub-interfaces.
- **Integration role:** Core bridge used by `steam_api.h`/`steam_gameserver.h` contexts to retrieve typed interfaces by version string.
- **Risks:** Handle lifecycle mistakes (`CreateSteamPipe`/`BReleaseSteamPipe`, `CreateLocalUser`/`ReleaseUser`) can invalidate all downstream interfaces; wrong version string returns null/incorrect interface.
- **Study notes:** Callback-ID base enums are globally important; all callback structs in other headers are offset from these constants.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamfriends.h`
- **Purpose:** Friend graph, persona/presence, clan/source membership, and overlay activation APIs.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `FriendGameInfo_t`, `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION` = `"SteamFriends007"`, callbacks like `PersonaStateChange_t`, `GameOverlayActivated_t`, `AvatarImageLoaded_t`.
- **Dependencies:** Includes `isteamclient.h` and `steamclientpublic.h`; uses `CSteamID`, `CGameID`, `AppId_t`, `EChatEntryType`.
- **Integration role:** Works with matchmaking/lobbies and UI overlay workflows; avatar handles consumed via `ISteamUtils::GetImageRGBA`.
- **Risks:** Persona/avatar data is asynchronous; callback pumping required. Returned `const char*` pointers should not be cached long-term.
- **Study notes:** Overlay entrypoints are stringly-typed (`"Friends"`, `"steamid"`, etc.); typo/invalid token handling is implicit.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamgamecoordinator.h`
- **Purpose:** Low-level message queue API between game and Steam Game Coordinator service.
- **Important symbols/config:** `EGCResults`, `ISteamGameCoordinator`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION` = `"SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** Includes `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`; callback base uses `k_iSteamGameCoordinatorCallbacks`.
- **Integration role:** Transport for game-specific protobuf/binary GC traffic (send/poll/retrieve).
- **Risks:** `RetrieveMessage` with undersized buffer returns `k_EGCResultBufferTooSmall` and leaves queue head intact; consumer must retry correctly to avoid live-lock.
- **Study notes:** This API is queue-driven, not stream-driven; caller defines message framing by `unMsgType`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamgameserver.h`
- **Purpose:** Server-side auth, listing/status reporting, player entitlement checks, and VAC/security state.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION` = `"SteamGameServer010"`, server flags (`k_unServerFlag*`), callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** Includes `isteamclient.h`; uses many types from `steamclientpublic.h` (`EResult`, `EDenyReason`, `EUserHasLicenseForAppResult`).
- **Integration role:** Backend-facing control plane for dedicated/listed servers; coupled with `steam_gameserver.h` init wrapper.
- **Risks:** Auth is async after `SendUserConnectAndAuthenticate`; must wait for approve/deny callbacks. Misconfigured flags (`Private`, `Secure`) materially change listing and auth behavior.
- **Study notes:** Comments indicate historical API awkwardness around `BSetServerType`; initialization path conventions matter.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of user stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION` = `"SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** Includes `isteamclient.h`; uses `SteamAPICall_t`, `CSteamID`, `EResult`.
- **Integration role:** Lets trusted/official game servers mutate player progression within Steam constraints.
- **Risks:** Update permissions are backend-controlled (official server IP ranges); writes can be rejected with `k_EResultInvalidParam`, requiring reconciliation.
- **Study notes:** Unload callback uses `k_iSteamUserStatsCallbacks + 8` domain, so callback routing must handle cross-domain expectations.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamgamestats.h`
- **Purpose:** Session/row telemetry API for gameplay stats ingestion.
- **Important symbols/config:** `ISteamGameStats`, `STEAMGAMESTATS_INTERFACE_VERSION` = `"SteamGameStats001"`, account type enum `EGameStatsAccountType`, callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** Includes `isteamclient.h`; uses `RTime32`, `SteamAPICall_t`, `EResult`.
- **Integration role:** Higher-granularity analytics path distinct from user achievement/stat APIs.
- **Risks:** Mixed async/sync API surface (session open/close async, row ops sync) can cause ordering bugs; typoed method name `AddRowAtributeString` is part of ABI and must be called exactly.
- **Study notes:** Appears legacy and niche; valuable for understanding older Steam telemetry contracts.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteammasterserverupdater.h`
- **Purpose:** Master-server heartbeat/listing control, including GameSocketShare mode.
- **Important symbols/config:** `ISteamMasterServerUpdater`, `STEAMMASTERSERVERUPDATER_INTERFACE_VERSION` = `"SteamMasterServerUpdater001"`, `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- **Dependencies:** Includes `isteamclient.h`; relies on host-order IP/port comments and UDP packet pump semantics.
- **Integration role:** Dedicated server discoverability path for server browsers and matchmaking.
- **Risks:** In GameSocketShare mode, caller must correctly route `0xFFFFFFFF` packets and drain `GetNextOutgoingPacket()` each frame; otherwise listing can silently fail.
- **Study notes:** Key/value rule data here aligns with `ISteamMatchmakingServers::ServerRules` query responses.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteammatchmaking.h`
- **Purpose:** Client matchmaking and lobby management plus server-list query interfaces/callback contracts.
- **Important symbols/config:** `ISteamMatchmaking` (`"SteamMatchMaking008"`), `ISteamMatchmakingServers` (`"SteamMatchMakingServers002"`), lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), many callbacks (`LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyMatchList_t`, etc.).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Central multiplayer discovery layer linking friends, lobbies, and server browser flows.
- **Risks:** Heavy async model and callback-object lifetime hazards; comments explicitly warn to call `CancelQuery`/`CancelServerQuery` before destroying handlers to avoid crashes.
- **Study notes:** Lobby filters are reset per `RequestLobbyList()` call; must reapply each request.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamnetworking.h`
- **Purpose:** P2P transport plus older socket-style API for client/server data exchange.
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles/types, `ISteamNetworking`, `STEAMNETWORKING_INTERFACE_VERSION` = `"SteamNetworking004"`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; uses `CSteamID`.
- **Integration role:** Real-time networking path for Steam-mediated NAT traversal and relay fallback.
- **Risks:** Packet-size limits (~1200 bytes) and virtual-port routing mistakes can drop/truncate traffic; session requests must be accepted (or implicitly accepted by outbound send); legacy socket API is marked for eventual removal.
- **Study notes:** Useful distinction: sessionless P2P APIs are preferred; socket APIs are compatibility layer.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamremotestorage.h`
- **Purpose:** Basic cloud save/file cache API.
- **Important symbols/config:** `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION` = `"STEAMREMOTESTORAGE_INTERFACE_VERSION002"`, file ops + quota ops.
- **Dependencies:** Includes `isteamclient.h`; uses `int32` sizes.
- **Integration role:** Client persistence sync for saves/config data.
- **Risks:** Filenames are normalized to lowercase (case-insensitive); callers depending on case-preserving behavior will miscompare names.
- **Study notes:** This version is intentionally minimal (no richer file-sharing/UGC surface shown here).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamuser.h`
- **Purpose:** Per-user identity/session state, auth tickets/sessions, voice capture, and encrypted app tickets.
- **Important symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION` = `"SteamUser014"`, callback structs (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `EncryptedAppTicketResponse_t`, etc.), `CallbackMsg_t`, `HSteamCall`.
- **Dependencies:** Includes `isteamclient.h`; uses many shared enums/types from `steamclientpublic.h`.
- **Integration role:** Entry point for client authentication handshake with game servers and account-level capabilities.
- **Risks:** Ticket/session lifecycle is easy to misuse (`GetAuthSessionTicket`/`BeginAuthSession`/`EndAuthSession`/`CancelAuthTicket`); voice API drops unread data if not polled frequently.
- **Study notes:** `InitiateGameConnection` and server-side `SendUserConnectAndAuthenticate` form a paired protocol boundary.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamuserstats.h`
- **Purpose:** User stats, achievements, leaderboard CRUD/query APIs.
- **Important symbols/config:** `ISteamUserStats`, name/detail limits (`k_cchStatNameMax`, `k_cLeaderboardDetailsMax`), leaderboard enums/types, interface version `"STEAMUSERSTATS_INTERFACE_VERSION007"`, callbacks `UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, etc.
- **Dependencies:** Includes `isteamclient.h`; uses `CSteamID`, `EResult`, `SteamAPICall_t`.
- **Integration role:** Progression and ranking subsystem tied to Steam backend.
- **Risks:** Must call `RequestCurrentStats` before local stat operations; async call results require proper callback/callresult wiring; downloaded leaderboard entry handles are temporary.
- **Study notes:** Callback slot `k_iSteamUserStatsCallbacks + 10` is reserved externally, signaling ABI coordination with other headers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/isteamutils.h`
- **Purpose:** Process/global utilities (time, region, images, overlay status, async call inspection, file signature checks).
- **Important symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, `ECheckFileSignature`, interface version `"SteamUtils005"`, callbacks like `SteamAPICallCompleted_t`, `CheckFileSignature_t`.
- **Dependencies:** Includes `isteamclient.h`; shares warning-hook typedef with client surface.
- **Integration role:** Common helper service used by many systems (overlay, callback result polling, telemetry timing).
- **Risks:** Overlay integration in event-driven render loops requires `BOverlayNeedsPresent`; API-call failure handling needs explicit reason checks to distinguish network vs invalid-handle vs callback mismatch.
- **Study notes:** `GetServerRealTime` explicitly documented as PST-based Unix seconds in this SDK vintage.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/matchmakingtypes.h`
- **Purpose:** Shared data types for matchmaking/server browser (`MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`).
- **Important symbols/config:** `EMatchMakingServerResponse`, address helpers (`GetConnectionAddressString`, `GetQueryAddressString`), server item metadata fields.
- **Dependencies:** C stdlib includes; optional `NETADR_H`; relies on `CSteamID`.
- **Integration role:** Data carrier types consumed by `ISteamMatchmakingServers` callbacks and query results.
- **Risks:** `strncpy` usage may omit null-termination on max-length inputs; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe, pointer invalidation after subsequent calls).
- **Study notes:** `gameserveritem_t::GetName()` falls back to IP:port when no server name is set.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/steam_api.h`
- **Purpose:** Public entrypoint/wrapper layer for Steam client APIs, init/shutdown, callback registration, and helper templates.
- **Important symbols/config:** Export macro `S_API`, `SteamAPI_Init/Shutdown/RunCallbacks`, interface getters (`SteamUser()`, etc.), `CCallbackBase`, `CCallResult`, `CCallback`, optional `VERSION_SAFE_STEAM_API_INTERFACES` + `CSteamAPIContext`.
- **Dependencies:** Aggregates major interface headers.
- **Integration role:** Main ABI boundary most games include; hides `ISteamClient` version plumbing unless using version-safe mode.
- **Risks:** Callback object lifetime bugs cause stale registrations; API intentionally avoids virtual destructors on exported callback base for ABI reasons.
- **Study notes:** Version-safe mode inlines interface-version strings per module, preventing cross-module mismatch when DLL updates.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/steam_gameserver.h`
- **Purpose:** Server-side bootstrap/wrappers parallel to `steam_api.h`.
- **Important symbols/config:** `EServerMode`, `SteamGameServer_Init*`, getters (`SteamGameServer()`, `SteamMasterServerUpdater()`, etc.), `STEAM_GAMESERVER_CALLBACK` macro, optional `CSteamGameServerAPIContext`.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- **Integration role:** Canonical startup + callback loop for dedicated servers.
- **Risks:** Wrong init parameters (ports/mode/query socket share) can break authentication/listing; callback pumping (`SteamGameServer_RunCallbacks`) is mandatory for async operations.
- **Study notes:** Mirrors client version-safe context pattern but routes through `g_pSteamClientGameServer`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/steamclientpublic.h`
- **Purpose:** Shared public protocol/types header: result enums, auth enums, `CSteamID`, `CGameID`, chat/account constants, overlay positions.
- **Important symbols/config:** `EResult`, `EVoiceResult`, `EDenyReason`, `EAuthSessionResponse`, `EUniverse`, `EAccountType`, `EChatEntryType`, `CSteamID`, `CGameID`.
- **Dependencies:** Includes `steamtypes.h`; mostly self-contained portability/ABI primitives.
- **Integration role:** Foundation for almost every other Steamworks header in this group.
- **Risks:** Bitfield layout/endian assumptions in ID unions are ABI-sensitive; account-instance validity constraints are easy to violate when constructing IDs manually.
- **Study notes:** Contains legacy compatibility IDs (`k_steamIDOutofDateGS`, `k_steamIDLanModeGS`, etc.) useful for interpreting edge cases in old server auth flows.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/steamencryptedappticket.h`
- **Purpose:** C helpers to decrypt and inspect encrypted app tickets from `ISteamUser`.
- **Important symbols/config:** `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`, APIs like `SteamEncryptedAppTicket_BDecryptTicket`, `_BIsTicketForApp`, `_GetTicketSteamID`, `_BUserOwnsAppInTicket`.
- **Dependencies:** Includes `steam_api.h`; relies on `AppId_t`, `CSteamID`, `RTime32`.
- **Integration role:** Post-auth utility path for trusted backend/client validation of app ticket payloads.
- **Risks:** Callers must provide correctly sized buffers and key material; accessors are only valid after successful decrypt.
- **Study notes:** Header snippet has no include guard, so include discipline matters in large translation units.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_111/steamtypes.h`
- **Purpose:** Fundamental fixed-width types and core IDs/constants used by all SDK headers.
- **Important symbols/config:** `int8/16/32/64`, `uint*`, `intp/uintp`, `AppId_t`, `DepotId_t`, `PackageId_t`, `RTime32`, `SteamAPICall_t`, platform macros (`POSIX`, `X64BITS`, `VALVE_BIG_ENDIAN`).
- **Dependencies:** Standalone base header, no Steam higher-level includes.
- **Integration role:** Lowest-level ABI substrate for cross-platform compatibility.
- **Risks:** Compiler/platform assumptions are baked in (e.g., GCC gating, type sizes); duplicate/conditional `uint8` typedef patterns can collide in nonstandard include orders.
- **Study notes:** Many “baked into client messages/interfaces” comments indicate these typedef widths are protocol-critical and must not be changed.

