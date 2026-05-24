# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_137/isteammasterserverupdater.h

Source group: `group-018080-65fa0be047f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps and app metadata (name, install dir, build id).
- **Important symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` (`k_iSteamAppListCallbacks + 1/2`).
- **Dependencies:** `isteamclient.h` for callback macros/base IDs and packing macros; `steamtypes.h` for `AppId_t`.
- **Integration role:** Optional interface acquired via `ISteamClient::GetISteamAppList`; mainly tooling/debug flows.
- **Risks:** Access is approval-gated; string buffer sizing/`-1` return handling required; callback packing must match platform ABI.
- **Study notes:** Verify consumer checks return codes and doesn’t assume interface availability.

### `isteamapps.h`
- **Purpose:** Client app ownership/license/DLC/build/branch/query-param interface.
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `k_cubAppProofOfPurchaseKeyMax=240`; callbacks like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, callback ID base `k_iSteamAppsCallbacks`.
- **Integration role:** Core entitlement and install state checks used by game startup/runtime feature gating.
- **Risks:** Many async flows (proof-of-purchase callbacks); branch/build values can change dynamically; reserved launch param key rules (`@`, `_`) are easy to misuse.
- **Study notes:** Track which calls are ownership vs install-state; not equivalent.

### `isteamappticket.h`
- **Purpose:** Minimal/private interface to fetch app ownership ticket blob and key offsets for appid/steamid/signature.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for fixed-width types and `AppId_t` semantics.
- **Integration role:** DRM/ownership verification helper used by trusted wrappers.
- **Risks:** Raw buffer API is easy to misuse (size/offset validation); comments imply fixed field widths per interface version.
- **Study notes:** Treat returned indices as version-coupled ABI contract.

### `isteamclient.h`
- **Purpose:** Root Steamworks client factory and global callback/packing macro definitions.
- **Important symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`, callback base enums (`k_iSteam*Callbacks`), `DEFINE_CALLBACK` macro family, `VALVE_CALLBACK_PACK_SMALL/LARGE`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; cross-platform packing logic.
- **Integration role:** Central entry point for obtaining all sub-interfaces (`GetISteamFriends`, `GetISteamApps`, etc.).
- **Risks:** ABI sensitivity from packing macros; thread-safety caveats on pipe/user lifecycle methods; wrong interface version strings will fail interface acquisition.
- **Study notes:** This header defines global callback numbering and macro behavior used across nearly all other headers.

### `isteamcontroller.h`
- **Purpose:** Legacy Steam Controller action-set/action-origin API (pre-modern Steam Input APIs).
- **Important symbols/config:** handle typedefs (`ControllerHandle_t`, action handles), limits (`STEAM_CONTROLLER_MAX_*`), `STEAMCONTROLLER_INTERFACE_VERSION "SteamController003"`, `ControllerAnalogActionData_t`, `ControllerDigitalActionData_t`.
- **Dependencies:** `isteamclient.h` for types/macros.
- **Integration role:** Runtime controller mapping/state/haptics and prompt origin discovery.
- **Risks:** Polling/update contract (`RunFrame`) can affect latency; fixed-size origin arrays and handle caching are required for performance/correctness.
- **Study notes:** Distinguish action-set abstraction from raw device input.

### `isteamfriends.h`
- **Purpose:** Social graph/persona/overlay/clan/lobby-adjacent chat and rich presence interface.
- **Important symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`, large enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, Steam ID/chat/result types.
- **Integration role:** Core user identity and social UX, plus overlay navigation and invites.
- **Risks:** Heavy async/event-driven behavior; transient string pointer lifetimes; visibility/privacy constraints affect data availability.
- **Study notes:** Separate “known to client” vs “authoritative global” data expectations.

### `isteamgamecoordinator.h`
- **Purpose:** Message queue API for app-specific Game Coordinator traffic.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`/`GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Binary protocol bridge between client/game and backend coordinator services.
- **Risks:** Manual buffer sizing and queue handling; no schema here, so message-type contracts live elsewhere.
- **Study notes:** Implement strict framing/error handling around `RetrieveMessage`.

### `isteamgameserver.h`
- **Purpose:** Dedicated/listen server login, auth, server metadata, heartbeats, and compatibility APIs.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`, server flags (`k_unServerFlag*`), callbacks (`GSClientApprove_t`, `GSClientDeny_t`, etc.).
- **Dependencies:** `isteamclient.h`, many shared enums/types (auth, deny reasons, `CSteamID`).
- **Integration role:** Authoritative server-side Steam identity + player auth/license enforcement + master server listing.
- **Risks:** Mix of deprecated and newer auth flows (“do not mix” warning); lifecycle ordering matters (set metadata before `LogOn`); socket-share mode requires precise packet routing.
- **Study notes:** Map callback-driven auth decisions into server admission pipeline.

### `isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write path for player stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, SteamID/result/call-result macros.
- **Integration role:** Lets official servers mutate allowed stat fields and commit to backend.
- **Risks:** Requires successful `RequestUserStats` before reads/writes; async result handling mandatory; backend may reject invalid/outdated stats.
- **Study notes:** Reconcile on `k_EResultInvalidParam` by re-reading server-provided values.

### `isteamhtmlsurface.h`
- **Purpose:** Embedded HTML renderer API (offscreen texture + input + navigation + callbacks).
- **Important symbols/config:** `ISteamHTMLSurface`, `STEAMHTMLSURFACE_INTERFACE_VERSION_003`, `HHTMLBrowser`, extensive callback set (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.).
- **Dependencies:** `isteamclient.h` for callback macros/types.
- **Integration role:** In-game browser UI/overlay surfaces with explicit event loop.
- **Risks:** Header explicitly requires app to handle `HTML_StartRequest_t`, JS dialogs, file dialogs or browser may hang; raw BGRA pointer lifetime is short.
- **Study notes:** Build robust callback dispatcher first; then layer UX behavior.

### `isteamhttp.h`
- **Purpose:** Async HTTP client with request handles, streaming mode, cookies, and timeout/cert controls.
- **Important symbols/config:** `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION002`, handles (`HTTPRequestHandle`, `HTTPCookieContainerHandle`), callbacks (`HTTPRequestCompleted_t`, headers/data received).
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Steam-routed HTTP transport for game/client services.
- **Risks:** Manual resource lifecycle (`ReleaseHTTPRequest`/cookie container); streaming vs non-streaming body APIs are distinct; offline mode behavior changes request semantics (cache-only).
- **Study notes:** Standardize wrapper patterns for create/send/read/release to avoid leaks.

### `isteaminventory.h`
- **Purpose:** Steam Inventory async query, secure serialization, item mutation, drops, trade, and definition metadata.
- **Important symbols/config:** `ISteamInventory`, `STEAMINVENTORY_INTERFACE_V001`, core types (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`), callbacks (`SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`).
- **Dependencies:** `isteamclient.h`, `EResult`, SteamID.
- **Integration role:** Canonical in-game item ownership/state pipeline with backend-signed result transport.
- **Risks:** Strict async handle lifecycle (`DestroyResult`); sensitive APIs (`GenerateItems`, `ConsumeItem`, `ExchangeItems`) can be abuse-prone; expiration semantics on deserialized results must be handled.
- **Study notes:** Treat result handles as immutable snapshots and centralize status checks.

### `isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Compile-time guard against legacy inclusion.
- **Risks:** Any include path still referencing this header will hard-fail build.
- **Study notes:** Locate and remove stale dependencies if present.

### `isteammatchmaking.h`
- **Purpose:** Lobby management + favorites + server list query interfaces (`ISteamMatchmaking`, `ISteamMatchmakingServers`) and related callback contracts.
- **Important symbols/config:** `STEAMMATCHMAKING_INTERFACE_VERSION "SteamMatchMaking009"`, `STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION "SteamMatchMakingServers002"`, enums for lobby type/comparison/distance/state changes, many lobby callbacks (`LobbyEnter_t`, `LobbyDataUpdate_t`, etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Discovery/session orchestration for multiplayer and server browsers.
- **Risks:** Strong async/callback lifetime constraints (must cancel queries before destroying callback handlers); filter APIs are request-scoped and reset each `RequestLobbyList`.
- **Study notes:** Separate lobby-centric flows from legacy server-browser callback interfaces.

### `isteammusic.h`
- **Purpose:** Control/query Steam client music playback and volume.
- **Important symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lightweight bridge to Steam music player state.
- **Risks:** Minimal API, but behavior depends on Steam client feature availability (`BIsEnabled`).
- **Study notes:** Guard features at runtime with enable/status checks.

### `isteammusicremote.h`
- **Purpose:** Register a game/app as a remote music provider controllable by Steam UI.
- **Important symbols/config:** `ISteamMusicRemote`, capability toggles (`EnablePlayNext`, etc.), update methods (`UpdatePlaybackStatus`, queue/playlist update cycle), `STEAMMUSICREMOTE_INTERFACE_VERSION001`.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Bi-directional control/status sync between app music system and Steam.
- **Risks:** Callback IDs show mixed bases (`k_iSteamMusicCallbacks` used for some `MusicRemote` callbacks), which is unusual and may be intentional legacy or mistake-prone in consumers.
- **Study notes:** Implement strict state-transition sequence (`WillChange`/`DidChange`) for queue/playlist updates.

### `isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/session networking plus older socket-style API.
- **Important symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles/types and states, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, callbacks (`P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing macros from `isteamclient.h`.
- **Integration role:** NAT traversal/relay transport path and historical socket abstraction.
- **Risks:** Legacy API with nuanced reliability/ordering semantics; channel/session management errors can leak resources or drop traffic; relay/firewall behavior impacts reliability.
- **Study notes:** Prefer modern abstractions when available; if used, centralize connection-state diagnostics.

### `isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input host contract between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, color extraction macros (`STEAM_COLOR_*`), gradient enum.
- **Dependencies:** `cell/pad.h` and PS3 platform types (`DWORD`, `CellPadData`).
- **Integration role:** Platform adapter layer for overlay drawing and input consumption on PS3.
- **Risks:** Platform-specific; incorrect input consumption logic can break game controls while overlay active.
- **Study notes:** Not relevant on standard PC/Linux Proton paths except for historical completeness.

### `isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs, UGC/workshop publish/update/subscription flows, and async callbacks.
- **Important symbols/config:** `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION013`, many handle/types (`UGCHandle_t`, `PublishedFileId_t`, stream handles), file/platform/workshop enums, large callback set (`RemoteStorage*`).
- **Dependencies:** `isteamclient.h`; relies on compile-time assert macro from it for struct size checks.
- **Integration role:** Persistent cloud saves + workshop content distribution and metadata operations.
- **Risks:** Very broad surface with many async call results; strict file-size/chunk limits; heavy callback ID usage and ABI packing sensitivity; cloud conflict and platform sync behavior must be handled deliberately.
- **Study notes:** Split integration into two domains: save-cloud lifecycle and workshop lifecycle; keep wrappers separate.

### `isteamscreenshots.h`
- **Purpose:** Add/capture/tag screenshots in Steam library and intercept screenshot hotkey behavior.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, constants for tagging limits and thumbnail width, `STEAMSCREENSHOTS_INTERFACE_VERSION002`, callbacks `ScreenshotReady_t` and `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`, published file ID type for tagging workshop items.
- **Integration role:** In-game screenshot pipeline integration with Steam overlay/library.
- **Risks:** Hook mode requires app to fulfill capture flow when requested; handle lifetime is process-scoped only.
- **Study notes:** Validate image formats/dimensions and callback timing when custom capture is enabled.

