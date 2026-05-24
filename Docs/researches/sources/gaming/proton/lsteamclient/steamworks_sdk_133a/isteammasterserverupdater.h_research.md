# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteammasterserverupdater.h

Source group: `group-018061-b5903ea6a6e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (primarily tooling/debug workflows).
- **Important symbols/config:** `ISteamAppList`; `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`; interface tag `STEAMAPPLIST_INTERFACE_VERSION001`.
- **Dependencies:** `isteamclient.h` (callback IDs/macros/packing), `steamtypes.h` (`AppId_t`).
- **Integration role:** Optional interface fetched via `ISteamClient::GetISteamAppList`; emits install/uninstall callbacks.
- **Risks:** Access is explicitly restricted by Valve; string buffer sizing is caller-owned; build IDs are mutable backend data.
- **Study notes:** Callback IDs are `k_iSteamAppListCallbacks + {1,2}` via `DEFINE_CALLBACK` macros.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamapps.h`
- **Purpose:** App ownership/subscription, DLC, depots, launch params, and build metadata for the running app.
- **Important symbols/config:** `ISteamApps`; `BIsSubscribed*`, `BIsDlcInstalled`, `GetDLCCount`, `GetInstalledDepots`, `GetLaunchQueryParam`, `GetAppBuildId`; `STEAMAPPS_INTERFACE_VERSION007`.
- **Dependencies:** Steam scalar types (`AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`), callback packing from `isteamclient.h`.
- **Integration role:** Core entitlement/state checks used at startup, DLC UX, and runtime relaunch/param handling.
- **Risks:** Mixed sync/async behavior (e.g., proof key callbacks); reserved launch-param keys (`@`, `_`); free-weekend logic easy to misuse.
- **Study notes:** Key callbacks: `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamappticket.h`
- **Purpose:** Minimal interface to extract ownership ticket bytes plus field offsets for appid/steamid/signature.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** DRM/ownership verification path when raw ticket material is required.
- **Risks:** Caller parses raw buffer with version-coupled assumptions; security-sensitive data handling.
- **Study notes:** API returns indices/lengths, not parsed structs; treat interface version as ABI contract.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamclient.h`
- **Purpose:** Root Steam client factory/connection interface and callback macro/ID definitions.
- **Important symbols/config:** `ISteamClient` getters for all major interfaces; `HSteamPipe`, `HSteamUser`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`; callback ID ranges (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; platform packing (`VALVE_CALLBACK_PACK_SMALL/LARGE`).
- **Integration role:** Central entrypoint for interface acquisition/version negotiation in `lsteamclient`.
- **Risks:** ABI break risk from wrong pack mode or interface version; callback registration/hook misuse can destabilize runtime.
- **Study notes:** `DEFINE_CALLBACK` macro family encodes callback metadata; `END_DEFINE_CALLBACK_5` appears inconsistent (`BEGIN(4)`), worth auditing in this SDK snapshot.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamcontroller.h`
- **Purpose:** Native Steam Controller input/haptics API.
- **Important symbols/config:** `MAX_STEAM_CONTROLLERS`, button/touch bitmasks, packed `SteamControllerState001_t`, `ISteamController` methods (`Init`, `RunFrame`, `GetControllerState`, `TriggerHapticPulse`).
- **Dependencies:** `isteamclient.h` for packing and callback base.
- **Integration role:** Optional controller backend for games using Steam Controller-specific mappings.
- **Risks:** Packed struct and bitmask ABI must match exactly; hard-coded max controller count.
- **Study notes:** Callback section is mostly placeholder/commented; interface version string is generic (`STEAMCONTROLLER_INTERFACE_VERSION`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamfriends.h`
- **Purpose:** Friends/social identity, overlay actions, clan chat, rich presence, and follower APIs.
- **Important symbols/config:** `ISteamFriends`, `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich-presence limits, many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h` (IDs/enums/types).
- **Integration role:** High-surface social layer used by UI, invites, lobbies, chat, and overlay integration.
- **Risks:** Many async data dependencies (persona/avatar may be unavailable initially); returned `const char*` lifetimes are transient; broad callback handling complexity.
- **Study notes:** Callback IDs are dense in `k_iSteamFriendsCallbacks + ...`; this file is a key reference for social event flow.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamgamecoordinator.h`
- **Purpose:** Message queue API between game client and Game Coordinator backend.
- **Important symbols/config:** `EGCResults`; `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`; `SteamGameCoordinator001`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** App-specific protocol transport (e.g., matchmaking/inventory economies in Valve titles).
- **Risks:** Buffer sizing and message framing are caller-managed; no schema enforcement at this layer.
- **Study notes:** Event notifications are minimal: `GCMessageAvailable_t` and `GCMessageFailed_t`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamgameserver.h`
- **Purpose:** Dedicated/listen server login, authentication, server browser metadata, heartbeats, and compatibility.
- **Important symbols/config:** `ISteamGameServer`; login/auth methods (`LogOn*`, `SendUserConnectAndAuthenticate`, new auth session APIs), server flags (`k_unServerFlag*`), interface `SteamGameServer012`.
- **Dependencies:** `isteamclient.h` and shared Steam enums/types.
- **Integration role:** Server-side Steam identity/presence and anti-cheat/security posture for multiplayer titles.
- **Risks:** Old/new auth systems should not be mixed; several deprecated methods remain; incorrect heartbeat/query handling can delist server.
- **Study notes:** Callback set covers approve/deny/kick/policy/reputation/clan compatibility workflows.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamgameserverstats.h`
- **Purpose:** Server-authoritative per-user stats/achievement read/write path.
- **Important symbols/config:** `ISteamGameServerStats` (`RequestUserStats`, `SetUserStat`, `StoreUserStats`); `SteamGameServerStats001`.
- **Dependencies:** `isteamclient.h`, shared callback infrastructure.
- **Integration role:** Trusted server updates for competitive/progression systems.
- **Risks:** Writes only valid for officially trusted server ranges; must handle rejected/out-of-date stat uploads.
- **Study notes:** Callback bases are split (`k_iSteamGameServerStatsCallbacks` and one `k_iSteamUserStatsCallbacks + 8`), so event routing needs care.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser rendered into textures, with full input/event plumbing.
- **Important symbols/config:** `ISteamHTMLSurface`, `HHTMLBrowser`, cursor/key/mouse enums, mandatory response methods (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`), interface `_002`.
- **Dependencies:** `isteamclient.h` callback macros and packing.
- **Integration role:** In-game web UI/overlay-like browser embedding.
- **Risks:** High callback volume; strict required responses for some events; pixel buffer lifetime in `HTML_NeedsPaint_t` is short-lived.
- **Study notes:** Extensive callback catalog (`HTML_BrowserReady_t` through tooltip/cursor/window events) is central to implementation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamhttp.h`
- **Purpose:** Async HTTP client with streaming, cookies, headers/body access, and timeout controls.
- **Important symbols/config:** `ISteamHTTP`; request/cookie handles; `CreateHTTPRequest`, `SendHTTPRequest*`, `GetHTTPResponse*`, `SetHTTPRequestRequiresVerifiedCertificate`; interface version `002`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Game-side web/service calls without external HTTP stack.
- **Risks:** Must `ReleaseHTTPRequest` to avoid leaks; streaming APIs require exact offset/size handling; offline mode changes behavior to cache-only.
- **Study notes:** Completion/data/header callbacks use `k_iClientHTTPCallbacks + 1..3`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteaminventory.h`
- **Purpose:** Steam Inventory query, secure result serialization, item mutation, drops, and definition metadata APIs.
- **Important symbols/config:** `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `ISteamInventory` methods for async results, serialize/deserialize, generate/exchange/consume/trade, definition lookup; interface `V001`.
- **Dependencies:** `isteamclient.h` and shared Steam types (`EResult`, `CSteamID`).
- **Integration role:** Economy/inventory systems, including peer-verifiable ownership proofs.
- **Risks:** Result-handle lifecycle (`DestroyResult`) is mandatory; `GenerateItems` is intentionally insecure for production unless restricted; expired deserialized proofs require policy decisions.
- **Study notes:** Callback trio: `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteammasterserverupdater.h`
- **Purpose:** Explicitly disabled legacy header.
- **Important symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None (intended to fail inclusion).
- **Integration role:** Guardrail preventing use of removed API surface.
- **Risks:** Any transitive include will hard-fail compilation.
- **Study notes:** Treat as historical artifact; remove/avoid includes in modern code.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteammatchmaking.h`
- **Purpose:** Lobby APIs plus server-list query interfaces/callback contracts.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, lobby enums/filters, server-query callback interfaces, lobby callbacks (`LobbyEnter_t`, `LobbyCreated_t`, etc.), interface versions `SteamMatchMaking009` and `SteamMatchMakingServers002`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery path (favorites/history/lobbies/server browser).
- **Risks:** Callback object lifetime is critical (must cancel/release queries before destruction); asynchronous lobby metadata/state races.
- **Study notes:** Filter DSL for server lists is powerful but error-prone; lobby ownership/visibility rules are strict.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteammusic.h`
- **Purpose:** Control Steam client music playback from game.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; `SetVolume/GetVolume`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional quality-of-life integration with Steam Music subsystem.
- **Risks:** Feature availability is runtime-dependent (`BIsEnabled`); side effects are external to game audio.
- **Study notes:** Small interface and callback set; straightforward state machine.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteammusicremote.h`
- **Purpose:** Register game/app as a remote music source/controller exposed via Steam UI.
- **Important symbols/config:** `ISteamMusicRemote` methods for capabilities, playback state, queue/playlist, cover art/PNG icon; constants for name/image size.
- **Dependencies:** `isteamclient.h`, `isteammusic.h` (`AudioPlayback_Status`).
- **Integration role:** Bi-directional control path where Steam UI commands media app behavior.
- **Risks:** Large state-sync surface; binary image payload sizing/format validation required.
- **Study notes:** Some callback IDs in this snapshot use `k_iSteamMusicCallbacks` instead of `k_iSteamMusicRemoteCallbacks` (`WantsVolume/Selects*`), worth compatibility review.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P and socket-style networking abstraction (NAT traversal/relay).
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket/listen handles, `ISteamNetworking` sessionless + listen/connect APIs, interface `SteamNetworking005`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing from `isteamclient.h`.
- **Integration role:** Transport layer for peer traffic and older socket-like flows.
- **Risks:** Packet size ceilings and reliability semantics differ by send mode; NAT/firewall behavior can cause silent drops/timeouts; older socket API marked as legacy.
- **Study notes:** Core callbacks: `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input bridge between game engine and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost` texture/draw callbacks; `ISteamPS3OverlayRender` lifecycle/input/render API; color extraction macros.
- **Dependencies:** `cell/pad.h` (PS3 SDK), PS3 build environment.
- **Integration role:** Platform glue for overlay drawing and controller input arbitration on PS3.
- **Risks:** Strict texture lifetime/ownership expectations; platform-locked dependency.
- **Study notes:** Overlay can consume input (`BHandleCellPadData`), requiring game-side input gating.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs plus legacy Workshop/UGC publish/subscribe surface.
- **Important symbols/config:** file/UGC handles, cloud chunk limits (`k_unMaxCloudFileChunkSize`), platform flags, `ISteamRemoteStorage` (file ops, streaming writes, UGC read/download, workshop publish/update/enumerate), interface version `012`.
- **Dependencies:** `isteamclient.h`, shared Steam enums/types.
- **Integration role:** Save sync, cross-device storage, and content distribution workflows.
- **Risks:** Filename canonicalization to lowercase can surprise callers; large-file read/write constraints; many async callresults/callbacks increase state complexity.
- **Study notes:** Contains multiple compile-time size assertions tied to callback packing; callback namespace is `k_iClientRemoteStorageCallbacks`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots and optionally hook screenshot hotkey behavior.
- **Important symbols/config:** `ISteamScreenshots`; `WriteScreenshot`, `AddScreenshotToLibrary`, `HookScreenshots`, tagging APIs; `ScreenshotHandle`; thumb width constant `200`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Bridges in-game capture pipeline with Steam screenshot library/workflow.
- **Risks:** Hook mode transfers capture responsibility to game; format/dimension assumptions for uploaded assets.
- **Study notes:** Event pair: `ScreenshotReady_t` and `ScreenshotRequested_t`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_133a/isteamugc.h`
- **Purpose:** Newer Steam Workshop/UGC query, metadata, creator update, and subscription/download API.
- **Important symbols/config:** query/update handles, query enums (`EUGCQuery`, `EUserUGCList`, `EUGCMatchingUGCType`), `SteamUGCDetails_t`, `ISteamUGC`, interface `SteamUGC_INTERFACE_VERSION005`.
- **Dependencies:** `isteamclient.h`; relies on constants/types from remote storage headers (`PublishedFileId_t`, metadata limits).
- **Integration role:** Primary modern workshop path (details queries, create/update items, download/install subscriptions).
- **Risks:** Handle lifecycle and async callback choreography are nontrivial; app-id constraints apply on query/create operations; download/install states require polling + callbacks.
- **Study notes:** Callback sequence centers on `SteamUGCQueryCompleted_t`, `CreateItemResult_t`, `SubmitItemUpdateResult_t`, `ItemInstalled_t`, `DownloadItemResult_t`.

