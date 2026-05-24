# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteammasterserverupdater.h

Source group: `group-018011-9ff1659bda72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamapps.h`
- **Purpose:** App/license surface for current user: subscription state, DLC ownership/install, language, purchase time.
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION004`, `DlcInstalled_t`, `ERegisterActivactionCodeResult`, `RegisterActivationCodeResponse_t` (`_PS3`).
- **Dependencies:** Uses `AppId_t`, callback base IDs from `isteamclient.h` (`k_iSteamAppsCallbacks`).
- **Integration role:** Game gates content/features (DLC, free weekend, locale) and reacts to DLC install callback.
- **Risks:** Pointer-returned strings are owned by Steam; DLC index bounds must match `GetDLCCount`; free-weekend semantics are easy to misuse; typo in enum name (`Activaction`) is ABI-visible.
- **Study notes:** Track asynchronous activation-code flow on PS3 and how DLC install triggers downstream asset loading.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamappticket.h`
- **Purpose:** Private-style interface exposing ownership ticket blob + offsets for appid/steamid/signature.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for fixed-size integer types.
- **Integration role:** DRM/ownership verification layer can parse signed ticket data without full raw format coupling.
- **Risks:** Caller-managed buffer and index outputs are error-prone; interface assumes implicit field sizes (uint32 appid/uint64 steamid).
- **Study notes:** Document expected buffer sizing and verification path where signature slice is consumed.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamclient.h`
- **Purpose:** Root factory/interface broker for Steam client pipes/users and all subsystem interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION` (`SteamClient012`), callback ID ranges (`k_iSteam*Callbacks` enums).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, forward declarations for all major interfaces.
- **Integration role:** Central handshake for initialization and per-interface version negotiation (`GetISteam*` with version string).
- **Risks:** Pipe/user lifecycle misuse can leak or invalidate interfaces; wrong version string returns null; per-frame callback/run responsibilities can be duplicated or omitted.
- **Study notes:** Map all callback base constants to structs in other headers to understand event routing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamfriends.h`
- **Purpose:** Friends/social graph, persona state, overlay actions, clan/lobby chat, rich presence, avatars.
- **Important symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION` (`SteamFriends011`), enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `AppId_t`, `EChatEntryType`.
- **Integration role:** Social UX backbone for presence, invitations, join flows, overlay navigation, clan chat.
- **Risks:** Heavy async behavior (names/avatars/presence not immediate); many APIs only valid in specific membership contexts; chat/intercept features can affect moderation/privacy expectations.
- **Study notes:** Trace which callbacks correspond to each mutating call (`RequestUserInformation`, `RequestClanOfficerList`, invites, chat joins).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamgamecoordinator.h`
- **Purpose:** Message queue interface to per-app Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION` (`SteamGameCoordinator001`), callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** App-specific protocol transport for economy/match/session backend messages.
- **Risks:** Buffer sizing on `RetrieveMessage`; queue head is retained on small buffer; app must define/validate message type IDs.
- **Study notes:** Capture expected polling pattern: callback signals availability, then drain queue until `k_EGCResultNoMessage`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamgameserver.h`
- **Purpose:** Dedicated/server-side Steam interface: login, server metadata, player auth, heartbeats, reputation.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION` (`SteamGameServer011`), server flags (`k_unServerFlag*`), many callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.), `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- **Dependencies:** `isteamclient.h`; shared enums/types from `steamclientpublic.h`.
- **Integration role:** Authoritative server identity + authentication path connecting game clients, master server listing, VAC/security state.
- **Risks:** Old vs new auth APIs explicitly must not be mixed; ordering constraints before `LogOn`; GameSocketShare requires strict packet pump discipline.
- **Study notes:** Model exact auth lifecycle: client ticket -> `SendUserConnectAndAuthenticate` -> approve/deny callbacks -> `BUpdateUserData`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamgameserverstats.h`
- **Purpose:** Server-authoritative writes/reads of player stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, relies on `CSteamID`, `EResult`, `SteamAPICall_t`.
- **Integration role:** Lets approved official servers mutate selected stats and persist them through Steam backend.
- **Risks:** Write permissions are constrained to approved servers/stat definitions; async call-result handling required; stale stats require re-request.
- **Study notes:** Compare semantics with client `ISteamUserStats` to avoid conflicting stat ownership assumptions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamgamestats.h`
- **Purpose:** Session/telemetry-style gameplay stats API (session attributes + row/table detail commits).
- **Important symbols/config:** `ISteamGameStats`, `STEAMGAMESTATS_INTERFACE_VERSION001`, `EGameStatsAccountType`, callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Structured event/session recording channel distinct from achievement/stat counters.
- **Risks:** API appears low-level and legacy; typo `AddRowAtributeString` is ABI-significant; commit discipline (`CommitRow`, `CommitOutstandingRows`) needed to avoid data loss.
- **Study notes:** Identify if this interface is still used in repo runtime path or retained only for legacy compatibility.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamhttp.h`
- **Purpose:** Steam-managed HTTP request/response API.
- **Important symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `STEAMHTTP_INTERFACE_VERSION001`, callback `HTTPRequestCompleted_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Backend communication path integrated with Steam callback system and offline-cache behavior.
- **Risks:** Handle lifecycle leaks if `ReleaseHTTPRequest` omitted; response body/header require two-step size/query calls; comments note historical http/https wording inconsistencies.
- **Study notes:** Verify queue control (`DeferHTTPRequest`, `PrioritizeHTTPRequest`) use in latency-sensitive code.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteammasterserverupdater.h`
- **Purpose:** Explicitly retired header.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable by design.
- **Integration role:** Build-time guard preventing accidental inclusion.
- **Risks:** Any transitive include will hard-fail compilation.
- **Study notes:** Confirm no repo include paths still reference this file.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteammatchmaking.h`
- **Purpose:** Lobby/favorites APIs plus server browser query interfaces and callbacks.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, `STEAMMATCHMAKING_INTERFACE_VERSION` (`SteamMatchMaking009`), `STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION` (`SteamMatchMakingServers002`), lobby enums/filters/callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery and pre-game coordination (lobbies, invites, metadata, chat, server lists).
- **Risks:** Async-heavy API with many ownership/lifetime expectations for callback receivers; must cancel outstanding queries before object teardown to avoid callback into freed memory.
- **Study notes:** Separate “lobby metadata” and “server list query” subsystems mentally; they share header but have different callback models.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamnetworking.h`
- **Purpose:** P2P packet/session APIs plus older socket-style networking abstraction.
- **Important symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket types/states, `STEAMNETWORKING_INTERFACE_VERSION` (`SteamNetworking005`), callbacks (`P2PSessionRequest_t`, etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport layer for client-client or client-server traffic via Steam NAT traversal/relay.
- **Risks:** Reliability mode misuse can cause latency/stalls; packet size limits; deprecated socket-style APIs increase maintenance risk; session acceptance flow required for inbound packets.
- **Study notes:** Document channel usage conventions (`nChannel`) to avoid protocol collisions across gameplay systems.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only overlay render host contract between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, color extraction macros, `EOverlayGradientDirection`.
- **Dependencies:** `cell/pad.h` (PS3 SDK), PS3-specific types (`DWORD`, `CellPadData`).
- **Integration role:** Game provides drawing/texture upload primitives; Steam calls back to render overlay and process controller input.
- **Risks:** Platform-locked and easy to bit-rot; texture lifetime rules are strict (“must not evict” once uploaded).
- **Study notes:** If building non-PS3 paths, confirm preprocessor isolation prevents accidental compilation linkage issues.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs and early Workshop/published-file APIs.
- **Important symbols/config:** `ISteamRemoteStorage`, `UGCHandle_t`, `PublishedFileId_t`, `RemoteStorageUpdatePublishedFileRequest_t`, `ERemoteStoragePlatform`, `STEAMREMOTESTORAGE_INTERFACE_VERSION005`, many result callbacks.
- **Dependencies:** `isteamclient.h`; uses shared `EResult`, `CSteamID`.
- **Integration role:** Save/config cloud sync plus UGC publish/subscribe/download workflows.
- **Risks:** Filename canonicalization to lowercase can surprise callers; many operations async with pagination; PS3/server-only sync methods diverge from PC behavior.
- **Study notes:** Distinguish legacy `PublishFile`/`PublishWorkshopFile` era from newer UGC APIs in later SDKs when comparing behavior.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots in Steam library and hook screenshot hotkey flow.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, `k_ScreenshotThumbWidth`, `STEAMSCREENSHOTS_INTERFACE_VERSION001`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** In-game screenshot capture integration with Steam overlay/UI and metadata tagging.
- **Risks:** Thumbnail width constraint; handle validity limited to process lifetime; hook mode requires game to fulfill capture requests.
- **Study notes:** Verify capture format assumptions (raw RGB for `WriteScreenshot`, image-file formats for library import).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamuser.h`
- **Purpose:** Per-user identity/session/auth, voice capture, auth tickets, encrypted app tickets.
- **Important symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION` (`SteamUser016`), `CallbackMsg_t`, connection/auth callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared types/enums.
- **Integration role:** Core user endpoint for login state, multiplayer auth handshakes, and account-scoped operations.
- **Risks:** Auth handshake ordering is strict; voice APIs are frame-driven and lossy if unread; PS3 login/linking flows add complex platform branches.
- **Study notes:** Keep clear distinction between legacy `InitiateGameConnection` path and modern session ticket path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamuserstats.h`
- **Purpose:** Client stats/achievements plus leaderboards and global stats.
- **Important symbols/config:** `ISteamUserStats`, `LeaderboardEntry_t`, leaderboard handle types, `STEAMUSERSTATS_INTERFACE_VERSION010`, extensive callback/result structs.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (UGC handle linkage).
- **Integration role:** Progression/state persistence and ranking features for client-facing game systems.
- **Risks:** Async sequencing critical (`RequestCurrentStats` before reads/writes); leaderboard entry handles are transient; callback ID collision risk visible here (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12` in this header).
- **Study notes:** Validate how this SDK version handles callback demux for the duplicated callback constant.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/isteamutils.h`
- **Purpose:** Cross-cutting utility API (time, country, images, overlay state, async call plumbing, signature check).
- **Important symbols/config:** `ISteamUtils`, `ESTeamAPICallFailure`, `ECheckFileSignature`, `STEAMUTILS_INTERFACE_VERSION005`, callbacks (`SteamAPICallCompleted_t`, `SteamShutdown_t`, etc.).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Shared helper layer used by many subsystems for callback polling and environment signals.
- **Risks:** Misusing async result APIs with wrong callback types yields `k_ESteamAPICallFailureMismatchedCallback`; overlay present requirements can break event-driven render loops.
- **Study notes:** Track where code uses both `ISteamClient::RunFrame` and `ISteamUtils::RunFrame` to avoid redundant pumping assumptions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/matchmakingtypes.h`
- **Purpose:** Common matchmaking/server-browser data types and constants.
- **Important symbols/config:** server field max constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** `<stdio.h>`, `<string.h>`, optional `NETADR_H`; relies on Steam scalar types/CSteamID from broader include context.
- **Integration role:** Shared payload/record shapes for `ISteamMatchmakingServers` queries and server metadata.
- **Risks:** Static rotating buffers in `servernetadr_t::ToString` are not thread-safe; C-string truncation semantics are intentional but can silently clip metadata.
- **Study notes:** Treat these fixed-size constants as ABI contracts; changing them breaks compatibility.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/steam_api.h`
- **Purpose:** Public Steam client API entrypoint, exports, init/shutdown, callback helper templates.
- **Important symbols/config:** `S_API` export macro logic, `SteamAPI_Init/Shutdown`, accessors (`SteamUser()`, etc.), callback infra (`CCallbackBase`, `CCallback`, `CCallResult`), optional `VERSION_SAFE_STEAM_API_INTERFACES` contexts.
- **Dependencies:** Aggregates most interface headers; PS3 conditional includes.
- **Integration role:** Primary integration boundary for games; wraps `ISteamClient` acquisition and event/call-result registration.
- **Risks:** ABI-sensitive template/callback patterns (no virtual dtor by design); incorrect registration/unregistration causes dangling callbacks; version-safe and non-version-safe paths must not be mixed casually.
- **Study notes:** Understand lifecycle of `CCallResult` (`Set`, auto-unregister) and callback flagging (`k_ECallbackFlagsGameServer`) for debugging callback dispatch issues.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/steam_gameserver.h`
- **Purpose:** Public game-server bootstrap API and server-side context wrappers.
- **Important symbols/config:** `SteamGameServer_Init` variants, `EServerMode`, accessors (`SteamGameServer()`, `SteamGameServerStats()`), `STEAM_GAMESERVER_CALLBACK` macro, version-safe `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- **Integration role:** Server executable entrypoint parallel to `steam_api.h` for clients.
- **Risks:** Init parameters/order critical (set fields, then logon); context `Init` has a likely copy-paste bug check (`if ( !m_pSteamGameServerStats )` after setting `m_pSteamHTTP`) that can mask HTTP init failures.
- **Study notes:** Compare server callback pump (`SteamGameServer_RunCallbacks`) usage against client callback loop to avoid missing server events.

