# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteammasterserverupdater.h

Source group: `group-018118-0d59860afac3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps, mainly tooling/debug scenarios.
- **Important symbols/config:** `ISteamAppList` (`GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`), `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h`, `steamtypes.h`, callback packing macros (`VALVE_CALLBACK_PACK_*`).
- **Integration role:** Accessed via `SteamAppList()` / `STEAM_DEFINE_USER_INTERFACE_ACCESSOR`; provides app inventory metadata and install/uninstall event feed.
- **Risks:** API is access-restricted; string buffer sizing must be handled; build IDs are mutable and not stable identifiers.
- **Study notes:** Useful to compare with `ISteamApps::GetAppInstallDir` and DLC APIs for ownership vs install-state separation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamapps.h`
- **Purpose:** Main app-license/content interface for ownership, DLC, install info, launch params, build IDs, and proof-of-purchase keys.
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, constants like `k_cubAppProofOfPurchaseKeyMax`; callbacks/results including `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `NewUrlLaunchParameters_t`.
- **Dependencies:** `steam_api_common.h`; shared types (`AppId_t`, `DepotId_t`, `EResult`, `SteamAPICall_t`).
- **Integration role:** Client and gameserver accessors (`SteamApps`, `SteamGameServerApps`) gate feature logic (DLC toggles, branch detection, family sharing, launch URL data).
- **Risks:** Asynchronous call-result handling required; launch/query parameters include reserved prefixes; branch/build/install state can change during runtime.
- **Study notes:** Distinguish “owned” vs “installed” checks (`BIsSubscribedApp` vs `BIsAppInstalled`/`BIsDlcInstalled`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamappticket.h`
- **Purpose:** Private/versioned path to retrieve app ownership ticket data plus offsets into signed buffer.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Supports DRM/ownership verification tooling using Steam3 ticket payload and signature location metadata.
- **Risks:** Raw buffer/offset API is easy to misuse; caller must manage buffer size and parse format correctly.
- **Study notes:** Treat as low-level verification primitive, not general gameplay entitlement API.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamclient.h`
- **Purpose:** Root low-level factory/router for Steam interfaces, pipes, and users.
- **Important symbols/config:** `ISteamClient`, interface version `SteamClient019`, pipe/user lifecycle (`CreateSteamPipe`, `CreateLocalUser`, `ReleaseUser`), many `GetISteam*` methods.
- **Dependencies:** `steam_api_common.h`; all downstream interface version strings passed as `pchVersion`.
- **Integration role:** Central entrypoint beneath `SteamAPI_Init`; resolves client/gameserver interface pointers and callback plumbing.
- **Risks:** Several methods explicitly not thread-safe; lifetime/pipe misuse can invalidate interface pointers; deprecated/private APIs still exposed.
- **Study notes:** Version-string mismatches are a common failure source when emulating or shimming Steam interfaces.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamcontroller.h`
- **Purpose:** Legacy controller API (deprecated in favor of `ISteamInput`) kept for compatibility.
- **Important symbols/config:** `ISteamController`, `SteamController007`, extensive enums (`EControllerActionOrigin`, `EControllerSource*`, `ESteamInputType`), limits (`STEAM_CONTROLLER_MAX_*`).
- **Dependencies:** `steam_api_common.h`, `isteaminput.h` with compatibility typedef/enum fallbacks.
- **Integration role:** Action sets/layers, digital+analog actions, glyphs, haptics, LED, motion, and gamepad index translation.
- **Risks:** Deprecated surface may diverge from modern input features; very large origin enum requires bounds-safe lookup tables; handle lifecycle assumptions must tolerate reconnects.
- **Study notes:** For new integrations, map concepts directly to `ISteamInput` equivalents.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamfriends.h`
- **Purpose:** Friend graph, persona presence, rich presence, overlays, clan/chat, follower, and social callbacks.
- **Important symbols/config:** `ISteamFriends`, `SteamFriends017`; key enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), size caps for names/rich-presence/chat metadata.
- **Dependencies:** `steam_api_common.h`; many cross-type dependencies (`CSteamID`, `EChatEntryType`, `SteamAPICall_t`).
- **Integration role:** Primary social layer; provides synchronous queries and many async callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameRichPresenceJoinRequested_t`, etc.).
- **Risks:** Data visibility depends on relationship/context; pointers returned by string APIs are not stable for long-term storage; high callback volume can race UI state updates.
- **Study notes:** Presence/connect flows rely on both rich presence keys and launch parameter callbacks from `ISteamApps`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamgamecoordinator.h`
- **Purpose:** Lightweight message queue interface to per-app Game Coordinator service.
- **Important symbols/config:** `ISteamGameCoordinator`, `SteamGameCoordinator001`, `EGCResults`, callbacks `GCMessageAvailable_t` and `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Custom binary protocol transport (`SendMessage`, `IsMessageAvailable`, `RetrieveMessage`) for game-specific backend features.
- **Risks:** Buffer sizing and message framing errors; queued-message polling needed; delivery failures require retry/backoff strategy.
- **Study notes:** Treat message type IDs/payload schemas as app-owned protocol contract outside this header.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamgameserver.h`
- **Purpose:** Dedicated/hosted server API for login, server advertisement, player auth, licensing, and heartbeats.
- **Important symbols/config:** `ISteamGameServer`, `SteamGameServer012`, flags (`k_unServerFlag*`), auth/session APIs, packet-share APIs, and numerous server callbacks (`GSClientApprove_t`, `GSClientDeny_t`, etc.).
- **Dependencies:** `steam_api_common.h`; relies on many shared Steam types and callback IDs.
- **Integration role:** Core server lifecycle surface: initialize identity/metadata, logon, validate users, update server browser state, coordinate master-server comms.
- **Risks:** Must set key static fields before `LogOn`; old/new auth APIs should not be mixed; packet-share mode requires strict frame-order handling.
- **Study notes:** Split concerns into startup metadata, auth pipeline, browser metadata updates, and master-server heartbeat control.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamgameserverstats.h`
- **Purpose:** Game-server-side read/write access to user stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `SteamGameServerStats001`; call-results `GSStatsReceived_t`, `GSStatsStored_t`, unload callback `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Server-authoritative stat mutation channel for approved official servers.
- **Risks:** Async sequencing required (`RequestUserStats` before get/set/store); writes may be rejected due to constraints or stale data; permission constraints by server IP/rules.
- **Study notes:** Implement retry/sync path when `StoreUserStats` returns `k_EResultInvalidParam`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML rendering/input API with callback-driven browser lifecycle.
- **Important symbols/config:** `ISteamHTMLSurface`, `STEAMHTMLSURFACE_INTERFACE_VERSION_005`, `HHTMLBrowser`, many event callbacks (`HTML_BrowserReady_t`, `HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.).
- **Dependencies:** `steam_api_common.h`; packing macros and callback framework.
- **Integration role:** Offscreen browser surface for in-game UI/web content with explicit mouse/keyboard/scroll/event plumbing.
- **Risks:** Mandatory callback responses (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`) or navigation may hang; paint buffer lifetime is short; popup handling is limited.
- **Study notes:** Treat as event loop component with strict ownership of browser handles and input focus state.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with request handles, optional streaming, cookies, TLS controls, and timeouts.
- **Important symbols/config:** `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION003`, handle types (`HTTPRequestHandle`, `HTTPCookieContainerHandle`), completion/data/header callbacks.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Client/gameserver HTTP utility for web APIs without direct OS networking stack exposure.
- **Risks:** Must release request/cookie handles to avoid leaks; streaming and non-streaming body paths differ; disabling certificate verification is high risk.
- **Study notes:** Pair each send path with appropriate callback handling and body retrieval method.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteaminput.h`
- **Purpose:** Current Steam Input API for multi-device action-based input.
- **Important symbols/config:** `ISteamInput`, `SteamInput001`, limits (`STEAM_INPUT_MAX_*`), enums (`EInputActionOrigin`, `ESteamInputType`, etc.), action/motion data structs.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Modern action-set/action-origin abstraction for controller-agnostic prompts, haptics, LEDs, motion, and remote-play association.
- **Risks:** Origin enums are extensible and non-fixed for table indexing; per-frame sync expectations (`RunFrame`) affect latency and visibility of controllers.
- **Study notes:** Prefer this header over `ISteamController`; cache action handles at init for performance.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteaminventory.h`
- **Purpose:** Full Steam Inventory query/serialization/modification/pricing/property-update API.
- **Important symbols/config:** `ISteamInventory`, `STEAMINVENTORY_INTERFACE_V003`, core types (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`), callbacks (`SteamInventoryResultReady_t`, definition/price/promo/purchase results).
- **Dependencies:** `steam_api_common.h`; callback packing macros.
- **Integration role:** Async inventory state machine with signed result serialization for peer proof, item grants/consumption/exchange, definition refresh, store pricing.
- **Risks:** Result-handle lifecycle must be cleaned via `DestroyResult`; async statuses include soft-expired semantics; destructive operations (`ConsumeItem`) are irreversible.
- **Study notes:** Separate read flows (result handles) from write flows (update handles) and always validate ownership via `CheckResultSteamID` on deserialized data.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteammasterserverupdater.h`
- **Purpose:** Explicitly disabled legacy header.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Acts as compile-time guard to prevent accidental use.
- **Risks:** Any include of this file hard-fails build.
- **Study notes:** Use `ISteamGameServer` heartbeat/packet APIs instead.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteammatchmaking.h`
- **Purpose:** Matchmaking, lobby management, server browser queries, game-search, and party beacon APIs.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), `ISteamGameSearch`, `ISteamParties`; key enums (`ELobbyType`, `ELobbyComparison`, distance filters) and many callback structs.
- **Dependencies:** `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** End-to-end multiplayer discovery path: favorites/history, lobby lifecycle/metadata/chat, direct server list/ping/rules/player queries, host-player matching and beacon-based party joins.
- **Risks:** Heavy async callback surface with object-lifetime hazards (must cancel/release queries); lobby/search filters are per-request and reset each call; ownership/permissions gate many lobby operations.
- **Study notes:** Architect around explicit state machines for lobby state, search state, and server-query state to avoid callback race issues.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_146/isteammusic.h`
- **Purpose:** Control Steam client music playback and volume.
- **Important symbols/config:** `ISteamMusic`, `STEAMMUSIC_INTERFACE_VERSION001`, `AudioPlayback_Status`, callbacks `PlaybackStatusHasChanged_t` and `VolumeHasChanged_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Optional client-side media control integration (play/pause/next/volume) from game.
- **Risks:** Feature availability depends on Steam client/music subsystem (`BIsEnabled`/`BIsPlaying`).
- **Study notes:** Low-complexity API; mostly useful for overlay-adjacent UX rather than core gameplay systems.

