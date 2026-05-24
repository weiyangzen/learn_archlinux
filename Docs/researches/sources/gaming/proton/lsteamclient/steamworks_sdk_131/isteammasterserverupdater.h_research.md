# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteammasterserverupdater.h

Source group: `group-018053-3154829626ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps and app metadata (name, install dir, build ID).
- **Key symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t`/`SteamAppUninstalled_t` with base `k_iSteamAppListCallbacks`.
- **Dependencies:** `isteamclient.h` (callback macros/base IDs), `steamtypes.h` (`AppId_t`).
- **Integration role:** Optional tooling/debug surface (not general game runtime API), acquired through `ISteamClient::GetISteamAppList`.
- **Risks:** Marked “previously approved apps only”; runtime availability/permissions may differ across apps.
- **Study notes:** Watch callback packing (`VALVE_CALLBACK_PACK_*`) for ABI compatibility.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamapps.h`
- **Purpose:** App entitlement/state API: subscription, DLC ownership/install, depots, install dir, launch params, beta branch, corruption mark.
- **Key symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION006`, `k_cubAppProofOfPurchaseKeyMax`, callbacks/structs like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Steam base types (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`), callback base `k_iSteamAppsCallbacks`.
- **Integration role:** Core gatekeeping for feature unlocks, DLC UX, install/runtime diagnostics.
- **Risks:** Ownership vs installed are separate checks; launch param namespace reserves `@` and `_`; several calls are async and callback-driven.
- **Study notes:** Free-weekend logic and proof-of-purchase key flow are legacy-sensitive and policy-dependent.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamappticket.h`
- **Purpose:** Minimal private interface to retrieve ownership ticket blob plus offsets for app/steam IDs/signature.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, `AppId`-related values).
- **Integration role:** Supports DRM/ownership verification paths that need ticket parsing without exposing full format.
- **Risks:** Offset-based API is brittle if caller assumes structure beyond documented offsets/lengths.
- **Study notes:** Treat returned data as opaque signed blob; only consume documented indices and sizes.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamclient.h`
- **Purpose:** Root factory/connection interface for Steamworks subinterfaces and callback ABI definitions.
- **Key symbols/config:** `ISteamClient`, interface version `SteamClient016`, handle types `HSteamPipe`/`HSteamUser`, callback ID ranges (`k_iSteam*Callbacks`), callback macro system (`DEFINE_CALLBACK`, `END_DEFINE_CALLBACK_N`), pack policy macros.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; every other interface depends on this file’s callback IDs/macros.
- **Integration role:** Entry point for interface acquisition and global lifecycle/shutdown/frame pumping.
- **Risks:** ABI packing is critical cross-platform; macro misuse can silently break callback layout. `END_DEFINE_CALLBACK_5` appears to use `END_CALLBACK_INTERNAL_BEGIN(4)` (likely typo/risk).
- **Study notes:** Verify interface version strings exactly when binding; this header defines ecosystem-wide callback contract.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamcontroller.h`
- **Purpose:** Legacy/native Steam Controller runtime control (init, polling, state, haptics, override mode).
- **Key symbols/config:** `ISteamController`, `MAX_STEAM_CONTROLLERS=16`, `ESteamControllerPad`, `STEAMCONTROLLER_INTERFACE_VERSION`.
- **Dependencies:** `isteamclient.h`, `steamcontrollerpublic.h`.
- **Integration role:** Input subsystem bridge for Valve controller hardware in pre-Input API era.
- **Risks:** Minimal API, sparse callbacks; likely superseded in newer SDKs by Steam Input variants.
- **Study notes:** `Init` requires controller config VDF path; lifecycle requires explicit `Init/Shutdown`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamfriends.h`
- **Purpose:** Social graph + persona + overlay + rich presence + clan chat + follower APIs.
- **Key symbols/config:** `ISteamFriends`, interface `SteamFriends014`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich presence constants, many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameLobbyJoinRequested_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, types like `CSteamID`, `SteamAPICall_t`, chat enums.
- **Integration role:** Central social UX interface for in-game friends/status/invites/lobby-join flows.
- **Risks:** Heavy async behavior; many functions require preconditions (friend visibility, lobby membership). Pointer-returned strings are non-owning/ephemeral.
- **Study notes:** Overlay navigation APIs are string-keyed (`"chat"`, `"stats"`, etc.); validate keys carefully.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamgamecoordinator.h`
- **Purpose:** Message queue API to application-specific Game Coordinator backend.
- **Key symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`/`GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin transport layer for GC protobuf/binary protocol traffic.
- **Risks:** Buffer sizing and message-type demux are caller responsibility; queue-head behavior on `BufferTooSmall` must be handled to avoid stalls.
- **Study notes:** Typical loop is callback-triggered availability + repeated `RetrieveMessage`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamgameserver.h`
- **Purpose:** Dedicated/listen server identity, login, browser advertisement, client auth, and server networking glue.
- **Key symbols/config:** `ISteamGameServer`, interface `SteamGameServer012`, flags `k_unServerFlag*`, auth/session APIs, heartbeat controls, callback structs (`GSClientApprove_t`, `GSClientDeny_t`, etc.).
- **Dependencies:** `isteamclient.h` plus many shared types (`CSteamID`, `EResult`, deny/auth enums).
- **Integration role:** Core server-side Steam integration (master server visibility + VAC/auth + player lifecycle).
- **Risks:** Old and new auth paths coexist; comments warn not to mix systems. Some APIs deprecated/no-op. Ordering constraints before `LogOn`.
- **Study notes:** GameSocketShare path (`HandleIncomingPacket`/`GetNextOutgoingPacket`) is important for single-port firewall deployments.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamgameserverstats.h`
- **Purpose:** Server-authoritative per-user stat/achievement read-write API.
- **Key symbols/config:** `ISteamGameServerStats`, interface `SteamGameServerStats001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, shared result/user types.
- **Integration role:** Back-end sync path for official servers to update user progression.
- **Risks:** Writes only allowed for sanctioned server/IP ranges; invalid uploads can be rejected and require re-sync.
- **Study notes:** Request → mutate → store is async; design around callback confirmation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamhtmlsurface.h`
- **Purpose:** Off-screen embedded HTML browser rendering to texture plus full input/navigation callback model.
- **Key symbols/config:** `ISteamHTMLSurface`, `HHTMLBrowser`, interface `STEAMHTMLSURFACE_INTERFACE_VERSION_002`, large callback set (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.).
- **Dependencies:** `isteamclient.h` callback macros/types.
- **Integration role:** In-game web UI pipeline with app-controlled rendering, navigation allowlist, dialogs, clipboard/input.
- **Risks:** Mandatory callback responses (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`) or flows may deadlock. Raw BGRA buffers are transient until next callback pump.
- **Study notes:** Constant `INVALID_HTTMLBROWSER` appears misspelled (double `T`) and may propagate typo-based bugs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamhttp.h`
- **Purpose:** Async HTTP client API (request creation/config/send, optional streaming, response retrieval).
- **Key symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, interface `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h` (`EHTTPMethod`, `EHTTPStatusCode`).
- **Integration role:** Generic network utility layer for game-side web/API access through Steam client.
- **Risks:** Handle lifecycle must end with `ReleaseHTTPRequest`; streaming vs non-streaming retrieval APIs differ and are easy to misuse.
- **Study notes:** Comments note offline mode cache-only behavior; design fallback handling around `m_bRequestSuccessful` + status code.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed.
- **Key symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Build-time guard preventing legacy usage.
- **Risks:** Any inclusion is a hard compile failure.
- **Study notes:** Use game server APIs in `isteamgameserver.h` instead.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteammatchmaking.h`
- **Purpose:** Lobby lifecycle/search/chat APIs and server browser query interfaces/callback contracts.
- **Key symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), enums for lobby types/comparisons/distance, favorite flags, chat-state flags, extensive lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery/join orchestration for both lobby-first and server-list workflows.
- **Risks:** Async-heavy with ownership/membership preconditions; callback object lifetime management is critical to avoid use-after-free (explicitly documented).
- **Study notes:** Filter grammar for server queries is prefix boolean logic; easy source of subtle query mistakes.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteammusic.h`
- **Purpose:** Control Steam client music playback state and volume.
- **Key symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, interface `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lightweight media-control integration from game into Steam music subsystem.
- **Risks:** Feature may be unavailable depending on client/platform (`BIsEnabled`).
- **Study notes:** Volume normalized `0.0..1.0`; consume callback changes for UI sync.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteammusicremote.h`
- **Purpose:** Publish a custom remote music provider/controller to Steam UI.
- **Key symbols/config:** `ISteamMusicRemote`, name/icon limits (`k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`), interface `STEAMMUSICREMOTE_INTERFACE_VERSION001`, many user-intent callbacks.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Lets external player/service integrate transport controls and now-playing metadata with Steam.
- **Risks:** Callback IDs for several events use `k_iSteamMusicCallbacks` instead of `k_iSteamMusicRemoteCallbacks` (possible typo/ABI confusion risk).
- **Study notes:** Update flows are transaction-like (`WillChange` → set entries → `DidChange`) for queue/playlist/current entry.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P transport plus older socket-like networking abstraction.
- **Key symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles/types, interface `SteamNetworking005`, callbacks (`P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing macros.
- **Integration role:** Peer connectivity and packet transport for gameplay networking.
- **Risks:** API contains both preferred packet APIs and deprecated socket-style APIs; max packet sizes and reliability semantics must be respected.
- **Study notes:** Channel IDs multiplex over one session; explicit session acceptance/closure impacts resource lifecycle.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input bridge contracts between game and Steam overlay.
- **Key symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, color component macros, `EOverlayGradientDirection`.
- **Dependencies:** `cell/pad.h` (PS3 SDK), PS3 types (`DWORD`, `CellPadData`).
- **Integration role:** Platform-specific host interface for Steam overlay draw calls and input capture on PS3.
- **Risks:** Non-portable/platform-locked; texture lifetime rules are strict (“must not evict once uploaded”).
- **Study notes:** Game must suppress its own input when overlay consumes pad data.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamremotestorage.h`
- **Purpose:** Steam Cloud file I/O + UGC/workshop publishing/subscription APIs (legacy and broad).
- **Key symbols/config:** `ISteamRemoteStorage` (`STEAMREMOTESTORAGE_INTERFACE_VERSION012`), file size constants, platform flags, many UGC/workshop enums and callback structs.
- **Dependencies:** `isteamclient.h` for callback IDs/macros/types.
- **Integration role:** Persistence layer for save/config sync and workshop content distribution/metadata flows.
- **Risks:** Large API surface with mixed sync/async operations; strict file/chunk size limits; case-insensitive filename semantics can surprise callers.
- **Study notes:** Compile-time asserts on callback struct size indicate ABI sensitivity; handle lifecycle (`UGCReadAction`, stream handles) must be explicit.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamscreenshots.h`
- **Purpose:** Submit/tag screenshots and hook screenshot hotkey behavior.
- **Key symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, thumb width requirement (`k_ScreenshotThumbWidth=200`), interface `STEAMSCREENSHOTS_INTERFACE_VERSION002`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` and `PublishedFileId_t` from shared headers.
- **Integration role:** Integrates game capture pipeline with Steam screenshot library/workflow.
- **Risks:** If hook mode enabled, game must fulfill capture path or user screenshot action is lost.
- **Study notes:** Disk import supports JPEG/TGA/PNG; tagging constraints are explicitly bounded.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamugc.h`
- **Purpose:** Newer Steam Workshop/UGC query and item update API (companion/successor to RemoteStorage publishing paths).
- **Key symbols/config:** `ISteamUGC`, handles `UGCQueryHandle_t`/`UGCUpdateHandle_t`, enums for query/list/sort/update status, `SteamUGCDetails_t`, interface `STEAMUGC_INTERFACE_VERSION003`, callbacks for query/details/create/update/install.
- **Dependencies:** `isteamclient.h` plus many shared UGC/workshop constants/types.
- **Integration role:** Main structured API for discoverability, subscription management, and creator upload/update flows.
- **Risks:** Query handles need explicit release; many options only valid for specific query kinds.
- **Study notes:** Pagination is 1-based per comments; mixed creator/consumer app IDs must match running app constraints.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamunifiedmessages.h`
- **Purpose:** Binary serialized service RPC/notification channel via Steam client (primarily non-C++ interoperability use).
- **Key symbols/config:** `ISteamUnifiedMessages`, `ClientUnifiedMessageHandle`, interface `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Callback packing from `isteamclient.h`; shared `EResult`.
- **Integration role:** Generic typed-service transport for internal Steam “unified messages” backends.
- **Risks:** Manual response buffer sizing and handle release required; binary contract/schema managed externally.
- **Study notes:** Comments explicitly discourage typical game-side usage unless directed by Steam technical contact.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_131/isteamuser.h`
- **Purpose:** User identity/session/auth/voice/ticket APIs for a logged-in Steam client user.
- **Key symbols/config:** `ISteamUser` (`SteamUser017`), auth functions (`GetAuthSessionTicket`, `BeginAuthSession`, etc.), voice APIs, encrypted app ticket APIs, key callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared auth/result/id types.
- **Integration role:** Foundational user-facing interface used by gameplay auth, entitlement checks, and voice systems.
- **Risks:** Contains legacy and modern auth flows; incorrect handshake/order can desync server-client auth. Voice APIs require frequent polling and careful buffer handling.
- **Study notes:** Network state callbacks drive robustness; most services should be treated as async with failure-retry behavior.

