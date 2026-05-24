# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteammasterserverupdater.h

Source group: `group-018059-4baee8cba5a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps and app metadata (name, install dir, build ID).
- **Important symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` (`k_iSteamAppListCallbacks + 1/+2`).
- **Dependencies:** Includes `isteamclient.h` and `steamtypes.h`; depends on callback packing macros from `isteamclient.h`.
- **Integration role:** Optional interface fetched from `ISteamClient::GetISteamAppList` for approved tools/apps.
- **Risks/study notes:** Access is explicitly restricted; caller must handle `-1` returns for missing name/dir and mutable build IDs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamapps.h`
- **Purpose:** App ownership/licensing/runtime metadata API (subscription, DLC, depots, branch name, install dir, launch params).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION007`, `k_cubAppProofOfPurchaseKeyMax`, callbacks/structs like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Uses `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, callback ID base `k_iSteamAppsCallbacks`.
- **Integration role:** Core client-side entitlement and content-management interface retrieved via `ISteamClient::GetISteamApps`.
- **Risks/study notes:** Many calls are async/callback-driven; query params reserve `@`/`_` prefixes; data can change at runtime (DLC state/build IDs).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamappticket.h`
- **Purpose:** Private/versioned access to raw app ownership ticket with offsets to app ID/SteamID/signature.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Supports higher-confidence ownership checks (e.g., DRM wrapper paths).
- **Risks/study notes:** Buffer/offset contract is low-level and version-sensitive; caller must manage binary parsing safely.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamclient.h`
- **Purpose:** Central factory/transport interface for Steam APIs; defines handle types, callback infrastructure, and callback ID namespaces.
- **Important symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`, `HSteamPipe`, `HSteamUser`, callback macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_n`), callback base enums (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; platform packing selection via `VALVE_CALLBACK_PACK_SMALL/LARGE`.
- **Integration role:** ABI anchor: all subsystem interfaces are requested through this object with version strings.
- **Risks/study notes:** Struct packing correctness is critical (compile-time asserts). Wrong interface version string or packing mismatch can break ABI/callback decoding.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamcontroller.h`
- **Purpose:** Legacy Steam Controller API for state polling and haptics.
- **Important symbols/config:** `ISteamController`, `MAX_STEAM_CONTROLLERS=16`, bitmask constants (`STEAM_*_MASK`), `SteamControllerState001_t`, `STEAMCONTROLLER_INTERFACE_VERSION`.
- **Dependencies:** `isteamclient.h` for packing and callback base IDs.
- **Integration role:** Optional input path exposed via `ISteamClient::GetISteamController`.
- **Risks/study notes:** Interface version macro has no numeric suffix (easy to mismatch with other SDK vintages). State struct is tightly packed (`#pragma pack(push,1)`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamfriends.h`
- **Purpose:** Social graph/persona/clan/chat/overlay/rich-presence API.
- **Important symbols/config:** `ISteamFriends`, `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`, extensive callback set (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameLobbyJoinRequested_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, Steam ID and chat enums/types from shared headers.
- **Integration role:** Main user/social interaction surface; also bridges to matchmaking and overlay workflows.
- **Risks/study notes:** Heavy async/event model; many returned `const char*` pointers are transient; local cache staleness and visibility rules affect data completeness.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamgamecoordinator.h`
- **Purpose:** Message queue interface between game client and backend Game Coordinator service.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Used by titles with custom coordinator protocols (e.g., serialized message buses).
- **Risks/study notes:** Caller must handle buffer sizing/retry on `k_EGCResultBufferTooSmall`; message type/payload schema is external to this header.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamgameserver.h`
- **Purpose:** Dedicated/server-side Steam API for login, server metadata, auth, user licensing, heartbeats, and compatibility checks.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`, server flags (`k_unServerFlag*`), many server callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h` plus many shared enums/types (`EDenyReason`, `EUserHasLicenseForAppResult`, auth types).
- **Integration role:** Server registration and trust/security pipeline (VAC, ownership verification, master server visibility).
- **Risks/study notes:** API separates old/new auth systems and warns not to mix; ordering matters (set core metadata before `LogOn`); NAT/GameSocketShare packet flow is easy to misuse.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamgameserverstats.h`
- **Purpose:** Server-authoritative player stats/achievements interface.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, shared `EResult`/`CSteamID`.
- **Integration role:** Complements `ISteamGameServer` with stat read/write/store operations.
- **Risks/study notes:** Async consistency concerns (`k_EResultInvalidParam` means rejected/outdated values). `GSStatsUnloaded_t` callback ID uses `k_iSteamUserStatsCallbacks + 8`, not game-server-stats base.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser rendered to texture with full input and callback lifecycle.
- **Important symbols/config:** `ISteamHTMLSurface`, `HHTMLBrowser`, `STEAMHTMLSURFACE_INTERFACE_VERSION_002`, large callback family (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, `HTML_JSAlert_t`, etc.).
- **Dependencies:** `isteamclient.h` callback macro system and packing.
- **Integration role:** In-game web/UI surfaces, overlay-like content, custom browser embedding.
- **Risks/study notes:** Several callbacks require mandatory response (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); raw paint buffer lifetime is short (until next callback pump).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with request handles, headers/body APIs, streaming, cookies, timeout and TLS options.
- **Important symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `HTTPCookieContainerHandle`, `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Network utility layer for game/client web interactions via Steam runtime.
- **Risks/study notes:** Must release request handles; streaming/non-streaming body APIs are distinct; offline-mode behavior may return cache-only responses.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteaminventory.h`
- **Purpose:** Steam Inventory query/auth/serialization/modification/trading/item-definition API.
- **Important symbols/config:** `ISteamInventory`, `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `ESteamItemFlags`, `STEAMINVENTORY_INTERFACE_V001`, callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`.
- **Dependencies:** `isteamclient.h`, `EResult`, `CSteamID`.
- **Integration role:** Handles secure item ownership evidence and mutable inventory operations.
- **Risks/study notes:** Extensive async handle lifecycle (`DestroyResult` required). Several operations are intentionally unsafe/prototyping-oriented (`GenerateItems`, destructive consume/exchange). File footer comment says `#endif // ISTEAMCONTROLLER_H` (likely copy/paste typo).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteammasterserverupdater.h`
- **Purpose:** Explicitly disabled legacy header.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Guardrail preventing accidental inclusion of deprecated API.
- **Risks/study notes:** Any transitive include of this file will hard-fail compilation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteammatchmaking.h`
- **Purpose:** Lobby/favorites matchmaking plus server-browser query interfaces and callback contracts.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), callback structs (`LobbyEnter_t`, `LobbyMatchList_t`, `LobbyCreated_t`, etc.), interface versions `SteamMatchMaking009` and `SteamMatchMakingServers002`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core multiplayer discovery/membership pipeline and legacy server query model.
- **Risks/study notes:** Many APIs are async and callback-object lifetime sensitive (must cancel/release queries before destroying handlers). Filter APIs are stateful per `RequestLobbyList()` call.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteammusic.h`
- **Purpose:** Control Steam client music playback state and volume.
- **Important symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional integration with Steam music subsystem.
- **Risks/study notes:** Small API surface but async state changes should be consumed via callbacks, not only polling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteammusicremote.h`
- **Purpose:** Register external music source/player as Steam Music Remote and sync transport/UI state.
- **Important symbols/config:** `ISteamMusicRemote`, constants `k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`, interface version `STEAMMUSICREMOTE_INTERFACE_VERSION001`, many control callbacks.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Lets game/app expose its own media queue/playlist controls to Steam UI.
- **Risks/study notes:** Callback IDs for `MusicPlayerWantsVolume_t`/`SelectsQueueEntry_t`/`SelectsPlaylistEntry_t` use `k_iSteamMusicCallbacks` base instead of remote base, which is easy to mishandle if assuming one namespace.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamnetworking.h`
- **Purpose:** Legacy Steam networking API for P2P packets and older socket-like interfaces.
- **Important symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles (`SNetSocket_t`, `SNetListenSocket_t`), `SteamNetworking005`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing from `isteamclient.h`.
- **Integration role:** Transport layer for peer messaging and legacy listen/connect flows.
- **Risks/study notes:** Mixed reliability modes and packet size limits are easy to misuse; many comments mark listen/connect APIs as older/deprecated trajectory.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input bridge between game engine and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, color channel macros.
- **Dependencies:** `cell/pad.h` (PS3 SDK type `CellPadData`), PS3-only environment assumptions.
- **Integration role:** Host-provided rendering callbacks for Steam overlay textures on PS3 builds.
- **Risks/study notes:** Platform-specific and legacy; requires strict render/input call sequencing (`Render`, `BHandleCellPadData`, `BResetInputState`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamremotestorage.h`
- **Purpose:** Steam Cloud + UGC + Workshop publishing/subscription API (file IO, sync, metadata, votes, enumeration).
- **Important symbols/config:** `ISteamRemoteStorage`, file/chunk limits (`k_unMaxCloudFileChunkSize`), many handle types (`UGCHandle_t`, `PublishedFileId_t`, `UGCFileWriteStreamHandle_t`), interface version `STEAMREMOTESTORAGE_INTERFACE_VERSION012`, large callback set (`RemoteStorage*` structs).
- **Dependencies:** `isteamclient.h`; relies on callback base IDs and many shared enums (`EResult`, workshop enums).
- **Integration role:** Persistence and content distribution backbone, especially for Cloud save and Workshop workflows.
- **Risks/study notes:** Huge surface with mixed sync/async paths; platform conditionals (`_PS3`/`_SERVER`) alter behavior; filename normalization (case-insensitive lowercasing) can surprise callers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamscreenshots.h`
- **Purpose:** Screenshot capture/import/tagging into Steam screenshot library.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, `STEAMSCREENSHOTS_INTERFACE_VERSION002`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`, limits for tagged users/files.
- **Dependencies:** `isteamclient.h` and `PublishedFileId_t` usage.
- **Integration role:** Hooks game screenshot pipeline into Steam overlay/library.
- **Risks/study notes:** If `HookScreenshots(true)` is used, game must handle request callback and persist screenshot itself.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133/isteamugc.h`
- **Purpose:** Modern Steam Workshop/UGC query, metadata retrieval, item creation/update, subscription/download API.
- **Important symbols/config:** `ISteamUGC`, query/update handles (`UGCQueryHandle_t`, `UGCUpdateHandle_t`), enums for query/list/sort/state/statistics, `SteamUGCDetails_t`, interface version `STEAMUGC_INTERFACE_VERSION005`, callbacks (`SteamUGCQueryCompleted_t`, `CreateItemResult_t`, `DownloadItemResult_t`, etc.).
- **Dependencies:** `isteamclient.h`; references many types/constants defined in remote storage/workshop domain.
- **Integration role:** Primary consumer/creator API for Workshop content lifecycle.
- **Risks/study notes:** Query handles must be released; many APIs depend on app ID correctness and server-side policy; local item state flags combine cached/subscribed/installed/update-pending states and require careful interpretation.

