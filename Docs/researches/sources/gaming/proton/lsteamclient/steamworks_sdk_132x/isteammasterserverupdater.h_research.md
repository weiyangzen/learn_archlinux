# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteammasterserverupdater.h

Source group: `group-018057-e1f4fcd6b7d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps and basic install metadata.
- **Important symbols/config:** `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` (`k_iSteamAppListCallbacks + 1/+2`).
- **Dependencies:** `isteamclient.h` (callback macros, callback ID bases, packing macros), `steamtypes.h` (`AppId_t`, `uint32`).
- **Integration role:** Accessed via `ISteamClient::GetISteamAppList`; useful for launcher/debug tooling to discover installs.
- **Risks/study notes:** Explicitly access-controlled by Valve; callers must handle `-1` return on missing names/dirs and mutable build IDs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamapps.h`
- **Purpose:** App ownership/licensing/DLC/install state API for the running app context.
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION007`; constants like `k_cubAppProofOfPurchaseKeyMax`; callbacks/structs such as `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Uses Steam core types (`AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`) and callback packing from `isteamclient.h`.
- **Integration role:** Pulled from `ISteamClient::GetISteamApps`; typically gates content/features (DLC, beta branch, ownership, launch params).
- **Risks/study notes:** Ownership/install can diverge; launch params reserve `@` and `_` prefixes; build ID is backend-driven and not stable.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamappticket.h`
- **Purpose:** Private/versioned interface to extract ownership ticket data for DRM/ownership checks.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` primitive/Steam typedefs.
- **Integration role:** Gives raw signed ticket buffer plus offsets for app ID, steam ID, signature fields.
- **Risks/study notes:** Buffer/offset contract is low-level; callers must validate sizes and interface-version assumptions (`uint32` appid, `uint64` steamid are noted in comments).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamclient.h`
- **Purpose:** Root interface factory/lifecycle for Steamworks client-side interfaces and callback infrastructure.
- **Important symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`, callback ID ranges (`k_iSteam*Callbacks` enums), callback definition macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_n`), packing sentinel asserts.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; platform-specific packing selection (`VALVE_CALLBACK_PACK_SMALL/LARGE`).
- **Integration role:** Central access point (`GetISteam*` methods), user/pipe management (`HSteamPipe`, `HSteamUser`), and frame/callback plumbing.
- **Risks/study notes:** ABI-sensitive header; packing and callback IDs must match exactly across modules/architectures.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamcontroller.h`
- **Purpose:** Native Steam Controller input/haptics API (legacy generation).
- **Important symbols/config:** `ISteamController`; `MAX_STEAM_CONTROLLERS=16`; button bitmasks; packed `SteamControllerState001_t`; `STEAMCONTROLLER_INTERFACE_VERSION`.
- **Dependencies:** `isteamclient.h` for callback pack definitions.
- **Integration role:** Init/shutdown/runframe + poll state + trigger pad haptics + override config mode.
- **Risks/study notes:** Interface version string has no numeric suffix in this header; bitmask/state layout is ABI-critical.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamfriends.h`
- **Purpose:** Friend graph, persona, rich presence, overlay, clan chat, and follower APIs.
- **Important symbols/config:** Major enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`, `EUserRestriction`), `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`, many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; types like `CSteamID`, `CGameID`, `SteamAPICall_t`, `EChatEntryType`.
- **Integration role:** Social UX backbone; links with matchmaking/lobby flows and overlay entry points.
- **Risks/study notes:** Many returned `const char*` are transient; persona/avatar data is asynchronous and callback-driven.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamgamecoordinator.h`
- **Purpose:** Minimal message queue API between game client and game coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`; interface version `SteamGameCoordinator001`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** App-specific protobuf/binary message transport (send, poll size, retrieve).
- **Risks/study notes:** Manual buffer sizing required; if too small, message remains queued (`k_EGCResultBufferTooSmall`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamgameserver.h`
- **Purpose:** Dedicated/listen server registration, auth, heartbeat, and server browser metadata API.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; server flags (`k_unServerFlag*`); auth/session methods and many server callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`; Steam ID/auth/result enums/types from shared headers.
- **Integration role:** Full server lifecycle: init/login, advertise, authenticate users, update player/server state, NAT/shared-socket operation.
- **Risks/study notes:** Header warns not to mix old/new auth APIs; many values must be set pre-`LogOn`; callback namespace includes one callback on `k_iSteamUserCallbacks` (`GSPolicyResponse_t`), easy to miss.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamgameserverstats.h`
- **Purpose:** Server-authoritative user stats/achievement read-write for official game servers.
- **Important symbols/config:** `ISteamGameServerStats`; interface `SteamGameServerStats001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h` and shared Steam types.
- **Integration role:** Server requests/updates player stats and persists to Steam backend.
- **Risks/study notes:** Permission-limited to approved server ranges; asynchronous result handling required before trusting values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML renderer API for in-game surfaces/textures with full input/events.
- **Important symbols/config:** `ISteamHTMLSurface`; `HHTMLBrowser`; interface version `_002`; large callback set (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.); mandatory response calls (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- **Dependencies:** `isteamclient.h` (callback macros/packing).
- **Integration role:** Embedded browser integration for UI/store/help pages in game clients.
- **Risks/study notes:** `HTML_NeedsPaint_t::pBGRA` lifetime is short (until next callback pump); missing mandatory response calls can deadlock workflow.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with optional streaming and cookie containers.
- **Important symbols/config:** `ISteamHTTP`; request/cookie handles (`HTTPRequestHandle`, `HTTPCookieContainerHandle`); `STEAMHTTP_INTERFACE_VERSION002`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Game/client web calls without external HTTP stack, integrated with Steam callback model.
- **Risks/study notes:** Must `ReleaseHTTPRequest`; body/header retrieval is strict-size contract; offline mode modifies behavior (cache-only hint).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteaminventory.h`
- **Purpose:** Steam Inventory async query/mutation/trade/drop API plus definition/property lookup.
- **Important symbols/config:** `ISteamInventory`; item/result typedefs (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`), flags `ESteamItemFlags`, callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`, interface `STEAMINVENTORY_INTERFACE_V001`.
- **Dependencies:** `isteamclient.h`, shared types (`CSteamID`, `EResult`).
- **Integration role:** Runtime inventory sync, signed serialization for remote proof, consumables/crafting/promos/workshop-style drops.
- **Risks/study notes:** Heavy async handle lifecycle (`DestroyResult` required); some operations are intentionally insecure for prototyping (`GenerateItems`) and need backend restrictions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteammasterserverupdater.h`
- **Purpose:** Deprecated/removed.
- **Important symbols/config:** Only `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Acts as a hard compile-time guard against legacy include usage.
- **Risks/study notes:** Any transitive include of this file will break builds immediately.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteammatchmaking.h`
- **Purpose:** Lobby and server-list matchmaking interfaces plus callback contracts.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, lobby/search enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), callback interfaces for server query responses, many lobby callbacks (`LobbyEnter_t`, `LobbyMatchList_t`, etc.), interface versions `SteamMatchMaking009` and `SteamMatchMakingServers002`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Primary session discovery path (favorites/history, lobby metadata/chat, direct server query API).
- **Risks/study notes:** Asynchronous lifetime management is critical; docs repeatedly warn to cancel/release outstanding queries to avoid callback-to-destroyed-object crashes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteammusic.h`
- **Purpose:** Control/query Steam client music playback.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; interface `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Simple transport controls and volume integration for in-game UI.
- **Risks/study notes:** State is Steam-client global, not app-owned; consumers should treat it as optional capability (`BIsEnabled`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteammusicremote.h`
- **Purpose:** Expose a third-party music source to Steam’s music UI as a “remote”.
- **Important symbols/config:** `ISteamMusicRemote`; name/image limits (`k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`); capability toggles and queue/playlist update methods; interface `STEAMMUSICREMOTE_INTERFACE_VERSION001`.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Bi-directional control surface: app publishes playback state; Steam UI emits intent callbacks.
- **Risks/study notes:** Callback IDs for `MusicPlayerWantsVolume_t`/queue/playlist selection use `k_iSteamMusicCallbacks` instead of `k_iSteamMusicRemoteCallbacks`, which is unusual and worth verifying in surrounding SDK versions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamnetworking.h`
- **Purpose:** Legacy P2P/socket networking interface (sessionless P2P + older listen/connect socket APIs).
- **Important symbols/config:** `ISteamNetworking`; `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handle/types and state enums; interface `SteamNetworking005`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; callback packing via `isteamclient.h`.
- **Integration role:** Game-to-game transport with Steam NAT traversal/relay support and fallback.
- **Risks/study notes:** Header itself marks listen/connect API as older/deprecated direction; packet size and reliability semantics are strict.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input handoff contract between game and Steam.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB component macros.
- **Dependencies:** PS3 SDK header `cell/pad.h`.
- **Integration role:** Game supplies texture draw/update primitives; Steam overlay invokes them and consumes pad input when active.
- **Risks/study notes:** Platform-locked API; texture lifetime/eviction constraints are strict (“must not evict once uploaded”).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamremotestorage.h`
- **Purpose:** Steam Cloud file API + workshop/published-file and UGC download/workflow APIs.
- **Important symbols/config:** `ISteamRemoteStorage`; many handle/types (`UGCHandle_t`, `PublishedFileId_t`, update handles), platform/visibility/file type enums, read action enum, interface `STEAMREMOTESTORAGE_INTERFACE_VERSION012`, large callback surface (`RemoteStorage*` structs).
- **Dependencies:** `isteamclient.h` (types/macros), callback packing and compile-time assert macros.
- **Integration role:** Persistent cross-device files, sharing, workshop publish/subscribe/update, cloud sync status notifications.
- **Risks/study notes:** File naming is case-insensitive/lowercased; large-file chunk constraints matter; API surface mixes legacy and newer workshop flows, so version/usage discipline is important.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots in Steam screenshot library and hook screenshot hotkey flow.
- **Important symbols/config:** `ISteamScreenshots`; `ScreenshotHandle`; limits (`k_nScreenshotMaxTaggedUsers`, `k_ScreenshotThumbWidth`); interface `STEAMSCREENSHOTS_INTERFACE_VERSION002`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` (also reuses `PublishedFileId_t` for tagging).
- **Integration role:** Bridges game-rendered images into Steam media pipeline and social metadata.
- **Risks/study notes:** If `HookScreenshots(true)` is used, game must service capture flow; thumbnail width requirement is explicit when providing custom thumbnail.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_132x/isteamugc.h`
- **Purpose:** Steam Workshop/UGC query, publish/update, subscription, install/download management API.
- **Important symbols/config:** `ISteamUGC`; query/update handles; enums for query/list/sort/update status/item state/statistics; `SteamUGCDetails_t`; interface `STEAMUGC_INTERFACE_VERSION004`; callbacks (`SteamUGCQueryCompleted_t`, `CreateItemResult_t`, `DownloadItemResult_t`, etc.).
- **Dependencies:** `isteamclient.h`; relies on remote-storage-defined types/constants (`PublishedFileId_t`, `EWorkshopFileType`, visibility enums, document size constants).
- **Integration role:** Main modern workshop interface (creator + consumer paths), complementing older RemoteStorage workshop APIs.
- **Risks/study notes:** Handle lifecycle and paging must be managed carefully; this header still includes deprecated `RequestUGCDetails`, signaling mixed-era API overlap.

