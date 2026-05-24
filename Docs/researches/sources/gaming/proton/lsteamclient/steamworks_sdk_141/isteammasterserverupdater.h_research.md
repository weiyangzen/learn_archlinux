# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_141/isteammasterserverupdater.h

Source group: `group-018095-fcc89fe9343b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps and app metadata (name, install dir, build ID), mainly for tooling/debug workflows.
- **Important symbols/config:** `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t` / `SteamAppUninstalled_t` with IDs based on `k_iSteamAppListCallbacks`.
- **Dependencies:** `isteamclient.h` (callback macros, callback ID bases, packing macros), `steamtypes.h` (`AppId_t`, numeric types).
- **Integration role:** Accessed via `ISteamClient::GetISteamAppList`; complements `ISteamApps` by exposing broad local install inventory.
- **Risks:** API is explicitly access-restricted; string buffer sizing must be correct (`GetAppName`, `GetAppInstallDir` return `-1` on miss); build ID is non-stable over time.
- **Study notes:** Track callback packing (`VALVE_CALLBACK_PACK_*`) and callback macro expansion from `isteamclient.h` when mapping ABI.

### `isteamapps.h`
- **Purpose:** Core per-app entitlement/runtime metadata API (subscription, DLC, language, install state, launch params, proof keys, file details).
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION008`; constants like `k_cubAppProofOfPurchaseKeyMax`; structs/callback payloads (`DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`).
- **Dependencies:** Uses Steam core types (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`) and callback base `k_iSteamAppsCallbacks`.
- **Integration role:** Usually fetched from `ISteamClient::GetISteamApps`; central gate for DLC/install checks and launch-context inspection.
- **Risks:** Several flows are async callback/callresult-driven; proof-of-purchase key paths are legacy/sensitive; launch param reserved prefixes (`@`, `_`) can cause misuse.
- **Study notes:** Distinguish ownership (`BIsSubscribedApp`) vs installation (`BIsAppInstalled`/`BIsDlcInstalled`) semantics.

### `isteamappticket.h`
- **Purpose:** Private/versioned API to retrieve ownership ticket bytes and offsets for appid/steamid/signature.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` only.
- **Integration role:** Used by DRM/ownership verification layers needing signed ticket material.
- **Risks:** Caller must manage buffer sizing and interpret offset outputs correctly; format assumptions are version-bound.
- **Study notes:** Treat returned ticket as opaque signed blob; offsets are the stable contract.

### `isteamclient.h`
- **Purpose:** Root factory/session interface for all major Steamworks subsystems plus callback ABI macros and callback-ID namespaces.
- **Important symbols/config:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION` (`SteamClient017`); handle types `HSteamPipe`/`HSteamUser`; packing config `VALVE_CALLBACK_PACK_SMALL/LARGE`; callback macro suite (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_n`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; many forward-declared subsystem interfaces.
- **Integration role:** Central entry for obtaining typed interfaces (`GetISteam*`) and managing pipe/user lifecycle.
- **Risks:** Many functions marked **NOT THREADSAFE**; interface-version string mismatch causes hard failures; packing macros are ABI-critical across platforms.
- **Study notes:** This header defines global callback-ID ranges used throughout other files; understand here first.

### `isteamcontroller.h`
- **Purpose:** Steam Input-era controller abstraction: action sets/actions, haptics, LED, glyph/origin mapping, motion data.
- **Important symbols/config:** `ISteamController`; limits (`STEAM_CONTROLLER_MAX_*`), `STEAMCONTROLLER_INTERFACE_VERSION` (`SteamController005`); large enums (`EControllerActionOrigin`, source/mode enums); data structs for analog/digital/motion.
- **Dependencies:** `isteamclient.h` for base types/macros.
- **Integration role:** Retrieved via `ISteamClient::GetISteamController`; binds gameplay actions to device-agnostic handles.
- **Risks:** Requires init/shutdown discipline; handle lookup should be cached; very large origin enum may drift across SDK versions.
- **Study notes:** Focus on action-handle workflow (resolve once, poll frequently) and prompt rendering via origin APIs.

### `isteamfriends.h`
- **Purpose:** Social graph/persona, overlay launches, clans/groups/chat, rich presence, avatars, followers, invite and session-adjacent features.
- **Important symbols/config:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION` (`SteamFriends015`); many enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`) and callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; heavy use of `CSteamID`, `SteamAPICall_t`, chat enums/types.
- **Integration role:** Primary user-facing social surface; also drives lobby/game join UX through overlay/invite callbacks.
- **Risks:** Many pointers are transient char* views; async data arrival (names/avatars/rich presence) can produce stale assumptions; chat restriction flags impact feature availability.
- **Study notes:** Separate synchronous getters from callresult/callback flows; map which callbacks imply data validity refresh.

### `isteamgamecoordinator.h`
- **Purpose:** Thin queue-style messaging interface to per-title Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION` (`SteamGameCoordinator001`); callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** High-level game service protocol transport (send type-tagged blobs; poll/retrieve queue).
- **Risks:** Caller-owned message framing/serialization; buffer-too-small semantics require retry logic.
- **Study notes:** Build robust read loop around `IsMessageAvailable` + `RetrieveMessage` and callback wakeups.

### `isteamgameserver.h`
- **Purpose:** Full dedicated/listen server-side Steam integration: login, browser metadata, user auth, heartbeats, compatibility/clan APIs.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION` (`SteamGameServer012`); server flags `k_unServerFlag*`; many server callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`; broad type usage (`CSteamID`, auth enums/tickets, `SteamAPICall_t`).
- **Integration role:** Backbone for Steam-authenticated multiplayer server operation and master-server listing.
- **Risks:** Must not mix old/new auth systems; strict lifecycle ordering (set identity fields before logon); packet-share mode requires careful network plumbing.
- **Study notes:** Treat auth and heartbeat flows as separate state machines; verify callback IDs and expected async transitions.

### `isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of player stats/achievements for connected users.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION` (`SteamGameServerStats001`); callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`; depends on server-side Steam identity context.
- **Integration role:** Complements `ISteamGameServer` for progression/stat persistence from trusted servers.
- **Risks:** Writes limited to authorized stats and approved server IP ranges; stale/out-of-date conflicts signaled via store result.
- **Study notes:** Always gate writes behind successful `RequestUserStats` and handle invalid-param reconciliation.

### `isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML browser surface API with input injection, rendering callbacks, navigation control, JS/file-dialog mediation.
- **Important symbols/config:** `ISteamHTMLSurface`; `STEAMHTMLSURFACE_INTERFACE_VERSION_004`; `HHTMLBrowser`; large callback set (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, `HTML_JSAlert_t`, etc.).
- **Dependencies:** `isteamclient.h` for callback macros and ABI packing.
- **Integration role:** In-game embedded browser/overlay-like web content rendering pipeline.
- **Risks:** Mandatory callback response contract (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`) or browser can stall; paint buffer lifetime tied to callback pump cycle.
- **Study notes:** Build strict callback dispatcher first; then layer navigation/input/render synchronization.

### `isteamhttp.h`
- **Purpose:** Async HTTP client wrapper (requests, headers/body, streaming, cookie containers, TLS requirements, timeout controls).
- **Important symbols/config:** `ISteamHTTP`; `STEAMHTTP_INTERFACE_VERSION002`; handles `HTTPRequestHandle`, `HTTPCookieContainerHandle`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Steam-client-mediated web transport for game/client services.
- **Risks:** Must release request/cookie handles to avoid leaks; streaming vs non-streaming response paths are distinct; offline-mode behavior can silently switch to cache-only.
- **Study notes:** Normalize request lifecycle wrapper (create→configure→send→consume callbacks→release).

### `isteaminventory.h`
- **Purpose:** Steam Inventory async query/mutation/trade/definition API with signed result serialization.
- **Important symbols/config:** `ISteamInventory`; `STEAMINVENTORY_INTERFACE_VERSION` (`STEAMINVENTORY_INTERFACE_V002`); IDs/types (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`), result callbacks (`SteamInventoryResultReady_t`, etc.).
- **Dependencies:** `isteamclient.h`; relies on `EResult`, `CSteamID`, callback infrastructure.
- **Integration role:** Authoritative item ownership/state and item-def metadata pipeline for in-game economies.
- **Risks:** Result handles must be destroyed; many operations async and rate-limited; destructive ops (`ConsumeItem`, `ExchangeItems`) need strict UX/validation.
- **Study notes:** Understand result-handle model first; then serialization/verification flow for peer proofs.

### `isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/unused.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None intended.
- **Integration role:** Compile-time guard to prevent legacy usage.
- **Risks:** Any include will hard-fail build.
- **Study notes:** Remove/avoid references in migration or compatibility layers.

### `isteammatchmaking.h`
- **Purpose:** Lobby matchmaking + server-browser querying interfaces and callback contracts.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), lobby enums/filters (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), callback structs (`LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyMatchList_t`, etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core multiplayer discovery/orchestration layer (lobbies + direct server listings).
- **Risks:** Filter state resets per `RequestLobbyList`; callback object lifetime is critical for server-list query interfaces (must cancel/release to avoid callback-after-free).
- **Study notes:** Treat lobby API and server-list API as two distinct async systems with different callback models.

### `isteammusic.h`
- **Purpose:** Control Steam client music playback and volume state.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lightweight integration with Steam music player UI/state.
- **Risks:** Feature availability may be disabled (`BIsEnabled`); playback state enum must be handled defensively.
- **Study notes:** Minimal API surface; mostly event-driven UI synchronization.

### `isteammusicremote.h`
- **Purpose:** Register an external music remote with Steam and synchronize transport/queue/playlist/current-track state.
- **Important symbols/config:** `ISteamMusicRemote`; length limits (`k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`); `STEAMMUSICREMOTE_INTERFACE_VERSION001`; control callbacks (`MusicPlayerWantsPlay_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Lets game/app present as controllable music source in Steam ecosystem.
- **Risks:** Callback ID inconsistency appears in file (`MusicPlayerWantsVolume_t`, queue/playlist-select callbacks use `k_iSteamMusicCallbacks` instead of `k_iSteamMusicRemoteCallbacks`), potentially intentional legacy quirk or header defect.
- **Study notes:** Validate callback IDs against runtime behavior before relying on autogenerated bindings.

### `isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/session networking and older socket-like listen/connect APIs.
- **Important symbols/config:** `ISteamNetworking`; `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, `SNetSocket_t`, `SNetListenSocket_t`; interface version `SteamNetworking005`; callbacks for session/socket state.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing macros from included client headers chain.
- **Integration role:** Transport for peer/client connectivity, NAT traversal, optional relay fallback.
- **Risks:** API is older/deprecated directionally; packet size limits and reliability modes can be misused; session acceptance workflow (`P2PSessionRequest_t` → `AcceptP2PSessionWithUser`) is mandatory.
- **Study notes:** Separate “session-less P2P packet” path from “socket-style” path; avoid mixing assumptions.

### `isteamparentalsettings.h`
- **Purpose:** Query Family View/parental lock state, blocked apps/features, and change notifications.
- **Important symbols/config:** `ISteamParentalSettings`; `EParentalFeature`; interface `STEAMPARENTALSETTINGS_INTERFACE_VERSION001`; callback `SteamParentalSettingsChanged_t`.
- **Dependencies:** `steamtypes.h`, `isteamclient.h`.
- **Integration role:** Policy gating layer for app features and app launching behavior.
- **Risks:** “blocked” vs “in block list” semantics differ; app should re-check on change callback.
- **Study notes:** Integrate checks close to feature entry points, not just at startup.

### `isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific host/renderer interfaces for Steam overlay rendering and input handoff.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; gradient enum `EOverlayGradientDirection`; color extraction macros `STEAM_COLOR_*`.
- **Dependencies:** `cell/pad.h` (PS3 SDK type `CellPadData`), platform-specific types (`DWORD`, `int32`, etc.).
- **Integration role:** Bidirectional bridge: game provides rendering primitives; Steam provides overlay lifecycle/input consumption.
- **Risks:** Platform-locked legacy surface (PS3-only); host must preserve uploaded textures and honor frame/input call cadence.
- **Study notes:** Useful mainly for historical ABI mapping; likely irrelevant for modern non-PS3 Proton paths.

