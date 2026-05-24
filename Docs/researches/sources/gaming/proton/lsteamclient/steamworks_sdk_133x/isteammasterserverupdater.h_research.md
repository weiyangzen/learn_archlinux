# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteammasterserverupdater.h

Source group: `group-018065-1cc99a2d6f5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamapplist.h`
- **Purpose:** Restricted Steam interface for enumerating locally installed apps and basic app metadata (name, install dir, build id).
- **Important symbols/config:** `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t` (`+1`) and `SteamAppUninstalled_t` (`+2`).
- **Dependencies:** `isteamclient.h` (callback base IDs/macros/packing) and `steamtypes.h` (`AppId_t`).
- **Integration role:** Companion to `ISteamClient::GetISteamAppList`; useful for tooling/debug UX that needs installed-app discovery.
- **Risks:** Access is explicitly restricted by Valve; callback packing must match platform macros; `GetAppName`/`GetAppInstallDir` return `-1` for missing data and require caller buffers.
- **Study notes:** Track callback IDs under `k_iSteamAppListCallbacks` and confirm buffer sizing patterns used across SDK.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamapps.h`
- **Purpose:** Runtime app/license/DLC metadata for the current user/app.
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION007`; DLC/query/build/launch-param APIs; `k_cubAppProofOfPurchaseKeyMax=64`; callbacks like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Uses `AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`, callback ID bases from `isteamclient.h`.
- **Integration role:** Common game startup/runtime checks (ownership, language, DLC presence, beta branch, installed depots, launch query params).
- **Risks:** Mix of sync and async flows (proof-of-purchase keys, activation code on PS3); ownership vs installed semantics can be confused; launch query param reserved key prefixes (`@`, `_`).
- **Study notes:** Separate “owned” (`BIsSubscribedApp`) from “installed” (`BIsAppInstalled`/`BIsDlcInstalled`) in callsites.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamappticket.h`
- **Purpose:** Minimal interface to retrieve app ownership ticket data with offsets into a signed buffer.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for integer/AppID types.
- **Integration role:** Likely used by DRM/ownership verification layers needing ticket payload + signature region offsets.
- **Risks:** Buffer/offset API is easy to misuse; caller must treat returned blob as version-sensitive binary contract.
- **Study notes:** Verify how `piAppId/piSteamId/piSignature/pcbSignature` are consumed before changing ABI assumptions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamclient.h`
- **Purpose:** Core factory/bootstrap interface for all Steam sub-interfaces and callback infrastructure.
- **Important symbols/config:** `ISteamClient`; `HSteamPipe`, `HSteamUser`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`; callback base enums (`k_iSteam*Callbacks`); callback definition macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_n`); packing macros and compile-time packing sentinel checks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; many forward declarations for all Steam interfaces.
- **Integration role:** Central ABI anchor; all other interfaces depend on its callback IDs and packing behavior.
- **Risks:** ABI-sensitive file: wrong struct packing or interface version string causes hard runtime mismatch; many macros assume inclusion order; contains legacy/platform-specific branches (PS3, POSIX `__cdecl`).
- **Study notes:** Treat as authoritative source for callback ID namespaces and packing policy across this SDK snapshot.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamcontroller.h`
- **Purpose:** Legacy Steam Controller native API (state, haptics, mode override).
- **Important symbols/config:** `ISteamController`; `SteamControllerState001_t` alias `SteamControllerState_t`; `MAX_STEAM_CONTROLLERS=16`; bitmask constants `STEAM_*_MASK`; `STEAMCONTROLLER_INTERFACE_VERSION` (string lacks numeric suffix).
- **Dependencies:** `isteamclient.h` for packing/callback macro base.
- **Integration role:** Input polling + haptic dispatch path for Steam Controller-era integrations.
- **Risks:** Packed `#pragma pack(push,1)` state struct is ABI-fragile; interface version string format differs from many other headers; button mask constants are fixed bit layout.
- **Study notes:** Map this to newer Steam Input APIs when assessing modernization.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamfriends.h`
- **Purpose:** Large social graph/persona/overlay/chat/clan/following interface.
- **Important symbols/config:** `ISteamFriends`; interface version `SteamFriends015`; key enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`, `EUserRestriction`); rich presence limits (`k_cchMaxRichPresence*`); extensive callback set (`PersonaStateChange_t` through `SetPersonaNameResponse_t`).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; uses many shared types (`CSteamID`, `SteamAPICall_t`, `EChatEntryType`, etc.).
- **Integration role:** Drives UI/social features, overlay actions, invites/lobby joins, and async persona/avatar updates.
- **Risks:** Many returned `const char*` are transient; extensive async/callback lifecycle; visibility/availability of remote persona data is conditional and delayed.
- **Study notes:** When auditing callsites, check for stale pointer retention and missing callback-driven refresh paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamgamecoordinator.h`
- **Purpose:** Message queue API between game client and game coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin transport abstraction for title-specific GC protocols.
- **Risks:** Caller-managed message framing/buffer sizes; queue semantics require handling `k_EGCResultBufferTooSmall`; protocol correctness is entirely app-level.
- **Study notes:** Pair with app-specific message schema docs; this header only defines transport contract.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamgameserver.h`
- **Purpose:** Full dedicated/server-side Steam API: login, auth, server browser metadata, heartbeats, packet sharing.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; server flags `k_unServerFlag*`; callback structs (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`; heavy usage of shared auth/network/result enums.
- **Integration role:** Backbone for authenticated multiplayer server registration and player auth workflows.
- **Risks:** Old/new auth APIs are both present (“do not mix” warning); ordering constraints before `LogOn`; optional socket-share mode adds networking complexity.
- **Study notes:** Validate which auth path a codebase uses and ensure callbacks are wired for approval/deny and policy events.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamgameserverstats.h`
- **Purpose:** Server-authoritative user stats/achievements read/write API.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`; relies on `CSteamID`, `EResult`, callback IDs.
- **Integration role:** Enables official game servers to mutate player progression safely (subject to Steam backend constraints).
- **Risks:** Async fetch/store lifecycle; backend may reject out-of-range/outdated stats (`k_EResultInvalidParam`) requiring resync; only approved server ranges can edit.
- **Study notes:** Ensure result-handle/callback error handling exists for partial or rejected updates.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML browser surface API with input injection and rich callback stream.
- **Important symbols/config:** `ISteamHTMLSurface`; `HHTMLBrowser`; interface version `STEAMHTMLSURFACE_INTERFACE_VERSION_003`; many callbacks (`HTML_BrowserReady_t`, `HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.); enums for mouse buttons/cursors/key modifiers.
- **Dependencies:** `isteamclient.h` for callback macros/packing.
- **Integration role:** Embedded web UI rendering into game textures + event mediation.
- **Risks:** Hard callback obligations (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse` must be called); paint buffer pointer lifetime is short; high event volume.
- **Study notes:** Audit for correct per-callback response and robust URL allowlisting.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamhttp.h`
- **Purpose:** Async HTTP client API with optional streaming and cookie containers.
- **Important symbols/config:** `ISteamHTTP`; handle types `HTTPRequestHandle`, `HTTPCookieContainerHandle`; interface version `STEAMHTTP_INTERFACE_VERSION002`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Game-side web requests via Steam runtime, including offline-mode cache semantics.
- **Risks:** Strict request lifecycle (configure before send, then release handle); streaming vs non-streaming body APIs differ; certificate/timeout settings are opt-in and easy to forget.
- **Study notes:** Verify every send path eventually calls `ReleaseHTTPRequest`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteaminventory.h`
- **Purpose:** Steam Inventory async query/serialization/modification API.
- **Important symbols/config:** `ISteamInventory`; core types (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `SteamItemDetails_t`); `ESteamItemFlags`; interface version `STEAMINVENTORY_INTERFACE_V001`; callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`.
- **Dependencies:** `isteamclient.h`; heavy use of `EResult`, `CSteamID`.
- **Integration role:** Inventory snapshotting, proof serialization, promo/drop/crafting/trading flows.
- **Risks:** Insecure/prototyping APIs (`GenerateItems`) are present beside production APIs; result-handle lifetime must be managed (`DestroyResult`); expired deserialized results need policy decisions.
- **Study notes:** Separate trusted production operations from dev-cheat paths during review.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/stubbed out.
- **Important symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Guardrail preventing use of removed API.
- **Risks:** Any include of this header will hard-fail compilation.
- **Study notes:** If legacy code references this, migration is required to current server APIs (`ISteamGameServer` paths).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteammatchmaking.h`
- **Purpose:** Lobby matchmaking plus server-list query interfaces and callback contracts.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), callback interfaces (`ISteamMatchmakingServerListResponse`, etc.), and many callback structs (`LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyCreated_t`, ...).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Primary path for lobby lifecycle, lobby metadata/chat, favorites/history server lists, and direct server ping/player/rules queries.
- **Risks:** Async-heavy with object-lifetime hazards (must cancel/release queries before callback receiver destruction); filter stack must be rebuilt before each `RequestLobbyList`.
- **Study notes:** Review cancellation discipline (`CancelQuery`, `ReleaseRequest`, `CancelServerQuery`) in any consumer code.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteammusic.h`
- **Purpose:** Control Steam client music playback state and volume.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional integration for in-game control of Steam music player.
- **Risks:** Feature may be unavailable (`BIsEnabled`); API surface is minimal and state polling/callback sync is required.
- **Study notes:** Usually peripheral; confirm if any product code actually depends on Steam Music presence.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteammusicremote.h`
- **Purpose:** Expose a game/app as a Steam Music Remote provider with transport controls and metadata feeds.
- **Important symbols/config:** `ISteamMusicRemote`; caps `k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`; interface version `STEAMMUSICREMOTE_INTERFACE_VERSION001`; callback suite for user intents (`MusicPlayerWantsPlay_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Bidirectional control/status bridge between external music source and Steam UI.
- **Risks:** Some callback IDs appear to use `k_iSteamMusicCallbacks` instead of `k_iSteamMusicRemoteCallbacks` for volume/select events, which is easy to mishandle; many staged “WillChange/DidChange” update sequences.
- **Study notes:** Validate callback ID constants carefully in bindings/wrappers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P and socket-style networking interface.
- **Important symbols/config:** `ISteamNetworking`; `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handle types and states (`SNetSocket_t`, `ESNetSocketState`); interface version `SteamNetworking005`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing from `isteamclient.h`.
- **Integration role:** Transport for peer messaging and older listen/connect model.
- **Risks:** Marked as older model in comments; strict packet size expectations (~1200 bytes for UDP-like paths); session acceptance/callback handling required; relay behavior policy affects connectivity.
- **Study notes:** Distinguish session-less `SendP2PPacket` flow from deprecated socket-like flow when auditing code.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input handoff contracts between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; gradient enum; ARGB channel extraction macros.
- **Dependencies:** `cell/pad.h` and PS3 platform types (`DWORD`, `CellPadData` context implied).
- **Integration role:** Platform bridge: game supplies texture draw/update primitives, Steam drives overlay render and input capture.
- **Risks:** Platform-specific and likely dead in modern PC/Linux contexts; texture lifecycle requirements are strict (“must not evict” once uploaded).
- **Study notes:** Treat as archival/compatibility API unless PS3 targets are explicitly in scope.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamremotestorage.h`
- **Purpose:** Steam Cloud file I/O + Workshop/UGC publishing/subscription APIs.
- **Important symbols/config:** `ISteamRemoteStorage`; cloud size constants (`k_unMaxCloudFileChunkSize`), many UGC/workshop handle types and enums (`ERemoteStoragePlatform`, `EWorkshopFileType`, `EUGCReadAction`, etc.); interface version `STEAMREMOTESTORAGE_INTERFACE_VERSION012`; extensive callback set (`RemoteStorage*` structs).
- **Dependencies:** `isteamclient.h`; relies on many shared Steam types and callback IDs.
- **Integration role:** Unified client-side persistence and content distribution surface (cloud saves + workshop metadata and downloads).
- **Risks:** Large, mixed-responsibility API with many async result structs; workshop calls are legacy-style and easy to misuse; platform-specific sync methods guarded for PS3/server.
- **Study notes:** Separate simple cloud file calls from workshop publishing pipelines in design/docs to reduce complexity.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133x/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots in Steam screenshot library and optionally hook screenshot hotkey flow.
- **Important symbols/config:** `ISteamScreenshots`; `ScreenshotHandle`; limits (`k_nScreenshotMaxTaggedUsers`, etc.); `STEAMSCREENSHOTS_INTERFACE_VERSION002`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`; uses `PublishedFileId_t` for workshop tagging.
- **Integration role:** Media capture integration with overlay and metadata tagging.
- **Risks:** If `HookScreenshots(true)` is set, game must handle requests and submit images; thumbnail dimension constraints (`k_ScreenshotThumbWidth=200`) matter for library consistency.
- **Study notes:** Verify image format and tagging limits in any capture pipeline implementation.

