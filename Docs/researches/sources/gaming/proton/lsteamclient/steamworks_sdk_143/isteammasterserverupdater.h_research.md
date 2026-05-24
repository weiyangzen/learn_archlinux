# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteammasterserverupdater.h

Source group: `group-018101-578562872a0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps and basic install metadata.
- **Important symbols/config:** `ISteamAppList`; `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`; interface version `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t`, `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h`, `steamtypes.h`; callback packing controlled by `VALVE_CALLBACK_PACK_*`.
- **Integration role:** Optional tooling/debug surface, acquired via `SteamAppList()` accessor; not general gameplay API.
- **Risks:** Access-gated by Valve approval; string buffer sizing/manual memory handling; app build IDs are mutable over time.
- **Study notes:** Track callback IDs (`k_iSteamAppListCallbacks + N`) and packing assumptions for ABI compatibility.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamapps.h`
- **Purpose:** Primary app entitlement/install/language/DLC/launch-parameter interface for client and gameserver contexts.
- **Important symbols/config:** `ISteamApps`; interface version `STEAMAPPS_INTERFACE_VERSION008`; key methods around subscription, DLC, depots, build IDs, launch args, ownership, family sharing; `STEAM_CALL_RESULT(FileDetailsResult_t)` + `GetFileDetails`.
- **Dependencies:** `steam_api_common.h` and shared Steam types/macros; callback structs (`DlcInstalled_t`, `NewUrlLaunchParameters_t`, proof-of-purchase/file details responses).
- **Integration role:** Runtime entitlement and content gating layer; also launch-path parsing and patch/branch awareness.
- **Risks:** Mixed sync/async model can cause ordering bugs; reserved launch parameter namespaces (`@`, `_`); legacy CD-key flows and free-weekend logic are easy to misuse.
- **Study notes:** Distinguish “installed” vs “owned”, and watch callback-driven updates for URL launches and key retrieval.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamappticket.h`
- **Purpose:** Minimal private interface to extract structured offsets/signature region from app ownership tickets.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; version `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Used by DRM/ownership validation wrappers needing raw ticket slices.
- **Risks:** Low-level buffer/offset API is brittle if caller mishandles lengths or assumes fixed field layout beyond documented version.
- **Study notes:** Treat returned indices/signature length as authoritative; avoid hardcoding ticket internals.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamclient.h`
- **Purpose:** Root low-level factory/router for all Steam interfaces and user/pipe lifecycle.
- **Important symbols/config:** `ISteamClient`; `CreateSteamPipe`, user connect/create/release, many `GetISteam*` accessors; interface version `SteamClient018`; warning hook + IPC count.
- **Dependencies:** `steam_api_common.h`; references most Steam subsystem interfaces.
- **Integration role:** Underpins `SteamAPI_Init` abstractions; required for advanced multiplexed client/server or custom version routing.
- **Risks:** Multiple methods marked **NOT THREADSAFE**; incorrect pipe/user lifecycle can leak/break callbacks; deprecated/private APIs still present and tempting.
- **Study notes:** Respect version-string matching (`pchVersion`) per subsystem; use only if higher-level init is insufficient.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamcontroller.h`
- **Purpose:** Deprecated controller API kept for compatibility; superseded by `ISteamInput`.
- **Important symbols/config:** `ISteamController`; interface version `SteamController007`; action sets/actions/origins/haptics/LED/motion; massive `EControllerActionOrigin` enum.
- **Dependencies:** `steam_api_common.h`, `isteaminput.h` (with conditional typedef bridging if included).
- **Integration role:** Legacy input path for older integrations and origin-glyph mapping.
- **Risks:** Enum expansion over time (caller bounds checks required); deprecation drift vs newer input features; handle/action caching required for performance.
- **Study notes:** Prefer `ISteamInput` for new work; if maintaining this, centralize origin translation and bounds-safe lookup tables.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamfriends.h`
- **Purpose:** Social graph/persona/presence/clan chat/overlay/invite APIs.
- **Important symbols/config:** `ISteamFriends`; interface version `SteamFriends017`; enums for relationship, persona state, flags/restrictions; rich presence limits (`k_cchMaxRichPresence*`); many callbacks (persona, overlay, lobby joins, chat, followers).
- **Dependencies:** `steam_api_common.h`; Steam ID and chat-related shared types.
- **Integration role:** Core social UX surface, friend status, invites, overlay routing, clan chat interoperability.
- **Risks:** Heavy async state propagation (names/avatars/presence may be stale initially); pointer lifetime warnings on returned `char*`; permission/visibility constraints differ by relation/context.
- **Study notes:** Build callback-driven cache layers; guard against absent data and chat restrictions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamgamecoordinator.h`
- **Purpose:** Thin message queue interface between app client and Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator` with `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`; `EGCResults`; version `SteamGameCoordinator001`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Transport primitive for GC protocols (app-defined message schemas).
- **Risks:** Caller-managed framing/buffer sizing; queue-head blocking when destination buffer is too small; login state dependency.
- **Study notes:** Implement robust message dispatch with retry/backpressure and strict schema/version handling.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamgameserver.h`
- **Purpose:** Dedicated server identity, auth, listing, heartbeats, and policy/reputation APIs.
- **Important symbols/config:** `ISteamGameServer`; version `SteamGameServer012`; server metadata setters; login (`LogOn*`), client auth (old + new APIs), heartbeats, socket-share packet bridge, clan compatibility calls; server flags `k_unServerFlag*`.
- **Dependencies:** `steam_api_common.h`; many shared enums/types (`EResult`, deny reasons, auth types, `CSteamID`).
- **Integration role:** Authoritative server-side Steam integration for discovery and trust.
- **Risks:** Mixing old/new auth APIs is explicitly discouraged; timing/order constraints before `LogOn`; network byte-order/host-order footguns in packet APIs.
- **Study notes:** Separate bootstrap (identity/metadata) from runtime updates; design around async callbacks (`GSClientApprove_t`, `GSClientDeny_t`, etc.).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamgameserverstats.h`
- **Purpose:** Game server-managed user stats/achievements read/write path.
- **Important symbols/config:** `ISteamGameServerStats`; version `SteamGameServerStats001`; `RequestUserStats`, `GetUserStat`, `SetUserStat`, `StoreUserStats`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Lets official servers mutate whitelisted stat/achievement fields for connected users.
- **Risks:** Write permissions constrained to approved servers/stat definitions; stale data if not refreshed; error `k_EResultInvalidParam` requires reconciliation logic.
- **Study notes:** Treat `StoreUserStats` as transactional boundary and re-pull values on rejection.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamhtmlsurface.h`
- **Purpose:** Embedded browser-to-texture API with full input/event bridge.
- **Important symbols/config:** `ISteamHTMLSurface`; browser handle type `HHTMLBrowser`; version `STEAMHTMLSURFACE_INTERFACE_VERSION_005`; required callback-response pairs (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- **Dependencies:** `steam_api_common.h`; callback packing macros.
- **Integration role:** In-game web UI rendering, navigation control, scripted integration, overlay-like browser behaviors.
- **Risks:** Mandatory callback handling (missing handlers can hang navigation/UI); raw BGRA pointer lifetime only until next callbacks run; popup/new-window limitations.
- **Study notes:** Build a strict event loop contract and texture upload pipeline keyed by `unPageSerial`.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteamhttp.h`
- **Purpose:** Async HTTP client with request handles, streaming, cookies, and timeout controls.
- **Important symbols/config:** `ISteamHTTP`; versions/handles (`HTTPRequestHandle`, `HTTPCookieContainerHandle`, `STEAMHTTP_INTERFACE_VERSION003`); send methods (`SendHTTPRequest`, streaming variant); response callbacks (`HTTPRequestCompleted_t`, headers/data received).
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Engine-side web requests without external HTTP stack dependency.
- **Risks:** Manual resource lifecycle (`ReleaseHTTPRequest`, cookie containers); buffer-size choreography needed for headers/body; optional certificate verification can weaken security if disabled.
- **Study notes:** Standardize wrapper enforcing timeout, TLS verification, and always-release semantics.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteaminput.h`
- **Purpose:** Modern Steam Input abstraction for action-based multi-device controller support.
- **Important symbols/config:** `ISteamInput`; interface `SteamInput001`; action handles, action sets/layers, origins, glyph/string lookup, motion, rumble/haptics/LED, controller mapping helpers.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Preferred replacement for `ISteamController`; unified controller UX with Steam remapping ecosystem.
- **Risks:** Origin enums are extensible (bounds checks mandatory); requires startup handle caching and regular frame sync (`RunFrame`).
- **Study notes:** Use action-name-to-handle resolution once at init; never infer controller type from origin enum alone.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteaminventory.h`
- **Purpose:** Full inventory query, serialization/auth proof, item mutation, promo/purchase/pricing APIs.
- **Important symbols/config:** `ISteamInventory`; interface `STEAMINVENTORY_INTERFACE_V003`; core IDs (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`); async result callbacks (`SteamInventoryResultReady_t`, definition/prices/purchase callbacks).
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Economy backbone: item ownership snapshots, secure peer proofs, consumptions/exchanges, monetization hooks.
- **Risks:** Handle-heavy async lifecycle (`DestroyResult` required); mutating APIs are irreversible (`ConsumeItem`); expired deserialize results require policy decisions.
- **Study notes:** Separate read vs mutation pipelines; verify remote proofs with `CheckResultSteamID` + timestamp age checks.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteammasterserverupdater.h`
- **Purpose:** Explicitly unused/deprecated header.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Compile-time guard preventing legacy usage.
- **Risks:** Any include will hard-fail compilation.
- **Study notes:** Remove legacy references; use current server APIs in `ISteamGameServer`.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteammatchmaking.h`
- **Purpose:** Lobbies, server browser querying, game search, and party beacon APIs.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), `ISteamGameSearch`, `ISteamParties`; enums for lobby type/filter/distance/chat-member state; extensive callback structs (`Lobby*`, search/party callbacks).
- **Dependencies:** `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery/join flow hub from favorites through lobby orchestration to host/player matchmaking.
- **Risks:** Complex async callback ownership (must cancel queries before handler destruction); filter semantics are prefix-boolean and easy to misuse; lobby ownership/race edge cases.
- **Study notes:** Encapsulate each subsystem (lobby/server list/party) with clear state machines and cancellation discipline.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteammusic.h`
- **Purpose:** Control/query Steam client music playback state.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; interface `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Optional media control integration for in-game UX.
- **Risks:** Availability-dependent (`BIsEnabled`/`BIsPlaying`); simple API likely unsuitable for complex media workflows.
- **Study notes:** Treat as thin remote-control layer, not full media library API.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143/isteammusicremote.h`
- **Purpose:** Register external music service with Steam Music UI and synchronize playback/queue/playlist state.
- **Important symbols/config:** `ISteamMusicRemote`; limits `k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`; interface `STEAMMUSICREMOTE_INTERFACE_VERSION001`; callbacks for activation/control intents.
- **Dependencies:** `steam_api_common.h`, `isteammusic.h`.
- **Integration role:** Bidirectional bridge where app exposes metadata/capabilities and receives user control intents from Steam.
- **Risks:** Strict sequencing expectations (`WillChange`/`DidChange` patterns); callback constant usage appears inconsistent in some declarations (`k_iSteamMusicCallbacks` vs remote callbacks), worth verifying against SDK version.
- **Study notes:** Implement robust state sync with idempotent updates and capability gating (play/queue/playlist flags).

