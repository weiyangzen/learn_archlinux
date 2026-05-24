# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteammasterserverupdater.h

Source group: `group-018063-34994c8cbf14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps, names, install dirs, and build IDs.
- **Important symbols/configuration:** `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` on `k_iSteamAppListCallbacks + {1,2}`.
- **Dependencies:** `isteamclient.h` (callback base IDs/macros, packing macros), `steamtypes.h` (`AppId_t`, `uint32`).
- **Integration role:** Retrieved from `ISteamClient::GetISteamAppList`; mainly tooling/debug-support surface rather than gameplay runtime.
- **Risks:** Access is policy-restricted; string buffer sizing is caller-managed; `GetAppBuildId` is explicitly volatile; callback packing must match platform.
- **Study notes:** Compare overlap with `ISteamApps` (`GetAppInstallDir`, build info) to avoid redundant usage.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamapps.h`
- **Purpose:** App entitlement/runtime metadata API (ownership, DLC, depots, beta branch, launch params, install status).
- **Important symbols/configuration:** `ISteamApps`; `k_cubAppProofOfPurchaseKeyMax`; `STEAMAPPS_INTERFACE_VERSION007`; callbacks/structs `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Steam core types (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`) via shared headers/include order.
- **Integration role:** Common client-side gatekeeper for DLC/install/branch-aware behavior and launch parameter parsing.
- **Risks:** Async callback handling required for key/code flows; ownership/install can diverge; launch param key namespaces (`@`, `_`) have reserved semantics.
- **Study notes:** Distinguish immediate bool APIs vs callback/callresult APIs; map each to game startup vs runtime checks.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamappticket.h`
- **Purpose:** Private versioned access to app ownership ticket blob metadata for DRM/ownership checks.
- **Important symbols/configuration:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for integral Steam typedefs.
- **Integration role:** Low-level authenticity path; returns raw buffer plus offsets for app ID/SteamID/signature.
- **Risks:** Caller must handle buffer sizing and offset parsing correctly; format relies on interface-version assumptions.
- **Study notes:** Treat returned offsets as ABI-bound contract; keep parsing tightly version-scoped.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamclient.h`
- **Purpose:** Root Steam client factory/transport interface; creates pipes/users and exposes all subsystem interfaces.
- **Important symbols/configuration:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`; `HSteamPipe`, `HSteamUser`; callback base enums (`k_iSteam*Callbacks`); callback definition macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_*`); platform pack policy `VALVE_CALLBACK_PACK_SMALL/LARGE`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Central ABI boundary used by wrappers (`SteamAPI_Init` path) and explicit multi-version loading.
- **Risks:** Version string mismatch breaks interface acquisition; packing/alignment mismatches break callback structs; macro quality issues exist (notably `END_DEFINE_CALLBACK_5` appears inconsistent).
- **Study notes:** This header defines callback ID namespaces used everywhere else; study first before per-interface callbacks.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamcontroller.h`
- **Purpose:** Native Steam Controller input/haptics interface.
- **Important symbols/configuration:** `MAX_STEAM_CONTROLLERS`; button/touch bitmask constants; `SteamControllerState001_t`; `ESteamControllerPad`; `STEAMCONTROLLER_INTERFACE_VERSION`.
- **Dependencies:** `isteamclient.h` for packing/callback macros.
- **Integration role:** Optional controller polling path (`Init`, `RunFrame`, `GetControllerState`, `TriggerHapticPulse`).
- **Risks:** Legacy API surface; fixed bitmask semantics and packed struct assumptions; interface version string is generic/non-numeric.
- **Study notes:** Prefer packet-number change detection (`unPacketNum`) to avoid unnecessary processing.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamfriends.h`
- **Purpose:** Social graph/persona/clan/chat/overlay API.
- **Important symbols/configuration:** `ISteamFriends`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; rich presence limits; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`; extensive callbacks (`PersonaStateChange_t` through `SetPersonaNameResponse_t`).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`.
- **Integration role:** Cross-cuts UI, invites, matchmaking/lobby flows, avatars, presence, clan chat, follower APIs.
- **Risks:** Many APIs are async or eventually consistent; returned `const char*` lifetimes are transient; permissions/restrictions vary by user state.
- **Study notes:** Group usage into persona, friends list, overlay actions, clan/chat, and rich presence to reduce integration complexity.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamgamecoordinator.h`
- **Purpose:** Message queue interface between game client and app-specific Game Coordinator backend.
- **Important symbols/configuration:** `EGCResults`; `ISteamGameCoordinator` (`SendMessage`, `IsMessageAvailable`, `RetrieveMessage`); `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin transport abstraction for protocol-specific payloads handled by the game.
- **Risks:** Caller must own message framing/schema; buffer-too-small behavior requires retry without dropping queue head.
- **Study notes:** Pair callback-driven wakeup with pull-based `RetrieveMessage` loop.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamgameserver.h`
- **Purpose:** Dedicated/listen server Steam integration (logon, auth, server browser metadata, heartbeats, compatibility).
- **Important symbols/configuration:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; server flags (`k_unServerFlag*`); auth APIs (legacy and newer session-ticket flow); GameSocketShare packet APIs.
- **Dependencies:** `isteamclient.h` plus shared Steam public enums/types.
- **Integration role:** Server-side counterpart to client APIs; drives presence in master server lists and validates players.
- **Risks:** Strict call ordering (set identity fields before logon); do not mix old/new auth models incorrectly; networking/heartbeat misconfig can make server invisible or insecure.
- **Study notes:** Separate startup config, login lifecycle, player auth lifecycle, and heartbeat lifecycle in implementation design.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamgameserverstats.h`
- **Purpose:** Game-server-authorized read/write path for player stats/achievements.
- **Important symbols/configuration:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lets official servers update player progression under Steam backend constraints.
- **Risks:** Writes only accepted for authorized server ranges/stat definitions; must handle `k_EResultInvalidParam` resync behavior.
- **Study notes:** Build robust retry/resync path after failed store callbacks.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML renderer to texture with input/event bridge.
- **Important symbols/configuration:** `ISteamHTMLSurface`; `HHTMLBrowser`; callback-heavy event model (`HTML_BrowserReady_t`, `HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.); `STEAMHTMLSURFACE_INTERFACE_VERSION_003`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** In-game browser/overlay content rendering and interaction.
- **Risks:** High callback throughput; some callbacks require mandatory response (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); raw paint buffer pointer lifetime is short.
- **Study notes:** Treat it as event-driven UI subsystem; copy frame data immediately on paint callbacks.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamhttp.h`
- **Purpose:** Steam-managed async HTTP client with request handles, streaming mode, and cookie containers.
- **Important symbols/configuration:** `HTTPRequestHandle`, `HTTPCookieContainerHandle`; `ISteamHTTP`; `STEAMHTTP_INTERFACE_VERSION002`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Network IO path tied to Steam client state (including offline-mode cache behavior).
- **Risks:** Must release request handles; streaming vs non-streaming body APIs are mutually constrained; timeout/cert settings are explicit opt-in APIs.
- **Study notes:** Standardize lifecycle: create -> configure -> send -> consume callbacks/body -> release.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteaminventory.h`
- **Purpose:** Steam Inventory querying, secure serialization, and item mutation/trading APIs.
- **Important symbols/configuration:** `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamItemDetails_t`, `SteamInventoryResult_t`; `ESteamItemFlags`; async callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`; `STEAMINVENTORY_INTERFACE_V001`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Core in-game economy/inventory state sync and proof transport between clients.
- **Risks:** Result handle lifecycle (`DestroyResult`) is mandatory; mutation APIs like `GenerateItems` are intentionally insecure unless backend-restricted; expired deserialized results require policy decisions.
- **Study notes:** Split use into read-model (query/serialize) and write-model (consume/exchange/trade) with stricter server-side policy on writes.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteammasterserverupdater.h`
- **Purpose:** Hard deprecation stub.
- **Important symbols/configuration:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None by design.
- **Integration role:** Build-time guard preventing legacy include usage.
- **Risks:** Any include will fail compilation immediately.
- **Study notes:** Remove legacy references; use `ISteamGameServer` heartbeat/query APIs instead.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteammatchmaking.h`
- **Purpose:** Client matchmaking API for favorites, lobbies, and server browser query interfaces.
- **Important symbols/configuration:** `ISteamMatchmaking`, `ISteamMatchmakingServers`; enums `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`; callback interfaces (`ISteamMatchmakingServerListResponse`, etc.); Steam callbacks (`Lobby*`, `FavoritesListChanged_t`, etc.); interface versions `SteamMatchMaking009` / `SteamMatchMakingServers002`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Main lobby orchestration + classic server list discovery.
- **Risks:** Callback-object lifetime management is critical (`CancelQuery`/`CancelServerQuery` before destruction); filter expression encoding is error-prone.
- **Study notes:** Treat lobbies and server-list APIs as separate paradigms with different callback models.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteammusic.h`
- **Purpose:** Control/query Steam client music playback.
- **Important symbols/configuration:** `ISteamMusic`; `AudioPlayback_Status`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`; `STEAMMUSIC_INTERFACE_VERSION001`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional in-game controls mirrored to Steam music subsystem.
- **Risks:** Feature availability can be disabled (`BIsEnabled`); minimal callback payload means polling may still be needed.
- **Study notes:** Keep controls resilient to idle/undefined states.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteammusicremote.h`
- **Purpose:** Expose an external/ingame music remote to Steam UI with capabilities, queue, and playlist metadata.
- **Important symbols/configuration:** `ISteamMusicRemote`; name/icon limits; remote activation callbacks (`MusicPlayerRemoteWillActivate_t`, etc.); `STEAMMUSICREMOTE_INTERFACE_VERSION001`.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Bidirectional bridge: app publishes playback state; Steam UI issues user intents via callbacks.
- **Risks:** Transaction-like update sequencing (`WillChange`/`DidChange`) must be respected; callback ID usage appears mixed between music and music-remote callback bases in some entries.
- **Study notes:** Model this as a state-sync protocol, not simple command API.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/session networking plus older listen/connect socket abstraction.
- **Important symbols/configuration:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`; socket handles/types (`SNetSocket_t`, `SNetListenSocket_t`), `ESNetSocketState`; `ISteamNetworking`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`; interface `SteamNetworking005`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer comms and NAT traversal path in older SDK generations.
- **Risks:** Deprecation trajectory; strict packet size assumptions (~1200 bytes); explicit accept/close session management required to avoid leaked/blocked sessions.
- **Study notes:** Prefer packet-channel discipline and clear reliable/unreliable separation per message type.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific contract between Steam overlay and game renderer/input.
- **Important symbols/configuration:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; gradient/color helper macros; `CellPadData` input hook.
- **Dependencies:** `cell/pad.h` (PS3 SDK).
- **Integration role:** Game provides draw/update texture primitives; Steam overlay drives render/input interception.
- **Risks:** Platform-locked API; texture lifetime guarantees required; incorrect input handoff can trap or leak controls.
- **Study notes:** Keep overlay render pass and pad handling isolated from core engine input stack.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamremotestorage.h`
- **Purpose:** Steam Cloud file IO + legacy Workshop/UGC publishing/subscription APIs.
- **Important symbols/configuration:** Cloud limits (`k_unMaxCloudFileChunkSize`), filename/tag/title limits, `UGCHandle_t`, `PublishedFileId_t`, `UGCFileWriteStreamHandle_t`; many enums (`ERemoteStoragePlatform`, `EWorkshopFileType`, `EUGCReadAction`, etc.); large callback set (`RemoteStorage*`).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Save sync, UGC downloads, and older workshop operations prior to/alongside `ISteamUGC`.
- **Risks:** Async surface is large and easy to misuse; case-insensitive filename normalization may surprise callers; large-file read/write requires chunked handling for memory/perf.
- **Study notes:** Separate cloud-save operations from workshop publishing in architecture to reduce coupling.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamscreenshots.h`
- **Purpose:** Add/capture screenshots into Steam library and attach metadata tags.
- **Important symbols/configuration:** `ScreenshotHandle`; limits (`k_nScreenshotMaxTaggedUsers`, thumbnail width `k_ScreenshotThumbWidth`); `ISteamScreenshots`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`; interface `STEAMSCREENSHOTS_INTERFACE_VERSION002`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Screenshot pipeline integration with overlay and social tagging.
- **Risks:** If screenshot hook is enabled, game must fulfill capture path; file format and thumbnail constraints must be met.
- **Study notes:** Decide early whether to let overlay capture or fully own capture in-game.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_133b/isteamugc.h`
- **Purpose:** Newer Steam Workshop/UGC query, creation, update, subscribe/download API.
- **Important symbols/configuration:** `UGCQueryHandle_t`, `UGCUpdateHandle_t`; query/user/list enums (`EUGCQuery`, `EUserUGCList`, `EItemState`, `EItemUpdateStatus`); `SteamUGCDetails_t`; callbacks `SteamUGCQueryCompleted_t`, `CreateItemResult_t`, `SubmitItemUpdateResult_t`, `ItemInstalled_t`, `DownloadItemResult_t`; interface `STEAMUGC_INTERFACE_VERSION005`.
- **Dependencies:** `isteamclient.h` and remote-storage shared types.
- **Integration role:** Primary modern path for workshop discovery/subscription and creator publishing workflow.
- **Risks:** Query handles must be released; many options alter server-side response payload and performance; install/update state transitions are async and callback-gated.
- **Study notes:** Treat query pipeline, creator pipeline, and consumer pipeline as separate modules with explicit state machines.

