# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteammasterserverupdater.h

Source group: `group-018021-91b1033926f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamapps.h`
- Purpose: Declares `ISteamApps` for app entitlement/state queries (subscription, DLC, language, purchase timing, proof-of-purchase key).
- Important symbols/config: `k_cubAppProofOfPurchaseKeyMax=64`, `STEAMAPPS_INTERFACE_VERSION005`, callbacks `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `AppProofOfPurchaseKeyResponse_t`.
- Dependencies: Uses `AppId_t`, `SteamAPICall_t`, `EResult`, and callback-base IDs (`k_iSteamAppsCallbacks`) defined elsewhere.
- Integration role: Accessed through `ISteamClient::GetISteamApps` / `SteamApps()`; feeds launch-time gating, DLC UI/install control, and entitlement checks.
- Risks: Async contract for key/activation flows is easy to misuse; buffer sizing for DLC name/key outputs must be correct; enum name typo (`ERegisterActivactionCodeResult`) is ABI-visible and must be preserved.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamappticket.h`
- Purpose: Private/versioned interface for extracting structured offsets from signed app ownership tickets.
- Important symbols/config: `ISteamAppTicket::GetAppOwnershipTicketData(...)`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- Dependencies: Includes `steamtypes.h`; relies on implicit ticket layout assumptions (appid `uint32`, steamid `uint64`) noted in comments.
- Integration role: Used by DRM/ownership validation wrappers needing stronger proof than simple subscription checks.
- Risks: Caller must manage raw buffer size and offset outputs safely; implicit field-size assumptions can break if interface version changes.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamclient.h`
- Purpose: Core factory/broker interface to create pipes/users and fetch all Steam sub-interfaces.
- Important symbols/config: `HSteamPipe`, `HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`, callback ID ranges (`k_iSteam*Callbacks`), callback-description macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, etc.).
- Dependencies: `steamtypes.h`, `steamclientpublic.h`; forward declarations for all major interfaces.
- Integration role: Central entry for advanced version routing and multi-module interface negotiation beyond `SteamAPI_Init`.
- Risks: Pipe/user lifecycle errors (`CreateSteamPipe`/`ReleaseUser`/`BReleaseSteamPipe`) can invalidate all interface pointers; callback-ID collisions are catastrophic; macro-based callback reflection is brittle.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamfriends.h`
- Purpose: Friends/social graph, persona, overlay actions, clan chat, rich presence, follower APIs.
- Important symbols/config: `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends013"`, enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich-presence key/value limits, many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- Dependencies: Includes `isteamclient.h` and `steamclientpublic.h`; uses `CSteamID`, `AppId_t`, `EChatEntryType`, `SteamAPICall_t`.
- Integration role: Cross-cuts UI and multiplayer flows (invites, join requests, overlay navigation, presence-driven joining).
- Risks: Many APIs are async and stateful (stale persona/avatar until callbacks arrive); pointer-returned strings are non-owning/ephemeral; chat/lobby/clan membership assumptions can fail under racey join/leave events.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamgamecoordinator.h`
- Purpose: Thin message-queue API for app-specific Game Coordinator traffic.
- Important symbols/config: `ISteamGameCoordinator::{SendMessage,IsMessageAvailable,RetrieveMessage}`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t` and `GCMessageFailed_t`.
- Dependencies: `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- Integration role: Used by titles needing backend protocol exchange distinct from general Steam services.
- Risks: Manual message sizing/retrieval discipline required; queue head remains on `BufferTooSmall`, so buggy consumers can stall processing.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamgameserver.h`
- Purpose: Full server-side Steam integration: login, listing, auth, heartbeats, master-server packet sharing, reputation, clan association.
- Important symbols/config: `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`, `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, server flags (`k_unServerFlag*`), callback structs (`GSClientApprove_t`, `GSReputation_t`, etc.).
- Dependencies: Includes `isteamclient.h`; uses many shared enums/types (`CSteamID`, `EResult`, `EAuthSessionResponse`, etc.) from public headers.
- Integration role: Core dedicated-server control plane for authenticated player admission and discoverability.
- Risks: Mixing old/new auth APIs is explicitly disallowed; heartbeat/socket-share flow requires strict per-frame packet pumping; secure/private flags materially change auth behavior and exposure.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamgameserverstats.h`
- Purpose: Server-authoritative user stats/achievement read-modify-store APIs.
- Important symbols/config: `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `SteamAPICall_t`, `EResult`.
- Integration role: Lets official servers update permitted stats and achievements for connected players.
- Risks: Writes only succeed for whitelisted official servers/stat definitions; `k_EResultInvalidParam` requires caller-side resync logic.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamhttp.h`
- Purpose: Asynchronous HTTP request/response interface with per-request handles.
- Important symbols/config: `HTTPRequestHandle`, `INVALID_HTTPREQUEST_HANDLE`, `STEAMHTTP_INTERFACE_VERSION001`, completion callback `HTTPRequestCompleted_t`.
- Dependencies: `isteamclient.h`, `steamhttpenums.h`.
- Integration role: In-game client/server HTTP transport without external networking stack glue.
- Risks: Handle lifecycle is manual (`ReleaseHTTPRequest` required); response body/header access requires two-step size-query pattern; comments note offline-mode cache behavior and older protocol limitations.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteammasterserverupdater.h`
- Purpose: Explicitly deprecated/removed.
- Important symbols/config: Single `#error "This file isn't used any more"`.
- Dependencies: None usable.
- Integration role: Guardrail preventing accidental use of obsolete updater interface.
- Risks: Any include of this header hard-fails compilation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteammatchmaking.h`
- Purpose: Client matchmaking/lobby APIs plus server-browser query interfaces.
- Important symbols/config: `STEAMMATCHMAKING_INTERFACE_VERSION "SteamMatchMaking009"`, `STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION "SteamMatchMakingServers002"`, lobby enums/filters, callback interfaces (`ISteamMatchmakingServerListResponse`, etc.), callback structs (`LobbyEnter_t`, `LobbyMatchList_t`, ...).
- Dependencies: `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- Integration role: Main orchestration layer for lobby discovery/creation/chat and legacy server listing/ping/details.
- Risks: Async-heavy API with callback object lifetime hazards (explicit cancel/release required to avoid use-after-free); filter state resets on each lobby list request; multiple membership/owner race edge cases.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamnetworking.h`
- Purpose: P2P transport APIs plus older socket-style networking abstractions.
- Important symbols/config: `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, `SNetSocket_t`/`SNetListenSocket_t`, callbacks (`P2PSessionRequest_t`, `SocketStatusCallback_t`).
- Dependencies: `steamtypes.h`, `steamclientpublic.h`.
- Integration role: Supports NAT traversal/relay P2P and legacy packetized socket flows for client/server comms.
- Risks: Message size/ordering semantics vary by send mode; failing to accept/close sessions cleanly leaks resources and drops packets; legacy socket API is marked for eventual removal.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamps3overlayrenderer.h`
- Purpose: PS3-specific overlay render/input bridge between game engine and Steam overlay.
- Important symbols/config: `ISteamPS3OverlayRenderHost` draw/texture contract, `ISteamPS3OverlayRender` lifecycle/input APIs, color channel macros, gradient enum.
- Dependencies: `cell/pad.h` (PS3 SDK), PS3-only runtime context.
- Integration role: Game provides host renderer; Steam drives overlay rendering and input capture each frame.
- Risks: Texture lifetime contract is strict (must not evict uploaded textures unexpectedly); incorrect input handoff causes stuck controls/overlay conflicts.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamremotestorage.h`
- Purpose: Steam Cloud file APIs plus UGC/workshop publishing/subscription/voting flows.
- Important symbols/config: `k_unMaxCloudFileSize` (100MB), many handle typedefs (`UGCHandle_t`, `PublishedFileId_t`, etc.), `STEAMREMOTESTORAGE_INTERFACE_VERSION008`, large callback surface (`RemoteStorage*` structs).
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `AppId_t`, `EResult`, many workshop enums.
- Integration role: Persistence/sync layer and workshop content pipeline for games.
- Risks: Case-insensitive filenames can surprise cross-platform code; many APIs are async with paging limits (`k_unEnumeratePublishedFilesMaxResults=50`); PS3/server sync paths are conditional and behaviorally different.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamscreenshots.h`
- Purpose: Screenshot capture/import and tagging into Steam library.
- Important symbols/config: `ScreenshotHandle`, `STEAMSCREENSHOTS_INTERFACE_VERSION001`, limits (`k_nScreenshotMaxTaggedUsers`, `k_ScreenshotThumbWidth`), callbacks `ScreenshotReady_t`/`ScreenshotRequested_t`.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `EResult`.
- Integration role: Integrates game/overlay screenshot workflows and metadata tagging.
- Risks: If `HookScreenshots(true)` is enabled, game must service requests or user hotkey appears broken; thumbnail width/aspect constraints apply.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamuser.h`
- Purpose: Per-user identity/session/auth/voice/ticket APIs and connection-state callbacks.
- Important symbols/config: `STEAMUSER_INTERFACE_VERSION "SteamUser016"`, `CallbackMsg_t`, auth ticket/session methods, voice capture/decompress APIs, callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- Dependencies: Includes `isteamclient.h`; uses many shared auth/voice enums and `CSteamID`.
- Integration role: Foundation for login state, game-server handshake (`InitiateGameConnection`), and peer auth.
- Risks: Voice APIs require high-frequency polling and careful buffer sizing; auth ticket/session lifecycle mismatches can cause invalid-session errors; several PS3-specific login flows complicate portability.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamuserstats.h`
- Purpose: Client stats/achievements plus leaderboard/global-stat APIs.
- Important symbols/config: limits (`k_cchStatNameMax`, `k_cLeaderboardDetailsMax`), handles (`SteamLeaderboard_t`, `SteamLeaderboardEntries_t`), `STEAMUSERSTATS_INTERFACE_VERSION011`, callbacks (`UserStatsReceived_t`, `LeaderboardScoresDownloaded_t`, `GlobalStatsReceived_t`, etc.).
- Dependencies: `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t`).
- Integration role: Game progression and competitive ranking subsystem with async fetch/upload model.
- Risks: Requires `RequestCurrentStats` before most reads/writes; leaderboard entry handles are transient after iteration; callback ID collision present here (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`) and may reflect SDK-era quirk.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/isteamutils.h`
- Purpose: Process-wide utilities (time, country, images, battery, overlay state, async-call plumbing, gamepad text input).
- Important symbols/config: `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`, `ESteamAPICallFailure`, `EGamepadTextInput*`, callbacks (`SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, PS3-specific callbacks).
- Dependencies: Includes `isteamclient.h`; reuses `SteamAPIWarningMessageHook_t` signature.
- Integration role: Common helper interface used by UI, diagnostics, and callback polling loops.
- Risks: Misusing `GetAPICallResult` with wrong callback type yields explicit failure; overlay-present requirements can stall notifications in event-driven render loops.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/matchmakingtypes.h`
- Purpose: Shared data types/constants for matchmaking and server browser.
- Important symbols/config: max field sizes (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- Dependencies: C std headers and optional `NETADR_H`; uses `CSteamID`.
- Integration role: Value objects exchanged by `ISteamMatchmakingServers` queries and callbacks.
- Risks: Fixed-size C-string buffers demand truncation awareness; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/steam_api.h`
- Purpose: Public client-side Steam API entrypoint, exports, callback registration framework, and version-safe context wrappers.
- Important symbols/config: `S_API` export macro variants, lifecycle functions (`SteamAPI_Init`, `Shutdown`, `RunCallbacks`), interface getters (`SteamUser()`, etc.), callback helper templates (`CCallback`, `CCallResult`), optional `CSteamAPIContext`.
- Dependencies: Aggregates most interface headers; optional PS3 and breakpad symbols.
- Integration role: Primary façade used by game code; hides raw `ISteamClient` plumbing for common cases.
- Risks: Callback object lifetime/registration mistakes can crash; binary interface constraints (no virtual dtor) are intentional and brittle; `VERSION_SAFE_STEAM_API_INTERFACES` changes initialization/getter patterns and must be consistent across modules.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121/steam_gameserver.h`
- Purpose: Game-server-side wrapper around Steam API (init, callbacks, getters, context object).
- Important symbols/config: `EServerMode`, `SteamGameServer_Init*`, `SteamGameServer_RunCallbacks`, `STEAM_GAMESERVER_CALLBACK` macro, optional `CSteamGameServerAPIContext`.
- Dependencies: `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- Integration role: Server analogue to `steam_api.h`, centralizing dedicated-server startup and interface access.
- Risks: Startup sequencing matters (init -> set properties -> logon); in `CSteamGameServerAPIContext::Init()` the final null-check appears wrong (`if (!m_pSteamGameServerStats)` after setting `m_pSteamHTTP`), suggesting a likely copy/paste bug in this SDK snapshot.



