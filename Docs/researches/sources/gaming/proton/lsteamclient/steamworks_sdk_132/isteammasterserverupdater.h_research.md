# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteammasterserverupdater.h

Source group: `group-018055-2938135ac5be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps, names, install dirs, and per-app build IDs.
- **Key symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` / `SteamAppUninstalled_t` (`k_iSteamAppListCallbacks + 1/+2`).
- **Dependencies:** `isteamclient.h` for callback macros/packing and callback base IDs; `steamtypes.h` for `AppId_t`.
- **Integration role:** Tooling/debug-oriented companion to `ISteamApps`; exposed via `ISteamClient::GetISteamAppList`.
- **Risks:** Access-restricted API; string buffer sizing/return `-1`; callback packing must match `VALVE_CALLBACK_PACK_*`.
- **Study notes:** Distinguish this from ownership/subscription APIs in `ISteamApps`; this is inventory-of-installed-client-apps.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamapps.h`
- **Purpose:** Runtime app entitlement/install/DLC/branch/build metadata interface for the current user/app.
- **Key symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION007`, constants like `k_cubAppProofOfPurchaseKeyMax`; callbacks `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`, optional PS3 activation-code path.
- **Dependencies:** `AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, callback IDs from `isteamclient.h`.
- **Integration role:** Client license and content-state gatekeeper used by game startup, DLC UX, and launch-param handling.
- **Risks:** Async callback sequencing; stale assumptions (`GetAppBuildId` may change anytime); reserved launch param prefixes (`@`, `_`).
- **Study notes:** Separate checks: ownership (`BIsSubscribedApp`) vs installed state (`BIsAppInstalled`/`BIsDlcInstalled`).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamappticket.h`
- **Purpose:** Private versioned access to signed ownership ticket data with offsets to appid/steamid/signature.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, etc.).
- **Integration role:** Low-level DRM/ownership verification bridge for wrappers needing ticket introspection.
- **Risks:** Raw buffer/offset handling is error-prone; interface implies fixed implicit field sizes per version.
- **Study notes:** Treat as binary protocol surface; version drift can break parsers.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamclient.h`
- **Purpose:** Central factory/transport interface for all Steam subsystem interfaces and callback infrastructure.
- **Key symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`, `HSteamPipe`, `HSteamUser`, callback base enums (`k_iSteam*Callbacks`), callback reflection macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_*`), packing asserts.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; platform pack mode selection (`VALVE_CALLBACK_PACK_SMALL/LARGE`).
- **Integration role:** Entry point for lsteamclient shims; controls lifetime (`CreateSteamPipe`, `ConnectToGlobalUser`, `RunFrame`) and interface version negotiation.
- **Risks:** ABI sensitivity (packing/sizeof checks), wrong interface version strings, callback ID collisions, non-virtual destructor suppression caveat.
- **Study notes:** This header is the ABI contract root; many other headers assume it is included first.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamcontroller.h`
- **Purpose:** Native Steam Controller support (legacy API era).
- **Key symbols/config:** `ISteamController`, `MAX_STEAM_CONTROLLERS=16`, `ESteamControllerPad`, `STEAMCONTROLLER_INTERFACE_VERSION` (un-numbered literal string).
- **Dependencies:** `isteamclient.h`, `steamcontrollerpublic.h`.
- **Integration role:** Optional per-frame input/haptics path, initialized/shutdown separately from general Steam API.
- **Risks:** Legacy interface superseded in newer SDKs; controller index validity and explicit `RunFrame` expectations.
- **Study notes:** Minimal callback surface here; mostly pull-based state plus haptic command.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamfriends.h`
- **Purpose:** Large social graph/persona/overlay/chat/clan/follow APIs.
- **Key symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`, enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`, `EUserRestriction`), many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameRichPresenceJoinRequested_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, `CSteamID`, `SteamAPICall_t`, chat enums/types.
- **Integration role:** Core for friend list UX, invites, rich presence, in-overlay routing, clan chat bridging.
- **Risks:** Heavy async/event model; transient string pointer lifetimes; data availability depends on relationship/source presence.
- **Study notes:** Presence and overlay features are tightly coupled with callbacks; polling alone is insufficient.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamgamecoordinator.h`
- **Purpose:** Thin message-queue API for app-specific Game Coordinator traffic.
- **Key symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** High-level app protocols (e.g., economy/match systems) tunneled through Steam client backend.
- **Risks:** Buffer sizing and queue-head behavior (`BufferTooSmall` preserves message); logged-off and invalid-message handling.
- **Study notes:** Design is explicit send/poll/retrieve loop with callback hinting, not guaranteed push delivery of payloads.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamgameserver.h`
- **Purpose:** Full dedicated/listen server API: login, server metadata, auth, matchmaking visibility, heartbeat, compatibility.
- **Key symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`, server flags (`k_unServerFlag*`), auth flows (`SendUserConnectAndAuthenticate`, `BeginAuthSession`), socket-share functions, many GS callbacks.
- **Dependencies:** `isteamclient.h`; shared enums/types from public Steam headers.
- **Integration role:** Server-side counterpart to client APIs, including VAC/auth/licensing and master-server advertisement.
- **Risks:** Mixing old and new auth APIs is explicitly discouraged; network/firewall/socket-share complexity; callback-driven approval/deny race handling.
- **Study notes:** Initialization order matters (basic fields before `LogOn`); lifecycle and heartbeat control are central.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of player stats/achievements.
- **Key symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, callback IDs from both GameServerStats and UserStats ranges.
- **Integration role:** Lets official servers mutate stats for connected users and persist to Steam backend.
- **Risks:** Permission/config gating by official server IP ranges; stale/out-of-date rejection (`k_EResultInvalidParam` workflow).
- **Study notes:** Requires explicit refresh/reload cadence (`RequestUserStats`) for non-auto-updated users.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser rendered to textures with full input and callback plumbing.
- **Key symbols/config:** `ISteamHTMLSurface`, `HHTMLBrowser`, `STEAMHTMLSURFACE_INTERFACE_VERSION_002`, many callbacks (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, `HTML_JSAlert_t`, etc.), `EHTMLMouseButton`, `EMouseCursor`, `EHTMLKeyModifiers`.
- **Dependencies:** `isteamclient.h` callback macros and base IDs.
- **Integration role:** In-game web UI surface (navigation, rendering updates, JS dialogs, popup/control handling).
- **Risks:** Mandatory response callbacks (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); transient BGRA buffer validity tied to callback loop.
- **Study notes:** This is event-heavy immediate-mode rendering; consumers must implement robust callback dispatch.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction (request building, send, streaming, cookies, TLS policy, timeouts).
- **Key symbols/config:** `ISteamHTTP`, request/cookie handles, `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Game/client-side web requests via Steam process with unified callback model.
- **Risks:** Must `ReleaseHTTPRequest`; split between non-streaming and streaming body APIs; offline-mode behavior adds cache-control and may avoid network.
- **Study notes:** Context values are primary correlation mechanism for multi-request pipelines.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteaminventory.h`
- **Purpose:** Steam Inventory async query/manipulation, serialization/authentication, promo/drop/trade, definition metadata.
- **Key symbols/config:** `ISteamInventory`, result handles (`SteamInventoryResult_t`), item IDs/defs, `STEAMINVENTORY_INTERFACE_V001`, callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`.
- **Dependencies:** `isteamclient.h`; `EResult`, `CSteamID`, macro annotations.
- **Integration role:** Full item-economy API spanning client display, secure item proof exchange, and mutable operations.
- **Risks:** Handle lifecycle leaks if `DestroyResult` omitted; insecure/dev-oriented methods (`GenerateItems`) need backend restriction; expiration semantics on deserialized results.
- **Study notes:** Security model depends on signed serialized results plus SteamID verification on receive.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed.
- **Key symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None (intentionally unusable).
- **Integration role:** Guardrail preventing accidental inclusion of obsolete API.
- **Risks:** Any build path that still includes it will hard-fail compile.
- **Study notes:** Server update functionality now lives in `ISteamGameServer` APIs.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteammatchmaking.h`
- **Purpose:** Lobby matchmaking plus server-list query APIs and callback interfaces.
- **Key symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), interface versions (`SteamMatchMaking009`, `SteamMatchMakingServers002`), callback structs (`LobbyEnter_t`, `LobbyMatchList_t`, etc.), server query callback interfaces.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Primary multiplayer discovery path (favorites/history + lobby metadata/chat + direct server browser).
- **Risks:** Async callback object lifetime hazards (must cancel/release queries before destruction); filter semantics are stateful and reset per `RequestLobbyList`.
- **Study notes:** Distinct paradigms coexist: Steam callback structs and custom callback interfaces for large server-list operations.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteammusic.h`
- **Purpose:** Control Steam client music playback from game.
- **Key symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional media-control bridge for overlay/client music.
- **Risks:** Minimal; mainly state sync and user-control conflicts.
- **Study notes:** Small surface; use `GetPlaybackStatus` rather than inferring from boolean helpers only.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteammusicremote.h`
- **Purpose:** Register game/app as a remote music provider controllable through Steam UI.
- **Key symbols/config:** `ISteamMusicRemote`, capability toggles, queue/playlist/current-entry update methods, `STEAMMUSICREMOTE_INTERFACE_VERSION001`, callbacks for play/pause/next/etc.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Rich two-way control channel between Steam client music UI and app media engine.
- **Risks:** Callback ID inconsistency: several callbacks use `k_iSteamMusicCallbacks` instead of `k_iSteamMusicRemoteCallbacks` (`WantsVolume`, `SelectsQueueEntry`, `SelectsPlaylistEntry`), potential wiring/dispatch bug source.
- **Study notes:** Requires strict state machine sequencing (`WillChange`/`DidChange`) for queue/playlist and current entry.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamnetworking.h`
- **Purpose:** Legacy P2P/sessionless packet API plus older socket-style API.
- **Key symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles/states/types, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback pack macros.
- **Integration role:** Game client networking via Steam NAT traversal/relay; backward-compatible connection model.
- **Risks:** Deprecated older socket interface still exposed; MTU and reliability tradeoffs; relay/firewall behavior can surprise latency/perf.
- **Study notes:** Prefer packet API path in this header’s own guidance; explicit channeling is logical routing, not separate physical connections.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only overlay rendering/input host contract between game and Steam.
- **Key symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB component macros.
- **Dependencies:** `cell/pad.h`, PS3 types (`DWORD`, `CellPadData`).
- **Integration role:** Platform-specific bridge letting Steam overlay draw via game renderer and consume controller input.
- **Risks:** Platform lock-in and input ownership handoff complexity (`BHandleCellPadData` semantics).
- **Study notes:** Texture lifetime rules are strict (uploaded textures must remain valid until Steam requests deletion).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamremotestorage.h`
- **Purpose:** Steam Cloud file API + legacy Workshop publishing/subscription/UGC download APIs.
- **Key symbols/config:** `ISteamRemoteStorage`, size limits (`k_unMaxCloudFileChunkSize`), handles (`UGCHandle_t`, `PublishedFileId_t`, stream handles), many workshop enums, `STEAMREMOTESTORAGE_INTERFACE_VERSION012`, extensive callback set (`RemoteStorage*`).
- **Dependencies:** `isteamclient.h`; compile-time assert macro from `isteamclient.h` used for struct size validation.
- **Integration role:** Persistence/sync layer for save data and older UGC/workshop operations.
- **Risks:** Large, mixed-responsibility API; async complexity; platform-specific code paths (`_PS3`/`_SERVER`); strict file/chunk constraints.
- **Study notes:** Case-insensitive filename normalization and explicit cloud enable flags can affect cross-platform save behavior.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots and optionally intercept screenshot hotkey flow.
- **Key symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, limits (`k_nScreenshotMaxTaggedUsers`, thumbnail width `k_ScreenshotThumbWidth`), interface version `STEAMSCREENSHOTS_INTERFACE_VERSION002`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`, uses `PublishedFileId_t`.
- **Integration role:** Bridges in-game capture with Steam screenshot library/upload metadata.
- **Risks:** If hooking is enabled, game must fulfill capture path; format/thumbnail constraints for library additions.
- **Study notes:** Handle validity is process-lifetime scoped; tagging happens after successful add/write callback.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamugc.h`
- **Purpose:** Newer Workshop/UGC query and item update API (relative to legacy RemoteStorage UGC paths).
- **Key symbols/config:** `ISteamUGC`, query/update handles, enums (`EUGCMatchingUGCType`, `EUserUGCList`, `EUGCQuery`, `EItemUpdateStatus`), `SteamUGCDetails_t`, interface `STEAMUGC_INTERFACE_VERSION003`, callbacks `SteamUGCQueryCompleted_t`, `CreateItemResult_t`, `SubmitItemUpdateResult_t`, `ItemInstalled_t`.
- **Dependencies:** `isteamclient.h`; relies on types/constants from remote storage/workshop domain.
- **Integration role:** Main programmable Workshop creator/consumer flow for subscriptions and content updates.
- **Risks:** Multi-step update transactions require correct sequencing; pagination/filters can be misapplied; cache-age controls affect freshness.
- **Study notes:** Coexists with legacy RemoteStorage workshop APIs; integrations should avoid mixing assumptions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_132/isteamunifiedmessages.h`
- **Purpose:** Generic binary RPC/notification channel (“unified messages”) through Steam client.
- **Key symbols/config:** `ISteamUnifiedMessages`, `ClientUnifiedMessageHandle`, `k_InvalidUnifiedMessageHandle`, interface version `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Implicitly depends on Steam types like `EResult`/`uint32` via inclusion context from `isteamclient.h` in typical usage (though not directly included here).
- **Integration role:** Backend service method bridge for non-C++ or custom protocol consumers.
- **Risks:** Manual response buffer sizing and explicit handle release; response readiness polling required.
- **Study notes:** API is low-level transport only; schema/serialization contract is external to this header.

