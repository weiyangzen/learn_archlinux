# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteammasterserverupdater.h

Source group: `group-018134-2e0ca56ce60a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (primarily tooling/debug scenarios).
- **Important symbols/config:** `ISteamAppList` (`GetNumInstalledApps`, `GetInstalledApps`, name/install-dir/build-id queries), interface tag `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h`, `steamtypes.h`, callback-pack macros (`VALVE_CALLBACK_PACK_*`).
- **Integration role:** Accessed via `SteamAppList()` and via `ISteamClient::GetISteamAppList`; provides local client install inventory.
- **Risks:** Access is permission-gated by Valve; string buffer sizing and `-1` sentinel handling required; build IDs are explicitly volatile.
- **Study notes:** Compare to `ISteamApps` install APIs for overlap and expected fallback when restricted interface is unavailable.

### `isteamapps.h`
- **Purpose:** Core app entitlement/install/runtime metadata API for game client and gameserver contexts.
- **Important symbols/config:** `ISteamApps`; constants `k_cubAppProofOfPurchaseKeyMax`, interface `STEAMAPPS_INTERFACE_VERSION008`; async/file-related `GetFileDetails`; DLC, ownership, launch params, family sharing, timed trial APIs; callbacks like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h`; types from shared Steam headers (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`).
- **Integration role:** Usually obtained through `SteamApps()`/`SteamGameServerApps()` and also `ISteamClient::GetISteamApps`; feeds entitlement checks, DLC UX, launch-argument handling.
- **Risks:** Heavy async/callback contract; branch/launch parameter semantics can be misused; legacy key APIs are sensitive and policy-driven.
- **Study notes:** Track which methods are ownership-only vs ownership+installed; map callbacks to client event loop requirements.

### `isteamappticket.h`
- **Purpose:** Minimal private interface for extracting ownership-ticket data offsets/signature from app tickets.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, interface version `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Likely consumed by DRM/ownership validation wrappers that need structured view over signed ticket blobs.
- **Risks:** Buffer/offset arithmetic correctness is critical; ABI stability tied to implicit field sizes called out in comments.
- **Study notes:** Validate expected `uint32 appid` and `uint64 steamid` assumptions when matching external parsers.

### `isteamclient.h`
- **Purpose:** Low-level interface factory/session manager for nearly all Steamworks interfaces.
- **Important symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient020"`, pipe/user lifecycle (`CreateSteamPipe`, `CreateLocalUser`, `ReleaseUser`), many `GetISteam*` accessors, IPC counter, warning hook, shutdown semantics.
- **Dependencies:** `steam_api_common.h` and all forward-declared interface types.
- **Integration role:** Root entry for custom initialization/versioning, multiplexed servers, and non-default interface retrieval.
- **Risks:** Multiple methods explicitly **not thread-safe**; version-string mismatches can break interface retrieval; deprecated/private methods mixed in API surface.
- **Study notes:** In wrappers, confirm pipe/user ownership and cleanup paths before any interface call usage.

### `isteamcontroller.h`
- **Purpose:** Deprecated controller API retained for compatibility; superseded by `ISteamInput`.
- **Important symbols/config:** Controller limits (`STEAM_CONTROLLER_MAX_*`), very large `EControllerActionOrigin` enum, `ISteamController` methods for action sets/actions/origins/haptics/glyphs; interface `SteamController007`.
- **Dependencies:** `steam_api_common.h`, optionally `isteaminput.h` (type aliasing when included).
- **Integration role:** Legacy input bindings/glyph paths for older integrations while newer code should use `ISteamInput`.
- **Risks:** Enum growth/bounds assumptions called out in comments; mixed compatibility with `ISteamInput`; deprecation increases long-term maintenance risk.
- **Study notes:** Audit call sites for migration opportunities to `ISteamInput` equivalents.

### `isteamfriends.h`
- **Purpose:** Social graph/persona/presence/overlay/chat/clan APIs.
- **Important symbols/config:** `ISteamFriends`, interface `SteamFriends017`, extensive enums (`EFriendRelationship`, `EPersonaState`, flags/restrictions), rich presence keys/limits, many callbacks (`PersonaStateChange_t`, overlay/lobby/chat/follower/protocol-navigation events).
- **Dependencies:** `steam_api_common.h`, Steam ID/game/chat types.
- **Integration role:** Central for in-game social UX, overlay launching, invites, avatars, clan chat, and presence synchronization.
- **Risks:** Strong async/event-driven behavior; many methods return transient `const char*`; privacy/restriction states can alter expected behavior.
- **Study notes:** Build a callback matrix by feature (avatars, invites, chat, presence) to avoid missed event handling.

### `isteamgamecoordinator.h`
- **Purpose:** Thin message-queue interface between client and app-specific Game Coordinator backend.
- **Important symbols/config:** `EGCResults`, `ISteamGameCoordinator` (`SendMessage`, `IsMessageAvailable`, `RetrieveMessage`), interface `SteamGameCoordinator001`, callbacks `GCMessageAvailable_t`/`GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Transport layer for title-specific protobuf/binary protocols used by services like matchmaking/economy logic.
- **Risks:** Buffer sizing and message framing are caller-managed; failures are coarse-grained; queue-drain discipline required.
- **Study notes:** Pair with title protocol schemas to interpret `unMsgType` and payload contracts.

### `isteamgameserver.h`
- **Purpose:** Full Steam game-server API (login, auth, server browser metadata, heartbeats, reputation, compatibility).
- **Important symbols/config:** `ISteamGameServer`, interface `SteamGameServer013`, flags (`k_unServerFlag*`), old/new auth APIs, socket-share packet APIs, callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `steam_api_common.h`; many shared auth/network/result types.
- **Integration role:** Authoritative server identity and player authentication path; server listing/discovery metadata bridge.
- **Risks:** Strict login/setup ordering; do-not-mix old/new auth systems; async auth callbacks mandatory for correctness/security.
- **Study notes:** Verify initialization sequence (`Set*` fields before logon) and callback coverage for deny/kick/reputation outcomes.

### `isteamgameserverstats.h`
- **Purpose:** Server-side read/write access to player stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`, interface `SteamGameServerStats001`, request/store call-results, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Lets official game servers update user progression under Steam policy constraints.
- **Risks:** Updates only valid for allowed stats and authorized server ranges; async freshness/unload handling needed.
- **Study notes:** Treat `k_EResultInvalidParam` on store as reconciliation signal and refresh local copies.

### `isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML renderer/input bridge for in-game browser surfaces.
- **Important symbols/config:** `ISteamHTMLSurface`, `HHTMLBrowser`, interface `STEAMHTMLSURFACE_INTERFACE_VERSION_005`, rich callback set for paint/navigation/dialogs/cursor/new-window/restart.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Enables embedded web UI rendered to textures with app-managed input/event loop.
- **Risks:** API explicitly requires handling specific callbacks (`HTML_StartRequest_t`, JS dialogs, file dialog) or browser may hang; raw pixel pointer lifetime is short (until next callback pump).
- **Study notes:** Document mandatory callback responses and browser-handle replacement flow (`HTML_BrowserRestarted_t`).

### `isteamhttp.h`
- **Purpose:** Asynchronous HTTP client abstraction with Steam-managed request handles/cookie containers.
- **Important symbols/config:** `ISteamHTTP`, interface `STEAMHTTP_INTERFACE_VERSION003`, request lifecycle (`CreateHTTPRequest`→`Send`→callbacks→`ReleaseHTTPRequest`), stream mode callbacks, TLS verification toggle, timeout controls.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Network utility layer for title services without bundling separate HTTP stack.
- **Risks:** Resource leaks if request/cookie handles not released; streaming vs non-streaming body retrieval paths are incompatible; disabling certificate verification is high-risk.
- **Study notes:** Standardize per-request policy (timeouts, TLS verification, cookie isolation) and callback-to-buffer handling pattern.

### `isteaminput.h`
- **Purpose:** Primary modern Steam Input API for controller abstraction/actions/origins/haptics.
- **Important symbols/config:** `ISteamInput`, interface `SteamInput001`, max constants (`STEAM_INPUT_MAX_*`), enums for source modes/origins/types, action handle model, motion and output APIs.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Preferred input layer for multi-controller-type support, glyph localization, and action-set workflows.
- **Risks:** Large extensible enums require bounds-safe lookup tables; handle caching expected for performance; requires regular `RunFrame`/callback pump.
- **Study notes:** Compare one-to-one migration from `ISteamController` methods and origin enums for legacy projects.

### `isteaminventory.h`
- **Purpose:** Steam Inventory service API for querying, proving, mutating, pricing, and purchasing items.
- **Important symbols/config:** `ISteamInventory`, interface `STEAMINVENTORY_INTERFACE_V003`, item/result/update handle types, result serialization/deserialization, promo/grant/exchange/consume/update-property flows, price/purchase call-results.
- **Dependencies:** `steam_api_common.h`; callback packing macros.
- **Integration role:** Core economy/inventory subsystem bridge with async result handles and signed transferable inventory proofs.
- **Risks:** Requires strict result-handle lifecycle (`DestroyResult`); mutation APIs can permanently consume/remove items; serialization may return expired-but-usable data requiring policy decisions.
- **Study notes:** Separate “query/read proof” and “mutation/commerce” paths in architecture docs; enforce result-status checks before data access.

### `isteammasterserverupdater.h`
- **Purpose:** Explicitly disabled legacy header.
- **Important symbols/config:** Single directive `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Prevents accidental inclusion of deprecated master server updater API.
- **Risks:** Any include will hard-fail compilation.
- **Study notes:** Remove/guard stale include paths in older code.

### `isteammatchmaking.h`
- **Purpose:** Matchmaking surfaces for favorites, lobbies, server browser queries, game search, and parties/beacons.
- **Important symbols/config:** `ISteamMatchmaking` (`RequestLobbyList`, filters, lobby lifecycle), `ISteamMatchmakingServers` + callback interfaces, `ISteamGameSearch`, `ISteamParties`; interface versions `SteamMatchMaking009`, `SteamMatchMakingServers002`, `SteamMatchGameSearch001`, `SteamParties002`; large callback set for lobby/server/party events.
- **Dependencies:** `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** Main orchestration layer for client-side discovery and session formation across multiple paradigms (lobbies/server lists/party beacons).
- **Risks:** Multi-interface async complexity; request handles/queries must be canceled/released to avoid callback-into-destroyed-object crashes (explicitly documented).
- **Study notes:** Model each subsystem separately (lobby vs server list vs game search vs parties) and enforce handle lifetime ownership rules.

### `isteammusic.h`
- **Purpose:** Control Steam client music playback from game context.
- **Important symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, interface `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t` and `VolumeHasChanged_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Optional UX integration for media controls and volume/status awareness.
- **Risks:** Limited surface and client-state-dependent behavior (`BIsEnabled`/`BIsPlaying`); should not be assumed available in all environments.
- **Study notes:** Treat as optional feature with graceful no-op handling.

