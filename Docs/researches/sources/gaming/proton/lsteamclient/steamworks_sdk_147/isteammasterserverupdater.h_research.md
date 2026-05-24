# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteammasterserverupdater.h

Source group: `group-018122-af4a9eb076df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (primarily tooling/debug workflows).
- **Important symbols/config:** `ISteamAppList`; methods `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`; version macro `STEAMAPPLIST_INTERFACE_VERSION001`.
- **Dependencies:** `steam_api_common.h`, `steamtypes.h`, callback packing macros (`VALVE_CALLBACK_PACK_*`).
- **Integration role:** Accessed via `SteamAppList()` accessor; emits `SteamAppInstalled_t` / `SteamAppUninstalled_t` callbacks.
- **Risks:** Access is explicitly restricted; string buffer sizing and `-1` sentinel handling are caller-sensitive; build IDs are mutable over time.
- **Study notes:** Useful for Proton/compat tooling that needs Steam-installed app discovery rather than ownership metadata.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamapps.h`
- **Purpose:** Main client/game-server app entitlement and installation state API (subscription, DLC, depots, launch params, proof-of-purchase).
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION008`; callback structs like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`.
- **Dependencies:** `steam_api_common.h`; types like `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`.
- **Integration role:** Retrieved via both `SteamApps()` and `SteamGameServerApps()`; interacts with callback/callresult system for async operations.
- **Risks:** Mixed sync/async API requires callback discipline; branch/launch-param behavior is Steam-client dependent; legacy key APIs imply sensitive data handling.
- **Study notes:** Good reference for entitlement checks in launch flow and DLC lifecycle, plus Steam URL-based reconnect patterns.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamappticket.h`
- **Purpose:** Minimal private interface to inspect ownership ticket internals for DRM/ownership verification.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; version `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Supplies raw signed ticket bytes plus offsets for app ID / SteamID / signature segments.
- **Risks:** Low-level buffer/offset API is fragile; consumer must know data layout contracts and validate bounds carefully.
- **Study notes:** This is intentionally narrow and versioned; treat as binary parsing surface, not a high-level entitlement API.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamclient.h`
- **Purpose:** Root factory/locator for Steamworks interfaces and pipe/user lifecycle management.
- **Important symbols/config:** `ISteamClient`; `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, many `GetISteam*`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient020"`.
- **Dependencies:** `steam_api_common.h`; forward Steam interface types.
- **Integration role:** Central dispatch used under higher-level helpers (`SteamAPI_Init` path); supports advanced multi-user/gameserver multiplexing.
- **Risks:** Many lifecycle calls are marked **NOT THREADSAFE**; incorrect pipe/user release order can destabilize all dependent interfaces.
- **Study notes:** Key file for understanding how all other interfaces are wired and version-gated.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamcontroller.h`
- **Purpose:** Deprecated Steam Controller-era API retained for compatibility; superseded by `ISteamInput`.
- **Important symbols/config:** `ISteamController`; large enums (`EControllerActionOrigin`, etc.); limits (`STEAM_CONTROLLER_MAX_*`); version `SteamController007`.
- **Dependencies:** `steam_api_common.h`, optionally aliases from `isteaminput.h`.
- **Integration role:** Legacy action-set/action-origin based input abstraction, haptics, glyphs, and controller metadata.
- **Risks:** Deprecation risk; giant enums can outgrow static lookup tables; compatibility shims may diverge from modern Steam Input behavior.
- **Study notes:** Compare directly against `isteaminput.h` to map migration paths and origin naming differences.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamfriends.h`
- **Purpose:** Social graph, persona state, rich presence, overlay actions, friend/clan chat, followers.
- **Important symbols/config:** `ISteamFriends`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; interface version `SteamFriends017`.
- **Dependencies:** `steam_api_common.h`; many shared Steam types and callback IDs.
- **Integration role:** High-frequency client integration point; interacts with overlay UX, lobby invitations, rich-presence joins, and chat channels.
- **Risks:** Heavy async/state-change surface (persona/avatar/rich presence callbacks); pointer-returned strings are non-owning and ephemeral.
- **Study notes:** Core event-driven file; robust handling needs callback routing plus stale-data tolerance.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamgamecoordinator.h`
- **Purpose:** Thin message queue API between client and per-title Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`; `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`; `EGCResults`; interface version `SteamGameCoordinator001`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Binary protocol transport for game-specific GC traffic; callback hints via `GCMessageAvailable_t` and `GCMessageFailed_t`.
- **Risks:** No schema here: message type/data contracts are external; buffer sizing and queue polling are caller responsibilities.
- **Study notes:** Treat this as transport only; protocol correctness must come from title-specific message definitions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamgameserver.h`
- **Purpose:** Dedicated/listen server API: login, server metadata, player auth, heartbeats, server-browser exposure.
- **Important symbols/config:** `ISteamGameServer`; `InitGameServer`, `LogOn*`, auth-session APIs, heartbeat controls; version `SteamGameServer013`; flags `k_unServerFlag*`.
- **Dependencies:** `steam_api_common.h`; shared auth/result/ID types.
- **Integration role:** Server-side equivalent of client APIs; connects game process to Steam backend and VAC/ownership systems.
- **Risks:** Clear warning not to mix old/new auth APIs; stateful sequence requirements (set metadata before logon); network/IP/port correctness critical.
- **Study notes:** Central for multiplayer backend integration and master-server listing behavior.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of player stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`; `RequestUserStats`, `GetUserStat`, `SetUserStat`, `StoreUserStats`; version `SteamGameServerStats001`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Used by trusted servers to mutate user progression; async completion via `GSStatsReceived_t` / `GSStatsStored_t`.
- **Risks:** Writes only allowed for sanctioned server contexts and permitted stat definitions; invalid/out-of-date writes can be rejected.
- **Study notes:** Pair this with server auth flow to ensure only validated connected users are updated.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamhtmlsurface.h`
- **Purpose:** Embedded off-screen HTML browser rendered into texture + input/event bridge.
- **Important symbols/config:** `ISteamHTMLSurface`; browser handle `HHTMLBrowser`; required response APIs `AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`; version `_005`.
- **Dependencies:** `steam_api_common.h`; extensive callback macro usage.
- **Integration role:** Enables in-game web UIs via callback-driven paint and navigation events (`HTML_NeedsPaint_t`, `HTML_URLChanged_t`, etc.).
- **Risks:** API explicitly requires handling certain callbacks or browser may appear hung; raw BGRA buffer lifetime is short (until next callbacks run).
- **Study notes:** Strongly event-loop dependent; treat as state machine with mandatory acknowledgment points.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteamhttp.h`
- **Purpose:** Async HTTP client wrapper with request handles, streaming support, cookies, timeout/cert controls.
- **Important symbols/config:** `ISteamHTTP`; `CreateHTTPRequest`, `SendHTTPRequest*`, response accessors, cookie-container APIs; version `STEAMHTTP_INTERFACE_VERSION003`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Steam-managed network path usable by both user and gameserver accessors.
- **Risks:** Manual resource lifecycle (`ReleaseHTTPRequest`, cookie container release); buffer-size preflight required; SSL verification can be disabled (security hazard).
- **Study notes:** Clean separation of request construction vs async completion callbacks (`HTTPRequestCompleted_t`, headers/data received).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteaminput.h`
- **Purpose:** Modern Steam Input API (device-agnostic action sets/origins/haptics/glyphs).
- **Important symbols/config:** `ISteamInput`; limits `STEAM_INPUT_MAX_*`; enums `EInputActionOrigin`, `ESteamInputType`; version `SteamInput001`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Preferred replacement for deprecated `ISteamController`; integrates with overlay bindings and remote play session IDs.
- **Risks:** Origin enum extension over time can break fixed-size lookup tables; requires explicit init/shutdown and frame sync discipline.
- **Study notes:** Action-handle caching at startup is a key performance pattern repeated across API docs/comments.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteaminventory.h`
- **Purpose:** Full Steam Inventory query/mutation, serialization proof, promo/purchase/price and property-update APIs.
- **Important symbols/config:** `ISteamInventory`; `SteamInventoryResult_t` lifecycle, item types (`SteamItemDef_t`, `SteamItemInstanceID_t`), version `STEAMINVENTORY_INTERFACE_V003`.
- **Dependencies:** `steam_api_common.h`; callback pack macros.
- **Integration role:** Async handle-based subsystem with callback notifications (`SteamInventoryResultReady_t`, definition/price/purchase callbacks).
- **Risks:** Strict handle cleanup required (`DestroyResult`); mutation APIs can permanently consume/remove items; stale/expired serialized results need policy handling.
- **Study notes:** Important security concept: signed result serialization for remote ownership proof without exposing full inventory.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteammasterserverupdater.h`
- **Purpose:** Explicitly obsolete placeholder.
- **Important symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Build-time guard to prevent accidental inclusion of deprecated updater API.
- **Risks:** Any include is a hard compile failure.
- **Study notes:** Signals migration to other server-update pathways (now covered via `ISteamGameServer` methods).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteammatchmaking.h`
- **Purpose:** Large multiplayer discovery stack: lobbies, server-browser queries, game search, party beacons.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, `ISteamGameSearch`, `ISteamParties`; versions `SteamMatchMaking009`, `SteamMatchMakingServers002`, `SteamMatchGameSearch001`, `SteamParties002`.
- **Dependencies:** `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** Bridges client UX (lobbies/invites/chat) with backend matchmaking and direct server query callback interfaces.
- **Risks:** Very callback-heavy with multiple independent async systems; ownership/lifecycle of request handles and callback receiver objects is crucial to avoid use-after-free.
- **Study notes:** Key architectural file: combines classic server list querying and modern lobby/party workflows in one header.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_147/isteammusic.h`
- **Purpose:** Control Steam client music playback state and volume.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; version `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Optional client-side UX integration for in-game music controls tied to Steam client player.
- **Risks:** Feature availability gated by client state (`BIsEnabled`); simple API but external playback context can change asynchronously.
- **Study notes:** Small, self-contained interface useful mostly for overlay-adjacent utility features.

