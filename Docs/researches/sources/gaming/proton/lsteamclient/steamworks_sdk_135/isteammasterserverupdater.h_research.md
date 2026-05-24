# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteammasterserverupdater.h

Source group: `group-018071-cbba4eb5d53a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps and basic metadata (name, install dir, build ID).
- **Important symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t`/`SteamAppUninstalled_t` using `k_iSteamAppListCallbacks`.
- **Dependencies:** `isteamclient.h` (callback macros/base IDs), `steamtypes.h` (`AppId_t`).
- **Integration role:** Tooling/debug integrations can detect install/uninstall and map app IDs to local paths.
- **Risks:** API is explicitly permission-gated; consumers must handle unavailable interface and `-1` return paths.
- **Study notes:** Callback packing depends on `VALVE_CALLBACK_PACK_*` from `isteamclient.h`; include order matters.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamapps.h`
- **Purpose:** Core app entitlement/content interface (subscription, DLC, branch/build, depots, launch params, ownership).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION007`, `k_cubAppProofOfPurchaseKeyMax`, callbacks/structs like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Steam primitive types (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`) from shared Steam headers.
- **Integration role:** Runtime gatekeeper for feature unlocks, DLC install flow, branch-aware behavior, and launch-arg driven behavior.
- **Risks:** Many calls are async/callback-based; stale assumptions about install/build/ownership can cause logic bugs.
- **Study notes:** Comments reserve launch keys starting with `@` and `_`; caller key naming should avoid collisions.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamappticket.h`
- **Purpose:** Minimal private interface to read ownership ticket data and offsets for app ID/SteamID/signature.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` only.
- **Integration role:** DRM/ownership verification path that uses signed ticket blobs.
- **Risks:** Offset-based parsing is fragile if consumers assume layout beyond documented indices/sizes.
- **Study notes:** Contract implies “future-proof” via versioned interface, not via stable raw blob schema.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamclient.h`
- **Purpose:** Root factory/dispatcher for Steam interfaces, lifecycle handles (`HSteamPipe`, `HSteamUser`), callback ID namespaces, and callback struct macros.
- **Important symbols/config:** `ISteamClient`, `SteamClient017`, callback base enums (`k_iSteam*Callbacks`), `VALVE_CALLBACK_PACK_SMALL/LARGE`, `DEFINE_CALLBACK` macro family.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward-declares all major interface classes.
- **Integration role:** Central integration seam for retrieving typed interface versions across modules/processes.
- **Risks:** ABI sensitivity (packing/alignment asserts), strict interface version strings, and macro-heavy callback reflection can break on mismatch.
- **Study notes:** `END_DEFINE_CALLBACK_5()` uses `END_CALLBACK_INTERNAL_BEGIN( 4 )` while switching 0..4; worth verifying as potential macro bug/legacy quirk.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamcontroller.h`
- **Purpose:** Steam Controller action-set/action API (digital/analog actions, origins, haptics, per-controller handles).
- **Important symbols/config:** `ISteamController`, `SteamController003`, limits (`STEAM_CONTROLLER_MAX_*`), enums for source/mode/origin, packed action data structs.
- **Dependencies:** `isteamclient.h` for shared types/macros.
- **Integration role:** Input abstraction layer mapping physical controls to game-defined actions/prompts.
- **Risks:** Requires startup handle caching and repeated `RunFrame`; wrong assumptions on action availability can mis-handle input.
- **Study notes:** `ShowBindingPanel` depends on overlay/Big Picture availability; not guaranteed at runtime.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamfriends.h`
- **Purpose:** Large social graph/persona/presence/chat/overlay interface.
- **Important symbols/config:** `ISteamFriends`, `SteamFriends015`, friend/persona enums/flags, rich presence limits, many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameRichPresenceJoinRequested_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; extensive shared types (`CSteamID`, `SteamAPICall_t`, `EChatEntryType`, `EResult`).
- **Integration role:** Social UX backbone for invites, lobbies/chat handoff, overlays, and relationship-aware features.
- **Risks:** Many data points are eventually consistent and async-loaded (names/avatars/presence); must tolerate null/empty/late data.
- **Study notes:** Returned `const char*` pointers are transient per comments; callers should copy immediately if persistence needed.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamgamecoordinator.h`
- **Purpose:** Thin message queue API for app-specific Game Coordinator IPC.
- **Important symbols/config:** `ISteamGameCoordinator`, `SteamGameCoordinator001`, `EGCResults`, callbacks `GCMessageAvailable_t`/`GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Async command/event channel for game backend protocols.
- **Risks:** Caller-managed buffers and polling flow can drop/stall processing if queue handling is incorrect.
- **Study notes:** `RetrieveMessage` leaves head message queued on `BufferTooSmall`; retry logic must resize and re-read.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamgameserver.h`
- **Purpose:** Dedicated/listen server integration: login, auth, server browser metadata, heartbeats, and player/session management.
- **Important symbols/config:** `ISteamGameServer`, `SteamGameServer012`, server flags (`k_unServerFlag*`), auth/session methods, packet share methods, many server callbacks.
- **Dependencies:** `isteamclient.h` and shared Steam types/enums.
- **Integration role:** Authoritative server-side Steam identity/auth + master-server advertisement.
- **Risks:** Deprecated vs new auth API mixing is explicitly forbidden; misordered init/logon/property setup can cause invalid state.
- **Study notes:** `HandleIncomingPacket`/`GetNextOutgoingPacket` are critical for `GameSocketShare` mode firewall compatibility.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamgameserverstats.h`
- **Purpose:** Server-authoritative stats/achievements read-write for connected users.
- **Important symbols/config:** `ISteamGameServerStats`, `SteamGameServerStats001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Backend-safe stat mutation path for official servers.
- **Risks:** Writes only succeed for configured official servers and allowed stats; async result handling required for consistency.
- **Study notes:** `GSStatsUnloaded_t` callback ID uses `k_iSteamUserStatsCallbacks + 8`, not server-stats base; consumers should not hard-assume single namespace.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML browser surface API with input injection and rich callback stream.
- **Important symbols/config:** `ISteamHTMLSurface`, `STEAMHTMLSURFACE_INTERFACE_VERSION_003`, `HHTMLBrowser`, extensive `HTML_*` callbacks, mandatory response callbacks (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- **Dependencies:** `isteamclient.h` for callback macros and base IDs.
- **Integration role:** In-game web UI/embedded browser rendering into textures.
- **Risks:** Caller must respect strict callback-response contracts or browser flow can deadlock/block navigation/dialogs.
- **Study notes:** `HTML_NeedsPaint_t::pBGRA` lifetime is only until next `SteamAPI_RunCallbacks`.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamhttp.h`
- **Purpose:** Async HTTP client API with request handles, streaming mode, cookie containers, TLS options, and completion callbacks.
- **Important symbols/config:** `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION002`, handles (`HTTPRequestHandle`, `HTTPCookieContainerHandle`), callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Network fetch layer for game/service communication through Steam runtime.
- **Risks:** Must release request/cookie handles; body/header retrieval requires correct size probing; offline mode modifies behavior (cache-only hint).
- **Study notes:** Streaming requires `SendHTTPRequestAndStreamResponse` plus chunk reads via `GetHTTPStreamingResponseBodyData`.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteaminventory.h`
- **Purpose:** Steam Inventory async query, serialization, modification, trading, and item-definition metadata API.
- **Important symbols/config:** `ISteamInventory`, `STEAMINVENTORY_INTERFACE_V001`, core types (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`), callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`.
- **Dependencies:** `isteamclient.h`; uses many annotation macros (`METHOD_DESC`, `OUT_ARRAY_COUNT`, etc.) from broader SDK.
- **Integration role:** Secure item ownership/state sync and mutable economy operations.
- **Risks:** Result-handle lifecycle is manual (`DestroyResult`); some APIs are intentionally insecure/dev-oriented (`GenerateItems`) unless backend-restricted.
- **Study notes:** Header end comment says `#endif // ISTEAMCONTROLLER_H` (mismatch); likely typo but harmless preprocessor-wise.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteammasterserverupdater.h`
- **Purpose:** Explicitly disabled legacy header.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None.
- **Integration role:** Guardrail preventing use of removed API surface.
- **Risks:** Any inclusion is a hard compile failure.
- **Study notes:** Signals migration should be to `ISteamGameServer` heartbeat/advertisement paths.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteammatchmaking.h`
- **Purpose:** Lobby/favorites/matchmaking plus server-browser interfaces and response callback interfaces.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), lobby enums/filters, callback structs (`Lobby*`, `FavoritesListChanged_t`), query handles (`HServerListRequest`, `HServerQuery`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery and lobby orchestration across friend graph and server lists.
- **Risks:** Async callback object lifetime is critical; failing to `CancelQuery`/`CancelServerQuery` before object destruction can crash.
- **Study notes:** Search filters are prefix-logic capable (`and/or/nand/nor`) and easy to misuse if operand counts are wrong.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteammusic.h`
- **Purpose:** Control/query Steam client music playback.
- **Important symbols/config:** `ISteamMusic`, `STEAMMUSIC_INTERFACE_VERSION001`, `AudioPlayback_Status`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional in-game integration with Steam Music transport/volume state.
- **Risks:** Feature availability is runtime-dependent (`BIsEnabled`); should gate UI controls.
- **Study notes:** Volume contract is normalized `0.0..1.0`.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteammusicremote.h`
- **Purpose:** Expose a third-party/app music source to Steam Music UI (registration, queue/playlist/current track updates, control callbacks).
- **Important symbols/config:** `ISteamMusicRemote`, `STEAMMUSICREMOTE_INTERFACE_VERSION001`, name/icon size limits, many `MusicPlayer*` callbacks.
- **Dependencies:** `isteamclient.h`, `isteammusic.h` (`AudioPlayback_Status`).
- **Integration role:** Bidirectional bridge between app media engine and Steam’s remote music controls.
- **Risks:** Callback IDs for volume/queue/playlist select use `k_iSteamMusicCallbacks` (not remote namespace), likely intentional legacy or typo; consumers should trust constants, not assumptions.
- **Study notes:** Lifecycle requires register/deregister and activation success reporting.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P and socket-style networking API (sessionless packet mode + older listen/connect socket mode).
- **Important symbols/config:** `ISteamNetworking`, `SteamNetworking005`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles/types, callbacks (`P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer connectivity/NAT traversal and packet transport for multiplayer.
- **Risks:** Legacy API; packet size and reliability semantics must be respected; relay/firewall behavior can cause intermittent failures.
- **Study notes:** Comments mention `AcceptP2PPacketsFromUser()` but method is `AcceptP2PSessionWithUser()`; naming drift in docs.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only overlay rendering host contract between game engine and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, gradient enum, ARGB color extraction macros.
- **Dependencies:** `cell/pad.h` (PS3 input structs).
- **Integration role:** Platform-specific rendering/input handoff for Steam overlay on PS3.
- **Risks:** Stale platform path in modern builds; inclusion outside PS3 context likely problematic.
- **Study notes:** Input consumption contract (`BHandleCellPadData`) requires game to suppress its own input when overlay is active.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamremotestorage.h`
- **Purpose:** Steam Cloud file IO + UGC/workshop publishing/subscription/download APIs.
- **Important symbols/config:** `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION013`, cloud/UGC/workshop handle typedefs, many enums (`ERemoteStoragePlatform`, `EWorkshopFileType`, `EUGCReadAction`), very large callback set (`RemoteStorage*`).
- **Dependencies:** `isteamclient.h`; relies on many shared Steam enums/types.
- **Integration role:** Persistence and workshop ecosystem integration point.
- **Risks:** Complex async surface with many result types; filename canonicalization to lowercase can surprise cross-platform code; large-file chunking requirements are strict.
- **Study notes:** Contains compile-time size asserts for subscribed-files result, emphasizing ABI packing correctness.

### FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamscreenshots.h`
- **Purpose:** Screenshot capture/library tagging interface with optional game-hooked capture flow.
- **Important symbols/config:** `ISteamScreenshots`, `STEAMSCREENSHOTS_INTERFACE_VERSION002`, limits (`k_nScreenshotMaxTaggedUsers`, etc.), callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` (and indirectly `PublishedFileId_t` via Steam headers).
- **Integration role:** Integrates game screenshot pipeline with Steam overlay and community metadata tagging.
- **Risks:** If hooking is enabled, game must respond to `ScreenshotRequested_t`; otherwise user-triggered capture may be lost.
- **Study notes:** `AddScreenshotToLibrary` supports JPEG/TGA/PNG and expects 200px thumb width if thumbnail supplied.

