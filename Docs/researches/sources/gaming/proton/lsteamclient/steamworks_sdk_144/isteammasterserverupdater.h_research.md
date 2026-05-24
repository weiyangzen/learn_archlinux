# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteammasterserverupdater.h

Source group: `group-018110-84e291aeced6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (primarily tooling/debug scenarios).
- **Key symbols/config:** `ISteamAppList`, `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`; interface version `STEAMAPPLIST_INTERFACE_VERSION001`.
- **Dependencies:** `steam_api_common.h`, `steamtypes.h`; callback packing macros; callback IDs via `k_iSteamAppListCallbacks`.
- **Integration role:** Accessed via `SteamAppList()` / `STEAM_DEFINE_USER_INTERFACE_ACCESSOR`; event-driven install/uninstall tracking via `SteamAppInstalled_t` and `SteamAppUninstalled_t`.
- **Risks:** Access is restricted by Valve approval; fixed-size caller buffers (`cchNameMax`) and `-1` sentinel returns require careful error handling.
- **Study notes:** Build ID explicitly non-stable over time; useful for change detection but not durable identity.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamapps.h`
- **Purpose:** Per-app ownership, DLC, language, install state, launch params, and proof-of-purchase key APIs.
- **Key symbols/config:** `ISteamApps`; `BIsSubscribed*`, `BIsDlcInstalled`, `GetDLCCount`, `BGetDLCDataByIndex`, `GetInstalledDepots`, `GetLaunchQueryParam`, `GetLaunchCommandLine`, `GetAppBuildId`; interface `STEAMAPPS_INTERFACE_VERSION008`.
- **Dependencies:** `steam_api_common.h`; `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`; call-result macro for `FileDetailsResult_t`.
- **Integration role:** Unified app-state surface for client and game server (`SteamApps()`, `SteamGameServerApps()`), with callbacks for DLC install, launch URL updates, file details, proof keys.
- **Risks:** Heavy async behavior (callbacks + call results); launch parameters include reserved prefixes (`@`, `_`); proof-of-purchase flow includes terminal callback with invalid app ID sentinel.
- **Study notes:** Some APIs are operationally sensitive (free weekend packaging/security notes, family sharing ownership semantics).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamappticket.h`
- **Purpose:** Private/versioned extraction of app ownership ticket internals for stronger ownership verification.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; interface `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`; raw buffer offsets (`piAppId`, `piSteamId`, `piSignature`, `pcbSignature`).
- **Integration role:** Low-level ticket parser surface used by DRM/ownership checks.
- **Risks:** Raw buffer + index contract is fragile; caller must track version-specific implicit type widths.
- **Study notes:** Designed as “future-proof view” but still offset-based; safest usage is strict bounds validation and explicit buffer sizing.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamclient.h`
- **Purpose:** Root low-level factory/broker for Steam interfaces, pipe/user lifecycle, and IPC plumbing.
- **Key symbols/config:** `ISteamClient`; pipe/user APIs (`CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`), many `GetISteam*` accessors; interface `SteamClient018`.
- **Dependencies:** `steam_api_common.h`; many forward interface types; accessor macros.
- **Integration role:** Central composition point for all Steam subsystem interfaces and both client/server contexts.
- **Risks:** Multiple APIs explicitly **not thread-safe**; version-string mismatch risk in `GetISteam*`; deprecated/private hooks remain present.
- **Study notes:** `GetIPCCallCount` is a key perf diagnostic; `BShutdownIfAllPipesClosed` controls DLL teardown behavior.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamcontroller.h`
- **Purpose:** Legacy Steam Controller API (deprecated in favor of `ISteamInput`) with action-set, glyph, haptics, and motion support.
- **Key symbols/config:** `ISteamController`, large enums (`EControllerActionOrigin`, `EControllerSource*`), handles (`ControllerHandle_t`, action handles), `STEAMCONTROLLER_INTERFACE_VERSION "SteamController007"`.
- **Dependencies:** `steam_api_common.h`, `isteaminput.h` (compat typedef bridging when included).
- **Integration role:** Backward-compat input path for older integrations; still wired via `SteamController()`.
- **Risks:** Enum growth expectations require bounds-safe lookup tables; API deprecation increases long-term maintenance risk.
- **Study notes:** Shares conceptual model with `ISteamInput`; migration mapping can use origin translation helpers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamfriends.h`
- **Purpose:** Friends/persona/social graph, overlay controls, rich presence, chat/clan interactions.
- **Key symbols/config:** `ISteamFriends`; enums for relationships/states/flags; interface `SteamFriends017`; extensive callback set (`PersonaStateChange_t`, `GameOverlayActivated_t`, `FriendRichPresenceUpdate_t`, etc.).
- **Dependencies:** `steam_api_common.h`; `CSteamID`, `SteamAPICall_t`, chat types, packed callback structs.
- **Integration role:** Primary social layer for presence, invites, overlay UX, and social messaging.
- **Risks:** Many pointer-returned strings are ephemeral; async persona/avatar/rich-presence updates can race UI expectations; numerous limits (`k_cchMaxRichPresence*`, metadata sizes).
- **Study notes:** Good example of mixed sync getters + async refresh APIs; explicit handling of restricted users and family-sharing-like contexts matters for UX logic.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamgamecoordinator.h`
- **Purpose:** Thin message-queue API for app-specific Game Coordinator transport.
- **Key symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`; interface `SteamGameCoordinator001`.
- **Dependencies:** `steam_api_common.h`; callback IDs `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Integration role:** Binary protocol bridge between client and backend coordinator service.
- **Risks:** Queue-head retention on buffer-too-small can stall consumers; message-type framing and payload schema are app-defined and error-prone.
- **Study notes:** Consumer loop should probe size first and size buffers dynamically to avoid repeated `k_EGCResultBufferTooSmall`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamgameserver.h`
- **Purpose:** Dedicated game-server identity, auth, server browser metadata, master-server heartbeat, and compatibility APIs.
- **Key symbols/config:** `ISteamGameServer`; login/auth methods (`LogOn*`, `SendUserConnectAndAuthenticate`, `BeginAuthSession`), advertisement settings, packet multiplexing (`HandleIncomingPacket`); interface `SteamGameServer012`.
- **Dependencies:** `steam_api_common.h`; callbacks for client approve/deny, group status, reputation, clan association.
- **Integration role:** Core server-side Steam integration path for secure multiplayer listings and auth.
- **Risks:** Deprecated + new auth APIs must not be mixed; many sequencing constraints (set metadata before logon); network/NAT/socket-share paths are operationally fragile.
- **Study notes:** Strong callback-driven flow; must treat SteamID ownership (`m_OwnerSteamID`) distinctly from connecting account.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamgameserverstats.h`
- **Purpose:** Server-authoritative stats/achievements read/write for connected users.
- **Key symbols/config:** `ISteamGameServerStats`; `RequestUserStats`, `GetUserStat`, `SetUserStat`, `StoreUserStats`; interface `SteamGameServerStats001`.
- **Dependencies:** `steam_api_common.h`; call-result callbacks (`GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`).
- **Integration role:** Complements `ISteamGameServer` for progression persistence in trusted server contexts.
- **Risks:** Writes only valid for authorized official servers/stats; invalid-param store responses require reconciliation reload logic.
- **Study notes:** Refresh cadence matters because non-active users are not auto-updated.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamhtmlsurface.h`
- **Purpose:** Embedded offscreen HTML rendering/input surface with callback-driven browser lifecycle.
- **Key symbols/config:** `ISteamHTMLSurface`; `CreateBrowser`, `LoadURL`, paint/input APIs, dialog responses; interface `STEAMHTMLSURFACE_INTERFACE_VERSION_005`.
- **Dependencies:** `steam_api_common.h`; large callback suite (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, JS dialog/file dialog callbacks).
- **Integration role:** In-game browser/overlay-like web UI integration with texture updates.
- **Risks:** Mandatory callback responses (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`) or navigation may hang; BGRA pointer lifetime limited until next callbacks pump.
- **Study notes:** Supports DPI scaling/background throttling/devtools; popup handling is notify-only (new window auto-destroyed).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteamhttp.h`
- **Purpose:** Async HTTP client with optional streaming and cookie-container management.
- **Key symbols/config:** `ISteamHTTP`; request creation/sending, headers/body APIs, streaming reads, cookie container APIs; interface `STEAMHTTP_INTERFACE_VERSION003`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Integration role:** In-process network client for game/overlay services without external HTTP stack.
- **Risks:** Strict handle lifecycle (`ReleaseHTTPRequest` required); buffer sizing contracts are explicit and easy to misuse; optional SSL verification disable is security-sensitive.
- **Study notes:** Distinguishes network-activity timeout vs absolute timeout; offline Steam mode alters behavior via cache-only request semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteaminput.h`
- **Purpose:** Modern Steam Input API replacing legacy controller interface.
- **Key symbols/config:** `ISteamInput`; action sets/layers, digital/analog actions, origins/glyphs, rumble/haptics/LED, motion data; interface `SteamInput001`.
- **Dependencies:** `steam_api_common.h`; large enums (`EInputActionOrigin`, `ESteamInputType`, etc.).
- **Integration role:** Primary cross-device input abstraction for controller ecosystems.
- **Risks:** Enum extensibility requires bounds-safe mappings; initialization/runframe ordering impacts controller visibility.
- **Study notes:** Parallel structure to `ISteamController` eases migration; handle caching at startup is explicitly recommended for perf.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteaminventory.h`
- **Purpose:** Inventory query, serialization/auth, mutation, pricing, and item-definition APIs.
- **Key symbols/config:** `ISteamInventory`; result handles/status (`SteamInventoryResult_t`), item IDs/defs, `SerializeResult`/`DeserializeResult`, generate/consume/exchange, pricing and property updates; interface `STEAMINVENTORY_INTERFACE_V003`.
- **Dependencies:** `steam_api_common.h`; extensive callback set (`SteamInventoryResultReady_t`, `SteamInventoryDefinitionUpdate_t`, purchase/prices).
- **Integration role:** Core economy subsystem for item ownership/state and server-verified trading-like proofs.
- **Risks:** Async handle management complexity (`DestroyResult` required); “expired” deserialized results are soft-fail and must be policy-handled; destructive operations (`ConsumeItem`) irreversible.
- **Study notes:** Security model includes signed result transmission for remote proof; several APIs are deprecated/prototyping-restricted.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteammasterserverupdater.h`
- **Purpose:** Explicitly disabled/obsolete header.
- **Key symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable by design.
- **Integration role:** Hard stop to prevent legacy inclusion.
- **Risks:** Any transitive include breaks compilation immediately.
- **Study notes:** Signals migration to other server update paths (e.g., APIs in `ISteamGameServer`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteammatchmaking.h`
- **Purpose:** Matchmaking/lobbies, server browser querying, game search, and party beacon APIs.
- **Key symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, `ISteamGameSearch`, `ISteamParties`; interfaces `SteamMatchMaking009`, `SteamMatchMakingServers002`, `SteamMatchGameSearch001`, `SteamParties002`; rich callback set for lobby/search/beacon events.
- **Dependencies:** `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`; callback response interfaces for server list/ping/rules.
- **Integration role:** High-level multiplayer discovery and lobby orchestration layer, plus lower-level server query tools.
- **Risks:** Multiple async models coexist (call results, callback structs, virtual callback interfaces); filter state for lobby search is per-request and reset behavior can surprise callers.
- **Study notes:** Includes boolean-prefix filter DSL for server lists; owner/permission constraints are frequent (lobby owner only actions, visibility/joinability semantics).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteammusic.h`
- **Purpose:** Control Steam client music playback and volume.
- **Key symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, interface `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Lightweight client media-control bridge.
- **Risks:** Minimal surface but depends on client feature availability (`BIsEnabled`).
- **Study notes:** Volume normalized to `[0.0, 1.0]`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_144/isteammusicremote.h`
- **Purpose:** Expose an external/custom music service to Steam’s music remote UI.
- **Key symbols/config:** `ISteamMusicRemote` registration, capability toggles, playback/queue/playlist/current-entry update methods; interface `STEAMMUSICREMOTE_INTERFACE_VERSION001`.
- **Dependencies:** `steam_api_common.h`, `isteammusic.h`; callback suite for user intents (play/pause/next/shuffle/select entry).
- **Integration role:** Bidirectional control plane between game/app music backend and Steam UI controls.
- **Risks:** State-machine sequencing (`WillChange`/`DidChange`) can desync UI if incomplete; some callback constants appear to reference `k_iSteamMusicCallbacks` instead of remote namespace for a subset, which is easy to mishandle.
- **Study notes:** Supports icon/art payload injection (`PNG`, cover art) with explicit max sizes and explicit activation handshake.

