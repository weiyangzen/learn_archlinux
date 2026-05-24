# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteammasterserverupdater.h

Source group: `group-018068-0bc65ce3af3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamapplist.h`
- Purpose: Restricted API for enumerating locally installed Steam apps and basic metadata (name/install dir/build ID).
- Important symbols/configuration: `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` at `k_iSteamAppListCallbacks + {1,2}`.
- Dependencies: `isteamclient.h` for callback macros/base IDs and packing; `steamtypes.h` for `AppId_t`.
- Integration role: Tooling/debug-oriented companion to `ISteamApps`, acquired via `ISteamClient::GetISteamAppList`.
- Risks/study notes: Access is explicitly approval-gated; callback packing correctness is ABI-critical; `GetAppBuildId` is backend-volatile.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamapps.h`
- Purpose: Runtime app/license/DLC state for the current user/app.
- Important symbols/configuration: `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION007`; DLC and launch-param APIs; callbacks/structs `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`; activation-code flow under `_PS3`.
- Dependencies: Uses Steam core types (`AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`), callback ID base from `isteamclient.h`.
- Integration role: Game startup gating (ownership/branch/install), DLC UX, and dynamic launch parameter handling.
- Risks/study notes: Many results are async; query-param namespace reserves `@` and `_`; install/ownership checks differ (`BIsAppInstalled` vs subscribed); build ID can change unexpectedly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamappticket.h`
- Purpose: Minimal private interface to extract ownership ticket data for stronger ownership checks/DRM wrapper paths.
- Important symbols/configuration: `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- Dependencies: `steamtypes.h`.
- Integration role: Lower-level auth primitive for systems that need signed ticket blob offsets (appid/steamid/signature).
- Risks/study notes: Caller must size/provide buffer and interpret offsets correctly; interface assumes fixed field widths by version.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamclient.h`
- Purpose: Root Steamworks client factory/router and callback macro hub.
- Important symbols/configuration: `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`; handle types `HSteamPipe/HSteamUser`; callback category bases (`k_iSteam*Callbacks`); callback struct macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_*`); packing policy `VALVE_CALLBACK_PACK_SMALL/LARGE`.
- Dependencies: `steamtypes.h`, `steamclientpublic.h`.
- Integration role: Central point to acquire all subinterfaces (`ISteamApps`, `ISteamFriends`, `ISteamHTTP`, etc.) and wire callback handling.
- Risks/study notes: ABI packing must match exactly across platform/bitness; manual interface version strings are hard compatibility boundaries; one macro (`END_DEFINE_CALLBACK_5`) appears internally inconsistent (`BEGIN(4)` with 5 members), worth verifying against upstream behavior.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamcontroller.h`
- Purpose: Legacy native Steam Controller input/haptics interface.
- Important symbols/configuration: `MAX_STEAM_CONTROLLERS=16`; button bitmasks (`STEAM_*_MASK`); packed `SteamControllerState001_t`; `ISteamController`; `STEAMCONTROLLER_INTERFACE_VERSION`.
- Dependencies: `isteamclient.h` (packing and callback infra).
- Integration role: Poll-based controller state and haptic control for older Steam Controller API generation.
- Risks/study notes: Uses packed structs and fixed bit layouts; API is old and likely superseded by newer input APIs in later SDKs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamfriends.h`
- Purpose: Social graph/persona/overlay/chat/rich presence/following APIs.
- Important symbols/configuration: enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EUserRestriction`; large `ISteamFriends` surface; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`; extensive callback set (`PersonaStateChange_t`, overlay/lobby/chat/presence/followers).
- Dependencies: `isteamclient.h`, `steamclientpublic.h`; many shared types (`CSteamID`, `EChatEntryType`, `EResult`, `SteamAPICall_t`).
- Integration role: Core multiplayer social UX and Steam Overlay entry points.
- Risks/study notes: Many APIs are async/event-driven; persona/avatar data availability is eventual; pointer-returned strings are transient and not persistent-safe.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamgamecoordinator.h`
- Purpose: Message queue interface to app-specific Steam Game Coordinator backend.
- Important symbols/configuration: `EGCResults`; `ISteamGameCoordinator::{SendMessage,IsMessageAvailable,RetrieveMessage}`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- Dependencies: `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- Integration role: Transport for game-specific protobuf/binary protocol to GC services.
- Risks/study notes: Strict buffer management required (`k_EGCResultBufferTooSmall` leaves message queued); login state dependencies (`k_EGCResultNotLoggedOn`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamgameserver.h`
- Purpose: Dedicated/listen server registration, auth, listing, heartbeats, and policy APIs.
- Important symbols/configuration: `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; server flags `k_unServerFlag*`; auth/session methods (`SendUserConnectAndAuthenticate`, `BeginAuthSession`, etc.); callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- Dependencies: `isteamclient.h` plus shared Steam types/enums.
- Integration role: Server-side Steam identity/VAC/licensing + matchmaking browser presence.
- Risks/study notes: Mix of deprecated and current auth APIs with explicit “do not mix” warning; heartbeat/socket-share paths are operationally sensitive; incorrect callback handling can desync auth lifecycle.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamgameserverstats.h`
- Purpose: Server-authoritative user stats/achievement read-write path.
- Important symbols/configuration: `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- Dependencies: `isteamclient.h`.
- Integration role: Backend-backed stat mutation from approved servers.
- Risks/study notes: Writes are permission-scoped to official servers/IP ranges; async flows require refresh/retry logic on invalid/outdated stats.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamhtmlsurface.h`
- Purpose: Embedded HTML browser rendered as texture with input/event bridge.
- Important symbols/configuration: `HHTMLBrowser`; `ISteamHTMLSurface`; `STEAMHTMLSURFACE_INTERFACE_VERSION_003`; many callbacks (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, JS/file dialog events, cursor/tooltip updates).
- Dependencies: `isteamclient.h`.
- Integration role: In-game web UI rendering and interaction pipeline via Steam runtime.
- Risks/study notes: Caller must respond to mandatory callbacks (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); `pBGRA` buffer lifetime is short (until next callback pump); security posture depends on URL/cookie/script controls.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamhttp.h`
- Purpose: Async HTTP client abstraction inside Steam runtime.
- Important symbols/configuration: request/cookie handles; `ISteamHTTP`; `STEAMHTTP_INTERFACE_VERSION002`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- Dependencies: `isteamclient.h`, `steamhttpenums.h`.
- Integration role: Network I/O for game services with Steam-managed transport, including streaming responses and cookie containers.
- Risks/study notes: Explicit handle lifecycle (`ReleaseHTTPRequest`/cookie container release) is mandatory; streaming vs non-streaming response APIs are distinct; offline mode can force cache-only semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteaminventory.h`
- Purpose: Steam Inventory query, serialization proofing, mutation, definitions, and trading APIs.
- Important symbols/configuration: `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamItemDetails_t`, `SteamInventoryResult_t`; `ISteamInventory`; `STEAMINVENTORY_INTERFACE_V001`; callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`.
- Dependencies: `isteamclient.h`.
- Integration role: Item economy backbone for ownership proof, drops, promo grants, consumption/exchange/trades.
- Risks/study notes: Result-handle lifecycle (`DestroyResult`) is critical; several mutation APIs are intentionally “dangerous”/abuse-prone without backend restrictions; serialization can return `k_EResultExpired` soft-fail; file footer comment mismatches header guard name (likely copy-paste artifact).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteammasterserverupdater.h`
- Purpose: Explicitly retired header.
- Important symbols/configuration: single `#error "This file isn't used any more"`.
- Dependencies: None usable.
- Integration role: Build-time guard preventing legacy usage.
- Risks/study notes: Any include will hard-fail compilation; migrate to current server APIs in `ISteamGameServer`/matchmaking.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteammatchmaking.h`
- Purpose: Lobby APIs, favorites/history, and server browser query interfaces.
- Important symbols/configuration: `ISteamMatchmaking` (lobbies/favorites), `ISteamMatchmakingServers` (server lists/ping/rules/players), callback response interfaces (`ISteamMatchmaking*Response`), enums for lobby type/comparison/distance, and callback structs (`Lobby*`, `FavoritesList*`).
- Dependencies: `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- Integration role: Main multiplayer discovery and lobby state replication layer.
- Risks/study notes: Heavy async model with explicit request-handle cancellation/release requirements to avoid use-after-free callback crashes; metadata keys/value sizes and chat payload limits must be enforced by callers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteammusic.h`
- Purpose: Control Steam client music playback state/volume.
- Important symbols/configuration: `AudioPlayback_Status`; `ISteamMusic`; `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- Dependencies: `isteamclient.h`.
- Integration role: Lightweight media-control integration for in-game UX.
- Risks/study notes: Limited API surface; relies on Steam client music feature availability (`BIsEnabled`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteammusicremote.h`
- Purpose: Register game/app as remote music provider controlled via Steam UI.
- Important symbols/configuration: `ISteamMusicRemote`; size constants (`k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`); `STEAMMUSICREMOTE_INTERFACE_VERSION001`; callbacks for activate/deactivate/playback/queue/playlist intents.
- Dependencies: `isteamclient.h`, `isteammusic.h`.
- Integration role: Two-way control bridge between Steam music UI and app-provided playback state.
- Risks/study notes: Several callback IDs use `k_iSteamMusicCallbacks` instead of `k_iSteamMusicRemoteCallbacks` for entries 11–13, which looks inconsistent and should be treated carefully in bindings.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamnetworking.h`
- Purpose: Legacy P2P transport (sessionless packet API + older socket-style API).
- Important symbols/configuration: `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, `SNetSocket_t/SNetListenSocket_t`, `ISteamNetworking`, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- Dependencies: `steamtypes.h`, `steamclientpublic.h`, callback packing conventions.
- Integration role: Peer networking/NAT traversal and relay fallback for multiplayer traffic.
- Risks/study notes: API itself labels socket-style path as older and likely to be removed; max packet sizes and reliability modes must be chosen carefully; explicit accept/close flow is required to manage resources and security.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamps3overlayrenderer.h`
- Purpose: PS3-specific interface contract between game renderer/input and Steam overlay.
- Important symbols/configuration: `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, gradient/color macros, `CellPadData` input hook.
- Dependencies: `cell/pad.h` (PS3 SDK).
- Integration role: Platform bridge so Steam overlay can draw and consume input on PS3 builds.
- Risks/study notes: Platform-specific and non-portable; host must preserve texture lifetime and correctly gate game input when overlay is active.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamremotestorage.h`
- Purpose: Steam Cloud file I/O + Workshop/UGC publishing/subscription APIs.
- Important symbols/configuration: cloud limits (`k_unMaxCloudFileChunkSize`), handles (`UGCHandle_t`, `PublishedFileId_t`, stream handles), platform/visibility/workshop enums, `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION012`, large callback set for sync/publish/download/voting/enumeration.
- Dependencies: `isteamclient.h` (also compile-time asserts for packing-sensitive structs).
- Integration role: Persistent user files and UGC ecosystem integration.
- Risks/study notes: Very large async surface with many handle lifecycles; filename canonicalization to lowercase may surprise callers; large-file chunking/read-action discipline is required; workshop operations can trigger legal-agreement gating.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_134/isteamscreenshots.h`
- Purpose: Screenshot capture/library ingestion/tagging APIs tied to Steam overlay.
- Important symbols/configuration: `ScreenshotHandle`; limits (`k_nScreenshotMaxTaggedUsers`, thumbnail width); `ISteamScreenshots`; `STEAMSCREENSHOTS_INTERFACE_VERSION002`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- Dependencies: `isteamclient.h`.
- Integration role: In-game screenshot workflows and metadata tagging into Steam ecosystem.
- Risks/study notes: Hooked mode shifts responsibility to game (`HookScreenshots(true)` requires handling `ScreenshotRequested_t`); image format/thumbnail constraints must be honored for robust uploads.

