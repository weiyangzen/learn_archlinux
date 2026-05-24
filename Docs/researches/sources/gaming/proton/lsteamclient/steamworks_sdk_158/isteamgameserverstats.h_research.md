# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamgameserverstats.h

Source group: `group-018166-7584c682505e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamapplist.h`

- **Purpose:** Restricted API for enumerating locally installed Steam apps (debug/tooling use-case, not general game runtime).
- **Key symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` / `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h` for `AppId_t`, callback macros, interface accessor macros, packing defines.
- **Integration role:** Accessed via `SteamAppList()` or `ISteamClient::GetISteamAppList`; can drive app pickers, install-dir lookup, build-id checks.
- **Risks:** Interface is permission-gated; methods return `-1` on missing metadata; install/build state can change asynchronously; callback packing must match SDK compile settings.
- **Study notes:** Treat install list as dynamic cache; watch callback `m_iInstallFolderIndex` semantics for multi-library setups.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamapps.h`

- **Purpose:** Main app/DLC/license/runtime metadata API for a running title.
- **Key symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `k_cubAppProofOfPurchaseKeyMax`, call-result `GetFileDetails`, callbacks like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h` types/macros (`AppId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`, call-result macros).
- **Integration role:** Gating features by ownership/subscription, DLC lifecycle, launch parameter parsing, family-sharing/timed-trial behavior, file hash lookup.
- **Risks:** Many values are async/event-driven; launch query keys have reserved prefixes (`@`, `_` guidance); proof-of-purchase callbacks are multi-message streams ending with invalid app id sentinel.
- **Study notes:** Distinguish “owned” vs “installed”; prefer callback-driven refresh (`NewUrlLaunchParameters_t`, DLC install callback) over polling-heavy logic.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamappticket.h`

- **Purpose:** Minimal/private interface for extracting structured offsets from signed app ownership tickets.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for fixed-width integer types.
- **Integration role:** Supports ownership/DRM wrappers that need raw ticket blob plus appid/steamid/signature offsets.
- **Risks:** Low-level buffer/offset API is misuse-prone (size checks, pointer validity); ticket field sizes are version-implied, not self-describing.
- **Study notes:** Treat output as binary protocol data; validate returned lengths/offsets before parsing.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamclient.h`

- **Purpose:** Root low-level factory/router for Steam interfaces and user/pipe lifecycle.
- **Key symbols/config:** `ISteamClient`, `SteamClient020`, pipe/user methods (`CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`), many `GetISteam*` interface fetchers.
- **Dependencies:** `steam_api_common.h` and all interface version strings passed as `pchVersion`.
- **Integration role:** Backbone for manual/multiplexed setups (custom init, multi-gameserver process, explicit interface versioning).
- **Risks:** Several APIs explicitly **NOT THREADSAFE**; version-string mismatches can return null/invalid interfaces; deprecated/private APIs still present and easy to misuse.
- **Study notes:** Most apps should stay on high-level `SteamAPI_Init`; use this only when explicit multi-pipe/user control is required.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamcontroller.h`

- **Purpose:** Deprecated Steam Input predecessor kept for compatibility.
- **Key symbols/config:** `ISteamController`, `SteamController008`, large `EControllerActionOrigin` enum, constants (`STEAM_CONTROLLER_MAX_*`), compatibility typedef/alias path when `isteaminput.h` is included.
- **Dependencies:** `steam_api_common.h`, optionally `isteaminput.h`; shared concepts with modern input stack.
- **Integration role:** Legacy action-set/action-origin, haptics, glyph lookup, controller-type mapping in older integrations.
- **Risks:** Deprecated surface may lag features; origin enum is extensible and non-contiguous assumptions are unsafe; lookup tables must bound-check.
- **Study notes:** Prefer `ISteamInput` for new work; keep this header mainly for ABI compatibility paths.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamdualsense.h`

- **Purpose:** DualSense trigger effect data model (Sony-defined structures/modes) used by Steam Input integration.
- **Key symbols/config:** `ScePadTriggerEffectParam` (size asserted to 120), mode enum (`OFF`, `FEEDBACK`, `WEAPON`, etc.), trigger masks/indexes.
- **Dependencies:** fixed-width integer types (`uint8_t`); consumed by `ISteamInput::SetDualSenseTriggerEffect`.
- **Integration role:** Parameter block for per-trigger adaptive resistance/vibration behaviors.
- **Risks:** Strict value ranges documented in comments; invalid combinations likely no-op or undefined device behavior; binary layout must remain exact.
- **Study notes:** Populate only fields for selected mode; zero-init full struct and set `triggerMask` explicitly for L2/R2 targeting.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamfriends.h`

- **Purpose:** Large social/overlay/presence/clan/chat/follower/profile-items API.
- **Key symbols/config:** `ISteamFriends`, `SteamFriends017`, enums (`EFriendFlags`, `EPersonaState`, overlay modes), rich presence limits, many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameRichPresenceJoinRequested_t`, etc.).
- **Dependencies:** `steam_api_common.h` for Steam IDs, call results, callback packing/macros.
- **Integration role:** Core user-facing social UX integration (friends list, invites, chat, overlay flows, profile cosmetics metadata).
- **Risks:** Heavy async behavior and partial data availability (names/avatars arrive later); pointer-returned strings are non-owning/ephemeral; overlay actions can fail if UI context is not ready.
- **Study notes:** Design around callbacks and refresh loops; respect UTF-8 and key/value limits for rich presence.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamgamecoordinator.h`

- **Purpose:** App-specific messaging channel to Steam Game Coordinator backend.
- **Key symbols/config:** `ISteamGameCoordinator`, `SteamGameCoordinator001`, `EGCResults`, callbacks `GCMessageAvailable_t` / `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Custom protocol transport for game backend messages (queue read/write model).
- **Risks:** Buffer sizing discipline required (`k_EGCResultBufferTooSmall` preserves queue head); client login state gates success (`k_EGCResultNotLoggedOn`).
- **Study notes:** Use callback/poll hybrid: wait for `GCMessageAvailable_t`, then size-query + retrieve.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamgameserver.h`

- **Purpose:** Dedicated game-server API: login/advertisement/authentication/player tracking/network query packet handling.
- **Key symbols/config:** `ISteamGameServer`, `SteamGameServer015`, auth ticket flow (`GetAuthSessionTicket`/`BeginAuthSession`), server metadata setters, callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `steam_api_common.h` plus many shared enums/types (`CSteamID`, `SteamIPAddress_t`, auth/session result enums).
- **Integration role:** Core server-side Steam identity/VAC/licensing plus master-server discoverability.
- **Risks:** Several fields must be set **before** `LogOn`; deprecated methods still present and should be avoided; ticket/auth lifecycle errors can leak sessions if not ended.
- **Study notes:** Prefer modern auth path (`BeginAuthSession` family) and maintain strict connect/disconnect/session cleanup.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamgameserverstats.h`

- **Purpose:** Server-authoritative access to player stats/achievements.
- **Key symbols/config:** `ISteamGameServerStats`, `SteamGameServerStats001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`, `CSteamID`, `SteamAPICall_t`, `EResult`.
- **Integration role:** Fetch-modify-store loop for users connected to official/stat-authorized servers.
- **Risks:** Writes restricted to allowed stats and approved server IP ranges; stale or rejected writes return `k_EResultInvalidParam` and require re-sync.
- **Study notes:** Always request stats before read/write; treat store failures as state divergence and refresh.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamhtmlsurface.h`

- **Purpose:** Offscreen HTML rendering/input/JS bridge API.
- **Key symbols/config:** `ISteamHTMLSurface`, `STEAMHTMLSURFACE_INTERFACE_VERSION_005`, browser handle type `HHTMLBrowser`, extensive callback set (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, dialog callbacks).
- **Dependencies:** `steam_api_common.h` callback macros, packed callback structs.
- **Integration role:** Embed web UI into game texture pipeline with manual input forwarding and navigation control.
- **Risks:** Explicit contract requires handling `HTML_StartRequest_t`, `HTML_JSAlert_t`, `HTML_JSConfirm_t`, `HTML_FileOpenDialog_t` or browser may appear hung; paint buffer lifetime only until next callback pump.
- **Study notes:** Build a strict event dispatcher first; treat URL allow/deny policy as security boundary.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamhttp.h`

- **Purpose:** Async HTTP client abstraction with optional streaming and cookie containers.
- **Key symbols/config:** `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION003`, handles (`HTTPRequestHandle`, `HTTPCookieContainerHandle`), callbacks (`HTTPRequestCompleted_t`, headers/data received).
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h` (`EHTTPMethod`, `EHTTPStatusCode`).
- **Integration role:** In-client network requests for game services without external HTTP stack dependency.
- **Risks:** Must release request handles; streaming vs non-streaming body APIs are distinct; certificate verification can be disabled (security footgun); offline mode alters behavior (cache-only semantics).
- **Study notes:** Standardize request lifecycle wrapper (create-configure-send-handle callbacks-read body-release).

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteaminput.h`

- **Purpose:** Modern Steam Input API for action-based multi-device controller support.
- **Key symbols/config:** `ISteamInput`, `SteamInput006`, extensive origins/types enums, action handles, callbacks for device/config/slot changes, `SetDualSenseTriggerEffect`.
- **Dependencies:** `steam_api_common.h`; forward-declared `ScePadTriggerEffectParam` links to `isteamdualsense.h`.
- **Integration role:** Primary runtime input layer (action sets/layers, glyph localization, motion, haptics, device classification, Remote Play association).
- **Risks:** Requires init/runframe discipline; dynamic origin enum growth demands bounds-safe glyph/prompt mapping; mixed callback models (Steam callback + direct action callback pointer) need threading/callsite care.
- **Study notes:** Cache all action handles at startup; keep fallback glyph path for unknown future origins.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteaminventory.h`

- **Purpose:** Steam Inventory querying, serialization, item definition metadata, item operations, and purchase/pricing surfaces.
- **Key symbols/config:** `ISteamInventory`, `STEAMINVENTORY_INTERFACE_V003`, `SteamItemInstanceID_t`, `SteamItemDef_t`, result handles, update handles, callbacks (`SteamInventoryResultReady_t`, definition/prices/purchase results).
- **Dependencies:** `steam_api_common.h`; heavy use of `EResult`, `CSteamID`, call-result macros.
- **Integration role:** End-to-end item economy client API: read inventory, secure share via signed serialization, consume/exchange/promo/grants, definitions and localized properties, pricing flows.
- **Risks:** Async handle lifecycle is easy to leak (`DestroyResult` required); inventory data can be expired/stale; destructive ops (`ConsumeItem`, `ExchangeItems`) are irreversible and must be UX-protected.
- **Study notes:** Separate “display cache” path (`GetAllItems`) from “proof path” (`GetItemsByID` + `SerializeResult`); enforce strict result-status checks before using data.

