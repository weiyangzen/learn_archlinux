# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteammasterserverupdater.h

Source group: `group-018104-6c4de4994db7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps, names, install dirs, and build IDs.
- **Important symbols/config:** `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t`, `SteamAppUninstalled_t`; callback packing via `VALVE_CALLBACK_PACK_*`.
- **Dependencies:** `steam_api_common.h`, `steamtypes.h`, Steam callback macros/accessor macros.
- **Integration role:** Utility/diagnostic layer for tools that need installed-app discovery from the local Steam client.
- **Risks:** Access-gated (“approved apps” only); `GetAppName`/`GetAppInstallDir` return `-1` when unavailable; build IDs are backend-driven and unstable.
- **Study notes:** Track callback-driven install/uninstall events rather than polling only.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamapps.h`
- **Purpose:** App entitlement/runtime metadata interface (subscription, DLC, language, launch params, build ID, ownership).
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION008`; constants like `k_cubAppProofOfPurchaseKeyMax`; callbacks/results (`DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, etc.).
- **Dependencies:** `steam_api_common.h`, Steam ID/types from common headers.
- **Integration role:** Core client/game-server checks for app ownership, DLC state, launch metadata, and proof-of-purchase flows.
- **Risks:** Many async operations/callbacks; launch param namespace reservations (`@`, `_`); legacy CD-key flows are easy to misuse; install/ownership state can differ.
- **Study notes:** Distinguish synchronous getters vs `SteamAPICall_t` call-results; handle branch/build changes as mutable.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamappticket.h`
- **Purpose:** Minimal interface to extract ownership-ticket payload and offsets (appid/steamid/signature) from Steam app tickets.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** DRM/ownership-verification helper where raw signed ticket data must be inspected.
- **Risks:** Buffer sizing and offset handling are caller-managed; contract is version-sensitive (“future proof view” with implicit field sizes).
- **Study notes:** Treat returned offsets as opaque indices into returned blob, not stable struct fields.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamclient.h`
- **Purpose:** Low-level root interface to create pipes/users and fetch all other Steam interfaces by version string.
- **Important symbols/config:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient018"`; `CreateSteamPipe`, `ConnectToGlobalUser`, many `GetISteam*`; warning hook and IPC-count APIs.
- **Dependencies:** `steam_api_common.h`; all downstream interface version strings.
- **Integration role:** Central service locator/bootstrapping layer for advanced or multiplexed Steam client/server setups.
- **Risks:** Several lifecycle calls explicitly NOT thread-safe; incorrect version strings/pipes/users can invalidate all interface retrieval; deprecated/private APIs present.
- **Study notes:** Prefer high-level `SteamAPI_Init()` unless special multiplexing/version-control is required.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamcontroller.h`
- **Purpose:** Deprecated Steam Controller-era input API (kept for compatibility), largely superseded by `ISteamInput`.
- **Important symbols/config:** `ISteamController`; `STEAMCONTROLLER_INTERFACE_VERSION "SteamController007"`; large enums (`EControllerActionOrigin`, `EControllerSource*`), action handles, motion/haptics APIs.
- **Dependencies:** `steam_api_common.h`, optionally `isteaminput.h` (type aliasing when present).
- **Integration role:** Legacy action-set/action-origin abstraction for controller prompts, remapping, haptics, motion.
- **Risks:** Deprecation risk; origin enums can expand beyond SDK version; apps must not infer device type from origin values.
- **Study notes:** For new integrations, map concepts to `ISteamInput`; preserve bounds checks for origin lookup tables.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamfriends.h`
- **Purpose:** Social graph/persona/presence/overlay/chat/clan/follow APIs.
- **Important symbols/config:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends017"`; extensive enums (`EFriendFlags`, `EPersonaState`, `EPersonaChange`) and many callbacks.
- **Dependencies:** `steam_api_common.h`; shared Steam ID/chat enums from common SDK types.
- **Integration role:** Core multiplayer UX surface: friend lists, rich presence, invite/join flows, overlays, clan chat and metadata.
- **Risks:** Many data paths are async and visibility-scoped; pointer-returned strings are transient; callbacks can be high-volume and need filtering.
- **Study notes:** Build robust callback dispatch and cache invalidation around `PersonaStateChange_t`/rich presence updates.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamgamecoordinator.h`
- **Purpose:** Message-queue interface to a title’s Game Coordinator service.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Thin transport for custom GC protocols (send message type + payload, poll/retrieve responses).
- **Risks:** Buffer sizing and queue head behavior are manual (`k_EGCResultBufferTooSmall` leaves message queued); no schema safety at this layer.
- **Study notes:** Design explicit message framing/versioning in higher-level protocol code.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamgameserver.h`
- **Purpose:** Dedicated/listen server Steam integration: login, server listing, player auth, heartbeat/network plumbing.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; server flags (`k_unServerFlag*`); callbacks for approve/deny/kick/reputation/group status.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Authoritative backend-facing surface for server identity, master-server visibility, VAC/auth, and player/license checks.
- **Risks:** Strict sequencing (set core metadata before logon); legacy and new auth APIs must not be mixed; async callbacks gate final auth decisions.
- **Study notes:** Treat connection/auth as state machine; ensure proper disconnect/cleanup to avoid stale user/server state.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of player stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Lets official servers sync per-player progression and achievement state.
- **Risks:** Writes allowed only for approved/official server contexts; invalid/outdated stats can be rejected at store time.
- **Study notes:** Re-fetch and reconcile on `k_EResultInvalidParam`; treat stats cache as per-user ephemeral.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML browser rendering/input API for in-game UI surfaces.
- **Important symbols/config:** `ISteamHTMLSurface`; `HHTMLBrowser`; `STEAMHTMLSURFACE_INTERFACE_VERSION_005`; mandatory callback-response APIs (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Embeds web content into textures with full input routing, navigation lifecycle, and render callbacks.
- **Risks:** Missing required callback handlers can stall navigation/popups; `HTML_NeedsPaint_t` buffer lifetime is short (until next callback pump); popup/new-window limitations.
- **Study notes:** Implement full callback contract before use; manage browser-handle replacement on `HTML_BrowserRestarted_t`.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteamhttp.h`
- **Purpose:** Async HTTP client (request creation, headers/body, streaming, cookies, timeouts, TLS settings).
- **Important symbols/config:** `ISteamHTTP`; `STEAMHTTP_INTERFACE_VERSION003`; handles `HTTPRequestHandle`, `HTTPCookieContainerHandle`; callbacks for completed/headers/data.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Built-in network utility for Steam-integrated titles needing HTTP/HTTPS without external stack coupling.
- **Risks:** Manual resource lifecycle (`ReleaseHTTPRequest`/cookie container release); streaming vs non-streaming retrieval paths differ; turning off cert verification is security-sensitive.
- **Study notes:** Always attach context values and timeout policy; branch handling for offline mode cache behavior.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteaminput.h`
- **Purpose:** Modern Steam Input action-based API across many controller families.
- **Important symbols/config:** `ISteamInput`; `STEAMINPUT_INTERFACE_VERSION "SteamInput001"`; action/origin/input-type enums; handles for devices/action sets/actions; motion/haptics/LED methods.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Primary abstraction for cross-device glyphs, remapping-aware actions, and advanced controller features.
- **Risks:** Enum expansion over time (origin table bounds needed); must `RunFrame`/callbacks for freshest state; handle-based APIs require startup caching discipline.
- **Study notes:** Prefer action-based prompts and `TranslateActionOrigin` for future controller compatibility.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteaminventory.h`
- **Purpose:** Steam Inventory query, secure serialization, item definitions, promo/purchase, and property updates.
- **Important symbols/config:** `ISteamInventory`; `STEAMINVENTORY_INTERFACE_V003`; key types (`SteamItemInstanceID_t`, `SteamInventoryResult_t`, `SteamInventoryUpdateHandle_t`); result callbacks (`SteamInventoryResultReady_t`, etc.).
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** End-to-end item economy surface for inventory state, proof transmission, crafting/exchange, and storefront-linked operations.
- **Risks:** Result-handle lifecycle is explicit (`DestroyResult` required); many operations are async and rate/caching sensitive; destructive ops (`ConsumeItem`, `ExchangeItems`) are irreversible.
- **Study notes:** Build a robust result-status pipeline; use minimal serialized subsets (`GetItemsByID`) for network proofs.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed.
- **Important symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Sentinel to prevent accidental use of obsolete interface.
- **Risks:** Including this header hard-fails compilation.
- **Study notes:** Replace any historical references with current `ISteamGameServer` heartbeat/listing methods.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteammatchmaking.h`
- **Purpose:** Matchmaking stack: favorites/history, lobbies, server browser queries, game search, and parties/beacons.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), `ISteamGameSearch`, `ISteamParties`; extensive callback structs for lobby/game-search/party events.
- **Dependencies:** `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** Main orchestration layer for pre-game discovery, lobby metadata/chat, server list filtering, and host/player match flows.
- **Risks:** Heavy async/callback surface; callback object lifetime issues can crash if queries aren’t canceled before destruction; many filter semantics are string-key protocol-like.
- **Study notes:** Treat lobby ownership/state transitions carefully; implement cancellation paths (`CancelQuery`, `CancelServerQuery`) defensively.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteammusic.h`
- **Purpose:** Control Steam client music playback and volume.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Lightweight media-control integration for in-game overlays/tools.
- **Risks:** Feature availability varies (`BIsEnabled`/`BIsPlaying` checks needed); minimal state model.
- **Study notes:** Treat as optional capability, not guaranteed runtime service.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_143x/isteammusicremote.h`
- **Purpose:** Expose an external/custom music player to Steam’s music UI as a “remote”.
- **Important symbols/config:** `ISteamMusicRemote`; name/icon limits (`k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`); interface version `STEAMMUSICREMOTE_INTERFACE_VERSION001`; many control-intent callbacks.
- **Dependencies:** `steam_api_common.h`, `isteammusic.h`.
- **Integration role:** Bi-directional bridge: app publishes playback/queue/playlist state, Steam client sends user control intents.
- **Risks:** Requires strict activation/deactivation and status synchronization; callback constant mix (`k_iSteamMusicCallbacks` vs remote callbacks) suggests compatibility quirks to verify in implementation.
- **Study notes:** Model it as a state-sync protocol; batch updates around `*WillChange`/`*DidChange` markers to avoid UI inconsistency.

