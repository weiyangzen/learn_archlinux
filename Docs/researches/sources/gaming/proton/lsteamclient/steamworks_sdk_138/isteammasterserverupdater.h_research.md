# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_138/isteammasterserverupdater.h

Source group: `group-018083-40ceec9187f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `isteamapplist.h`
- **Purpose:** Restricted API for enumerating apps installed in the local Steam client (debug/tooling use).
- **Important symbols/config:**
  - `ISteamAppList` methods: `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`.
  - Interface string: `STEAMAPPLIST_INTERFACE_VERSION001`.
  - Callbacks: `SteamAppInstalled_t`, `SteamAppUninstalled_t` (`k_iSteamAppListCallbacks + 1/+2`).
- **Dependencies:** `isteamclient.h` (callback macros/base IDs), `steamtypes.h` (`AppId_t`).
- **Integration role:** Accessed via `ISteamClient::GetISteamAppList`; used by approved apps to observe install/uninstall and query local app metadata.
- **Risks:** Restricted entitlement; methods may return `-1` for missing metadata; build IDs are mutable backend values.
- **Study notes:** Treat as tooling interface, not gameplay-critical state source.

## `isteamapps.h`
- **Purpose:** Per-app ownership/subscription/DLC/build and launch-parameter interface.
- **Important symbols/config:**
  - `ISteamApps` core methods: subscription checks, DLC enumerate/install, proof-of-purchase keys, depots/install dir, owner, launch params, build ID, file details.
  - Interface string: `STEAMAPPS_INTERFACE_VERSION008`.
  - Constants: `k_cubAppProofOfPurchaseKeyMax=240`.
  - Async/callback structs: `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, others.
- **Dependencies:** Implicit Steam types (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`), callback packing from `isteamclient.h`.
- **Integration role:** Queried through `ISteamClient::GetISteamApps` to gate features/content and react to DLC/license events.
- **Risks:** Asynchronous key/file flows must be callback-driven; launch param key-space reserves `@` and `_`; install vs ownership distinctions can be misused.
- **Study notes:** Separate “owns”, “installed”, and “subscribed via free weekend” logic in callers.

## `isteamappticket.h`
- **Purpose:** Minimal private interface to fetch app ownership ticket data and offsets.
- **Important symbols/config:**
  - `ISteamAppTicket::GetAppOwnershipTicketData(...)`.
  - Interface string: `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for fixed-width types.
- **Integration role:** Low-level DRM/ownership verification path consuming signed ticket blobs.
- **Risks:** Offset-based parsing is version-sensitive; caller must manage buffer sizing and binary interpretation carefully.
- **Study notes:** Document expected ticket layout per interface version before parsing.

## `isteamclient.h`
- **Purpose:** Root factory/transport interface for nearly all Steamworks interfaces and callback ABI definitions.
- **Important symbols/config:**
  - Handle types: `HSteamPipe`, `HSteamUser`.
  - `ISteamClient` methods: pipe/user lifecycle + `GetISteam*` family.
  - Interface version: `SteamClient017`.
  - Callback ID base enums (`k_iSteamAppsCallbacks`, `k_iSteamFriendsCallbacks`, etc.).
  - Packing controls: `VALVE_CALLBACK_PACK_SMALL/LARGE`, `ValvePackingSentinel_t` size asserts.
  - Callback macro system (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_n`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Central integration seam; all sub-interfaces are versioned string lookups through this API.
- **Risks:** ABI fragility from struct packing; thread-safety warnings on pipe/user lifecycle calls; version-string mismatches break interface retrieval.
- **Study notes:** This header is foundational for callback layout correctness across all other SDK headers.

## `isteamcontroller.h`
- **Purpose:** Steam Controller action-set/action-origin input API.
- **Important symbols/config:**
  - Limits: `STEAM_CONTROLLER_MAX_*`.
  - Types/enums: `ControllerHandle_t`, action handle types, `EControllerSourceMode`, `EControllerActionOrigin`.
  - Data structs (`#pragma pack(push,1)`): `ControllerAnalogActionData_t`, `ControllerDigitalActionData_t`, `ControllerMotionData_t`.
  - Interface: `SteamController004`.
- **Dependencies:** `isteamclient.h` (types/macros).
- **Integration role:** Input abstraction layer mapping physical controls to game actions; overlay binding UI integration (`ShowBindingPanel`, origin display).
- **Risks:** Must call `Init/Shutdown`; action-handle lookup should be cached; 1-byte packing means strict ABI assumptions.
- **Study notes:** This is the legacy Steam Controller API (predates newer Input APIs).

## `isteamfriends.h`
- **Purpose:** Friends/social presence, clans, rich presence, overlays, and social messaging APIs.
- **Important symbols/config:**
  - Enums: `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`, restriction flags.
  - Key limits: rich presence key/value limits, group name limits.
  - Interface string: `SteamFriends015`.
  - Large callback set: persona changes, overlay activation, lobby/game join requests, avatar loaded, clan/following events.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; callback packing macros.
- **Integration role:** Social graph + UI overlay entry points + async social event stream.
- **Risks:** Many APIs are async/eventual-consistency; returned `const char*` lifetimes are temporary; visibility depends on relationship/context.
- **Study notes:** Build robust cache invalidation on `PersonaStateChange_t` flags.

## `isteamgamecoordinator.h`
- **Purpose:** Thin message queue API between game client and Game Coordinator backend.
- **Important symbols/config:**
  - `EGCResults`, methods `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`.
  - Interface: `SteamGameCoordinator001`.
  - Callbacks: `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** App-specific protocol transport channel for GC traffic.
- **Risks:** Manual buffer sizing/queue handling; message type and payload schema are app-defined and easy to desync.
- **Study notes:** Pair this with strict message framing/versioning in higher-level protocol code.

## `isteamgameserver.h`
- **Purpose:** Dedicated server registration, auth, server browser metadata, and heartbeat/master-server integration.
- **Important symbols/config:**
  - Interface: `SteamGameServer012`.
  - Init/login flow: `InitGameServer`, `LogOn/LogOnAnonymous`, `BLoggedOn`, `BSecure`.
  - Auth APIs (old + new): `SendUserConnectAndAuthenticate`, `BeginAuthSession`, `UserHasLicenseForApp`, etc.
  - Heartbeat/socket-share APIs: `HandleIncomingPacket`, `GetNextOutgoingPacket`, heartbeat controls.
  - Server flags: `k_unServerFlag*`.
  - Callbacks: client approve/deny/kick, policy, reputation, compatibility.
- **Dependencies:** `isteamclient.h` + shared Steam types/enums.
- **Integration role:** Core backend contract for hosting discoverable/authenticated multiplayer servers.
- **Risks:** Mixed old/new auth APIs can cause logic errors; many settings must be fixed pre-`LogOn`; networking mode (socket-share) needs strict frame-loop discipline.
- **Study notes:** Separate server lifecycle phases: pre-login config, login/auth, runtime metadata/heartbeats.

## `isteamgameserverstats.h`
- **Purpose:** Server-authoritative per-user stats/achievements read/write.
- **Important symbols/config:**
  - Interface: `SteamGameServerStats001`.
  - Async operations: `RequestUserStats`, `StoreUserStats` with `CALL_RESULT`.
  - Callbacks: `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lets official servers update validated player progression.
- **Risks:** Only approved/allowed stats editable; must handle invalid/out-of-date stat conflicts on store.
- **Study notes:** Treat callback result codes as authoritative conflict resolution signals.

## `isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser surface rendered into game textures with full input/event callbacks.
- **Important symbols/config:**
  - Browser handle type: `HHTMLBrowser`.
  - Interface: `STEAMHTMLSURFACE_INTERFACE_VERSION_003`.
  - Mandatory response methods for callbacks: `AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`.
  - Extensive callback set for paint, navigation, dialogs, cursor, tooltips, etc.
- **Dependencies:** `isteamclient.h` + callback macros.
- **Integration role:** In-game web UI subsystem with explicit callback contract.
- **Risks:** Missing required callback handling can deadlock/hang navigation; paint buffer pointer lifetime is short; high event volume.
- **Study notes:** Implement strict callback dispatcher before enabling browsing features.

## `isteamhttp.h`
- **Purpose:** Steam-managed async HTTP client with optional streaming and cookie containers.
- **Important symbols/config:**
  - Handles: `HTTPRequestHandle`, `HTTPCookieContainerHandle`.
  - Interface: `STEAMHTTP_INTERFACE_VERSION002`.
  - Request construction/send/prioritize/defer/release APIs.
  - Response access APIs for headers/body/stream chunks.
  - Callbacks: `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Standard outbound web request layer inside Steam runtime.
- **Risks:** Requires explicit `ReleaseHTTPRequest`; streaming offsets must match callback offsets/sizes; offline mode alters behavior via cache-only semantics.
- **Study notes:** Build wrappers that enforce lifecycle and timeout defaults.

## `isteaminventory.h`
- **Purpose:** Steam Inventory query/serialization/modification APIs (items, drops, promo, trading, definitions).
- **Important symbols/config:**
  - Types: `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `SteamItemDetails_t`.
  - Flags: `ESteamItemFlags`.
  - Interface: `STEAMINVENTORY_INTERFACE_V001`.
  - Result lifecycle: status/read/destroy + callbacks (`SteamInventoryResultReady_t`, full/definition updates).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Inventory state authority and secure item ownership proof transport (`SerializeResult`/`DeserializeResult`).
- **Risks:** Result handles leak if not destroyed; some APIs are intentionally insecure for prototyping (`GenerateItems`); expiration semantics (`k_EResultExpired`) need policy.
- **Study notes:** Distinguish production-safe flows (server-validated exchanges/trades) from dev-cheat flows.

## `isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated placeholder.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Prevents accidental use of obsolete API.
- **Risks:** Including this header is a hard compile failure.
- **Study notes:** Any master-server update logic should be through `ISteamGameServer` APIs instead.

## `isteammatchmaking.h`
- **Purpose:** Lobby matchmaking + legacy server list query interfaces and callback contracts.
- **Important symbols/config:**
  - Lobby enums: `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`.
  - Interface versions: `SteamMatchMaking009`, `SteamMatchMakingServers002`.
  - Lobby APIs: search filters, create/join/leave, metadata/chat, ownership, linked lobbies.
  - Server list async callback interfaces: `ISteamMatchmakingServerListResponse`, ping/players/rules responders.
  - Callback structs: `LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyMatchList_t`, etc.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Main client-side multiplayer discovery/orchestration layer.
- **Risks:** Filter state is per-request and reset each `RequestLobbyList`; callback object lifetime mismanagement can crash; typo/comment hints suggest legacy rough edges.
- **Study notes:** Model lobby as async state machine; keep cancellation/release discipline for server queries.

## `isteammusic.h`
- **Purpose:** Control Steam client music playback and volume.
- **Important symbols/config:**
  - `AudioPlayback_Status` enum.
  - Interface: `STEAMMUSIC_INTERFACE_VERSION001`.
  - Callbacks: `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lightweight bridge for game-integrated music controls.
- **Risks:** Feature availability depends on Steam client music subsystem (`BIsEnabled`).
- **Study notes:** Treat as optional capability with graceful fallback.

## `isteammusicremote.h`
- **Purpose:** Register external music remote and sync queue/playlist/status with Steam UI.
- **Important symbols/config:**
  - Interface: `STEAMMUSICREMOTE_INTERFACE_VERSION001`.
  - Registration/capability toggles, playback/state update APIs, queue/playlist update transaction APIs.
  - Callback series for user intent (`MusicPlayerWantsPlay_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Two-way control plane between Steam music UI and external player implementation.
- **Risks:** Callback IDs include apparent base inconsistency (`k_iSteamMusicCallbacks` used for some remote events), needs careful validation in bindings.
- **Study notes:** Enforce ordered “WillChange/DidChange” update protocol for queue/playlist consistency.

## `isteamnetworking.h`
- **Purpose:** Legacy P2P/session sockets API for client networking and NAT traversal.
- **Important symbols/config:**
  - Enums: `EP2PSessionError`, `EP2PSend`, `ESNetSocketState`, `ESNetSocketConnectionType`.
  - Struct: `P2PSessionState_t` (packed).
  - Interface: `SteamNetworking005`.
  - Dual model: modernized session-less P2P packet APIs + older listen/connect socket APIs.
  - Callbacks: `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing from `isteamclient.h`.
- **Integration role:** Transport fallback/legacy connectivity layer.
- **Risks:** Legacy API marked as older and potentially removable; MTU limits and reliability mode misuse can cause performance/pathology.
- **Study notes:** Prefer higher-level/newer networking stacks where available; if used, centralize channel/session management.

## `isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific host/render interfaces for Steam overlay rendering/input.
- **Important symbols/config:**
  - `ISteamPS3OverlayRenderHost` draw/texture callbacks.
  - `ISteamPS3OverlayRender` lifecycle and input forwarding APIs.
  - Color extraction macros, gradient enum.
- **Dependencies:** `cell/pad.h` (PS3 SDK type).
- **Integration role:** Platform-specific shim allowing Steam overlay to render via game engine on PS3.
- **Risks:** Non-portable platform dependency; texture lifetime rules are strict (“must not evict” while active).
- **Study notes:** Mostly archival/legacy unless targeting PS3-compatible code paths.

## `isteamremotestorage.h`
- **Purpose:** Steam Cloud file IO + Workshop/UGC publishing/subscription/download APIs.
- **Important symbols/config:**
  - Cloud limits and constants (`k_unMaxCloudFileChunkSize`, filename/tag/title bounds).
  - UGC/workshop handle types and enums (`ERemoteStoragePlatform`, `EWorkshopFileType`, `EUGCReadAction`, etc.).
  - Interface: `STEAMREMOTESTORAGE_INTERFACE_VERSION014`.
  - Very large callback surface for sync, share, publish, subscribe, vote, async read/write, UGC download.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Persistence + user content ecosystem integration layer.
- **Risks:** Large API breadth increases misuse risk; mixed sync/async/file-stream paths require strict resource handling; workshop operations heavily callback-driven and policy-dependent.
- **Study notes:** Split usage by domain (Cloud save vs Workshop UGC) in wrappers; enforce size/chunk constraints early.

## `isteamscreenshots.h`
- **Purpose:** Screenshot capture/library tagging, including VR screenshot variants.
- **Important symbols/config:**
  - `ScreenshotHandle`, `EVRScreenshotType`.
  - Limits for tags and thumbnail width (`k_ScreenshotThumbWidth=200`).
  - Interface: `STEAMSCREENSHOTS_INTERFACE_VERSION003`.
  - Callbacks: `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Connects in-game screenshot flow to Steam overlay/library metadata.
- **Risks:** If hooking is enabled, game must fulfill capture path on callback; thumbnail and format constraints matter for library behavior.
- **Study notes:** Decide early between overlay-managed vs game-managed screenshot ownership and keep one consistent path.

