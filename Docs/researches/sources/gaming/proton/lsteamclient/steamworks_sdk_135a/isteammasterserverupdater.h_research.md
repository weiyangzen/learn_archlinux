# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteammasterserverupdater.h

Source group: `group-018074-476058237899`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamapplist.h`
- **Purpose:** Restricted API to enumerate installed Steam apps and basic install metadata.
- **Important symbols/config:** `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t` / `SteamAppUninstalled_t` on `k_iSteamAppListCallbacks + {1,2}`.
- **Dependencies:** `isteamclient.h` (callback macros + callback base IDs), `steamtypes.h` (`AppId_t`, `uint32`).
- **Integration role:** Optional interface fetched through `ISteamClient::GetISteamAppList`; useful for tooling/debug UIs, not normal gameplay logic.
- **Risks:** Access restricted by Valve approval; string buffer APIs (`GetAppName`, `GetAppInstallDir`) require caller-managed sizing; build IDs are mutable.
- **Study notes:** Track callback packing requirements and version string matching during interface acquisition.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamapps.h`
- **Purpose:** Client app ownership/licensing/DLC/launch-parameter surface.
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION007`; max key size `k_cubAppProofOfPurchaseKeyMax`; callbacks/structs: `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`, activation-code result enums.
- **Dependencies:** Implicit `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, callback IDs from `isteamclient.h`.
- **Integration role:** Gate game features (DLC, ownership, beta branch, depots, install path) and react to launch query updates.
- **Risks:** Many results async; launch query params with `_`/`@` are reserved; install/ownership semantics differ (`BIsAppInstalled` != owned).
- **Study notes:** Distinguish “subscribed” vs “installed” vs “borrowed owner” (`GetAppOwner`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamappticket.h`
- **Purpose:** Minimal interface to extract app ownership ticket buffer and offsets for DRM/ownership checks.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` fixed-width types and app ID types.
- **Integration role:** Security-adjacent helper for consumers that verify signed ticket contents externally.
- **Risks:** Offset-based parsing is version-sensitive; caller must handle buffer sizing and signature offsets correctly.
- **Study notes:** Treat ticket as opaque signed blob; use returned indices/sizes rather than assuming struct layout.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamclient.h`
- **Purpose:** Root Steamworks client factory/router for all major interfaces.
- **Important symbols/config:** `ISteamClient`, handles `HSteamPipe`/`HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`, callback base ID namespace (`k_iSteam*Callbacks`), callback reflection macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_n`), packing sentinel/compile-time asserts.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; many forward-declared interface classes.
- **Integration role:** Central entry used by wrappers (`SteamAPI_Init`) to retrieve versioned interfaces.
- **Risks:** ABI-sensitive packing; wrong interface version string breaks retrieval; macro-generated callback metadata must stay consistent. `END_DEFINE_CALLBACK_5` appears inconsistent (`BEGIN(4)` then 5 switches), likely legacy bug/typo risk.
- **Study notes:** This file defines the callback ABI contract used across nearly all headers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamcontroller.h`
- **Purpose:** Native Steam Controller action-set/action-origin input API.
- **Important symbols/config:** Limits (`STEAM_CONTROLLER_MAX_*`), handle typedefs, enums (`EControllerSource*`, `EControllerActionOrigin`), `ControllerAnalogActionData_t` / `ControllerDigitalActionData_t`, `STEAMCONTROLLER_INTERFACE_VERSION "SteamController003"`.
- **Dependencies:** `isteamclient.h` for common types and interface retrieval.
- **Integration role:** Runtime input abstraction and UI prompt mapping via action origins.
- **Risks:** Requires init/shutdown lifecycle; action handles should be cached; packed structs include `bool` fields (ABI care).
- **Study notes:** Designed around Steam Controller-era model; compare against newer Steam Input APIs in later SDKs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamfriends.h`
- **Purpose:** Friends/persona/clan/chat/overlay/rich presence APIs.
- **Important symbols/config:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`; large enum surface (`EFriendRelationship`, `EPersonaState`, flags); many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, `FriendRichPresenceUpdate_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, chat/ID/result types from shared headers.
- **Integration role:** Social graph queries, overlay navigation, lobby/game join flows, rich presence and clan chat plumbing.
- **Risks:** Many calls depend on async data availability; returned `const char*` lifetimes are transient; friend visibility depends on relationship/context.
- **Study notes:** Separate synchronous reads from async fetch triggers (`RequestUserInformation`, call results, callbacks).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamgamecoordinator.h`
- **Purpose:** Message queue transport between game client and app-specific Game Coordinator service.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin message bus (send/check/retrieve) used by games with custom GC protocols.
- **Risks:** Manual buffer management and polling; `k_EGCResultBufferTooSmall` requires retry without dequeueing; no schema safety.
- **Study notes:** Pair callback-driven wakeup with robust decode framing in higher-level protocol layer.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamgameserver.h`
- **Purpose:** Dedicated/listen server auth, listing, heartbeat, and player/session management.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; server flags (`k_unServerFlag*`); authentication/session APIs and many game-server callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared auth/result/ID enums/types.
- **Integration role:** Core server-side Steam integration: login, VAC/security, master server advertisement, user auth/licensing.
- **Risks:** Old/new auth APIs should not be mixed; order-sensitive setup before `LogOn`; socket-share mode requires correct packet forwarding loop.
- **Study notes:** Distinguish control plane (Steam auth/listing) from game data plane; callbacks drive final auth decisions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamgameserverstats.h`
- **Purpose:** Server-authoritative user stats/achievements read/write and storage.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`; shared `EResult`, `CSteamID`, callback IDs.
- **Integration role:** Allows official servers to mutate whitelisted stats/achievements.
- **Risks:** Permissions restricted to approved official servers/IP ranges; async sequencing needed (`RequestUserStats` before reads/writes).
- **Study notes:** Handle `k_EResultInvalidParam` on store by re-reading canonical values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamhtmlsurface.h`
- **Purpose:** Offscreen embedded browser API (render-to-texture + input + browser events).
- **Important symbols/config:** `ISteamHTMLSurface`; browser handle `HHTMLBrowser`; `STEAMHTMLSURFACE_INTERFACE_VERSION_003`; large callback set (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, JS dialogs, scroll/cursor/tooltips).
- **Dependencies:** `isteamclient.h` callback macros/types.
- **Integration role:** In-game web UI, storefront/help/browser overlays controlled by the game.
- **Risks:** Mandatory response callbacks (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); raw BGRA pointer validity only until next callback pump.
- **Study notes:** Event loop discipline is critical; treat this as async browser process bridge, not synchronous widget.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamhttp.h`
- **Purpose:** Async HTTP client interface within Steam runtime.
- **Important symbols/config:** `ISteamHTTP`; request/cookie handles; `STEAMHTTP_INTERFACE_VERSION002`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Non-blocking web requests with optional streaming and cookie-container isolation.
- **Risks:** Must `ReleaseHTTPRequest`; body/header buffer sizing is manual; offline mode alters behavior (cache-only).
- **Study notes:** Choose `SendHTTPRequestAndStreamResponse` for large payloads; combine timeout APIs (`network activity` + `absolute`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteaminventory.h`
- **Purpose:** Steam Inventory query, secure serialization, and item mutation APIs.
- **Important symbols/config:** `ISteamInventory`; `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`; flags `ESteamItemFlags`; interface version `STEAMINVENTORY_INTERFACE_V001`; callbacks for result ready/full update/definition update.
- **Dependencies:** `isteamclient.h`, shared `EResult`, `CSteamID`.
- **Integration role:** Async inventory state retrieval, anti-forgery proof exchange (`SerializeResult`/`DeserializeResult`), promo/drop/trade/crafting flows.
- **Risks:** High-abuse APIs (`GenerateItems`, `ExchangeItems`, `ConsumeItem`) need backend restrictions; result handles must be destroyed.
- **Study notes:** Always validate ownership with `CheckResultSteamID` on deserialized remote proofs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteammasterserverupdater.h`
- **Purpose:** Explicitly disabled legacy header.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None by design.
- **Integration role:** Guard against accidental inclusion of obsolete API surface.
- **Risks:** Any include path to this file is a hard compile break.
- **Study notes:** Replace legacy master-server-updater usage with APIs exposed via `ISteamGameServer`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteammatchmaking.h`
- **Purpose:** Lobby/favorites matchmaking APIs plus server-list query callback interfaces.
- **Important symbols/config:** `ISteamMatchmaking`; `ISteamMatchmakingServers`; enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`, chat state flags); interface versions `SteamMatchMaking009` and `SteamMatchMakingServers002`; many lobby callbacks (`LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyCreated_t`, etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** End-user lobby lifecycle, metadata/chat, invites, and public/friends/history server discovery.
- **Risks:** Heavy async/callback orchestration; request handles and callback object lifetimes must be managed to avoid use-after-free.
- **Study notes:** Filter APIs are per-request and reset each `RequestLobbyList`; implement strict request-scoped filter construction.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteammusic.h`
- **Purpose:** Control/query Steam client music playback.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional integration for games/tools that coordinate with Steam Music player.
- **Risks:** Feature may be unavailable (`BIsEnabled`); callback-only notifications for state changes.
- **Study notes:** Keep logic tolerant of idle/paused states and external user control.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteammusicremote.h`
- **Purpose:** Expose third-party/local music service controls to Steam music remote UI.
- **Important symbols/config:** `ISteamMusicRemote`; registration/abilities/status/queue/playlist update methods; `STEAMMUSICREMOTE_INTERFACE_VERSION001`; callbacks for activation/player intents.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Bidirectional bridge: app publishes playback state/catalog; Steam UI sends control intents.
- **Risks:** Callback IDs for `MusicPlayerWantsVolume_t`/`Selects*` use `k_iSteamMusicCallbacks` instead of `k_iSteamMusicRemoteCallbacks` (collision/compatibility hazard).
- **Study notes:** Sequence updates with `WillChange`/`DidChange` pairs to keep remote UI coherent.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/session and older socket-style networking APIs.
- **Important symbols/config:** `ISteamNetworking`; `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, socket handles/states (`SNetSocket_t`, `ESNetSocketState`), `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback pack macros from `isteamclient.h`.
- **Integration role:** NAT traversal/relay-backed P2P messaging; compatibility socket model for older code.
- **Risks:** Packet size/ordering semantics vary by send mode; relay/firewall behavior can fail; old socket APIs are marked legacy.
- **Study notes:** Prefer session-less P2P methods in this header; keep channels/protocol framing explicit.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only overlay rendering/input host contract between game and Steam.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, color extraction macros.
- **Dependencies:** PS3 SDK header `cell/pad.h`.
- **Integration role:** Game provides rendering primitives; Steam overlay drives render/input consumption each frame.
- **Risks:** Platform-specific and obsolete for non-PS3 targets; incorrect input consumption handling can break gameplay input.
- **Study notes:** Relevant mainly for historical/portability analysis in this SDK snapshot.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamremotestorage.h`
- **Purpose:** Steam Cloud file I/O plus Workshop/UGC publishing/subscription/download APIs.
- **Important symbols/config:** `ISteamRemoteStorage`; cloud limits (`k_unMaxCloudFileChunkSize`), UGC/published file handles, many enums (`ERemoteStoragePlatform`, workshop enums, `EUGCReadAction`), interface version `STEAMREMOTESTORAGE_INTERFACE_VERSION013`, extensive callback set for sync/share/publish/download/votes.
- **Dependencies:** `isteamclient.h` and many shared Steam types/results.
- **Integration role:** Local/remote save sync, async file ops, and full Workshop content lifecycle.
- **Risks:** Very broad API with mixed responsibilities; strict size/chunk constraints; async result handling complexity; PS3-only sync methods gated by preprocessor.
- **Study notes:** Separate simple cloud-save usage from Workshop pipelines when mapping call flows.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_135a/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots and control screenshot capture hook behavior.
- **Important symbols/config:** `ISteamScreenshots`; `ScreenshotHandle`; constants for tagging/thumbnail width; interface version `STEAMSCREENSHOTS_INTERFACE_VERSION002`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` (and indirectly `PublishedFileId_t` usage for tagging workshop files).
- **Integration role:** Lets game intercept hotkey captures or submit files/raw RGB into Steam screenshot library.
- **Risks:** If `HookScreenshots(true)`, game must reliably fulfill capture requests; thumbnail constraints for provided preview.
- **Study notes:** Use callback result codes for persistence/error reporting before attaching metadata/tags.

