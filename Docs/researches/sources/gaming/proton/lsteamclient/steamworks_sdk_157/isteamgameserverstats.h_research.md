# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamgameserverstats.h

Source group: `group-018162-1b94fa7c7da7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (primarily tooling/debug workflows).
- **Important symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION` (`...001`), callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h`, callback packing macros (`VALVE_CALLBACK_PACK_*`), `AppId_t`.
- **Integration role:** Accessed via `SteamAppList()`; also exposed through `ISteamClient::GetISteamAppList`.
- **Risks:** Restricted entitlement means calls may be unavailable at runtime; name/install-dir methods can return `-1`; build IDs are explicitly volatile.
- **Study notes:** Track install-folder index semantics across multiple libraries; treat callback events as source-of-truth for install/uninstall state updates.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamapps.h`
- **Purpose:** Core app entitlement/install/DLC/license metadata interface for the running app and related apps.
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION` (`...008`), `k_cubAppProofOfPurchaseKeyMax`, callbacks like `DlcInstalled_t`, `NewUrlLaunchParameters_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h`, `CSteamID`, `SteamAPICall_t`, result/callback machinery.
- **Integration role:** Primary ownership/DLC checks (`BIsSubscribed*`, `BIsDlcInstalled`), launch param extraction, proof-of-purchase key flows, depot/install-dir queries.
- **Risks:** Many values are dynamic (family sharing owner, trial status, app build id); async key/file details flows require callback handling; launch params with reserved prefixes (`@`, `_`) should be treated carefully.
- **Study notes:** Separate “installed” from “owned” logic; map which methods are sync vs async call-result; validate URL-launch handling path (`GetLaunchQueryParam`/`GetLaunchCommandLine` + callback).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamappticket.h`
- **Purpose:** Private, versioned surface to extract ownership ticket data for DRM/ownership checks.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION` (`...001`).
- **Dependencies:** `steamtypes.h`, ticket-buffer offset conventions (`piAppId`, `piSteamId`, `piSignature`, `pcbSignature`).
- **Integration role:** Low-level ticket parsing entrypoint rather than full high-level auth APIs.
- **Risks:** Offset-based output is easy to misuse; caller must honor implicit field sizes for this interface version.
- **Study notes:** Treat returned buffer as signed opaque blob plus validated offsets; document expected endian/size assumptions where consumed.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamclient.h`
- **Purpose:** Root factory/transport interface for obtaining all Steamworks subsystem interfaces and pipe/user lifecycles.
- **Important symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION` (`SteamClient020`), global accessor `SteamClient()`.
- **Dependencies:** Broadly all Steam interface forward declarations/types from `steam_api_common.h`.
- **Integration role:** Creates pipes/users, returns typed interfaces (`GetISteamFriends`, `GetISteamApps`, `GetISteamInput`, etc.), central in custom/multiplexed setups.
- **Risks:** Multiple lifecycle APIs are marked **NOT THREADSAFE**; many interfaces are version-string based and mismatch-prone; private/deprecated APIs still present.
- **Study notes:** For normal apps prefer `SteamAPI_Init`; if using directly, define strict ownership/order for `CreateSteamPipe`, user creation, interface fetches, and shutdown.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamcontroller.h`
- **Purpose:** Deprecated Steam Controller-era input API kept for compatibility; superseded by `ISteamInput`.
- **Important symbols/config:** `ISteamController`, `STEAMCONTROLLER_INTERFACE_VERSION` (`SteamController008`), large `EControllerActionOrigin` enum, max constants (`STEAM_CONTROLLER_MAX_*`).
- **Dependencies:** `steam_api_common.h`, optionally `isteaminput.h` (type aliasing if included).
- **Integration role:** Action-set based controller input, glyph/origin lookup, haptics/LED, basic device typing.
- **Risks:** Deprecation risk and future removal from SDK headers; origin enums can extend beyond local SDK assumptions; duplicated types when mixing with `ISteamInput`.
- **Study notes:** Prefer migration path to `ISteamInput`; if retained, harden bounds checks for origin enum values and avoid controller-type inference from origin.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamdualsense.h`
- **Purpose:** Sony DualSense trigger-effect data structures/constants used by Steam Input DualSense trigger APIs.
- **Important symbols/config:** `ScePadTriggerEffectParam` (size asserted `120`), trigger masks (`L2`/`R2`), mode enum (`OFF`, `FEEDBACK`, `WEAPON`, etc.).
- **Dependencies:** Fixed-layout C structs, `uint8_t`, C++11 `static_assert`.
- **Integration role:** Parameter payload for `ISteamInput::SetDualSenseTriggerEffect`.
- **Risks:** Strict binary layout requirements; invalid position/strength ranges can produce undefined hardware behavior; confidential-origin header may impose handling constraints.
- **Study notes:** Treat comments’ numeric ranges as contract; zero-padding/layout preservation is critical for ABI correctness.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamfriends.h`
- **Purpose:** Comprehensive social graph/persona/overlay/chat/clan/rich-presence interface.
- **Important symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION` (`SteamFriends017`), enums for relationships/states/flags, rich callback set (`PersonaStateChange_t`, overlay/game join/chat events, profile items).
- **Dependencies:** `steam_api_common.h`, `CSteamID`, call-results, callback pack macros.
- **Integration role:** Friend iteration, presence, invites, overlay navigation, clan chat, profile metadata, follower APIs.
- **Risks:** Many APIs are async/event-driven and visibility-scoped (friend/lobby/server membership); pointer-returned strings are transient; metadata and rich presence have strict limits.
- **Study notes:** Build a callback-driven cache for persona/presence; enforce UTF-8 and buffer-size limits; clearly separate overlay actions from backend social-state reads.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamgamecoordinator.h`
- **Purpose:** Thin message queue interface to an app-specific Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION` (`SteamGameCoordinator001`), callbacks `GCMessageAvailable_t`/`GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`, callback pack macros.
- **Integration role:** Send typed binary messages and poll/retrieve inbound messages.
- **Risks:** Buffer sizing is caller-managed (`k_EGCResultBufferTooSmall`); ordering/backpressure concerns if retrieval loop lags; minimal built-in framing/validation.
- **Study notes:** Use robust message envelope/versioning at app protocol layer; handle `NoMessage` and partial-buffer paths without dropping queue head.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamgameserver.h`
- **Purpose:** Dedicated server Steam integration: login, listing, auth, player/session tracking, reputation, clan association.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION` (`SteamGameServer015`), auth methods (`GetAuthSessionTicket`/`BeginAuthSession`), many server metadata setters.
- **Dependencies:** `steam_api_common.h`, auth/result enums, networking identity types, callback system.
- **Integration role:** Core server identity and master-server presence control plus per-player Steam auth/licensing.
- **Risks:** Strong sequencing constraints (basic metadata before `LogOn`); deprecated auth paths still present and easy to misuse; shared-socket packet handling requires disciplined frame order.
- **Study notes:** Prefer modern auth (`BeginAuthSession` family); define server startup checklist (set metadata, logon, advertise); monitor callbacks for approval/deny/kick and policy changes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of user stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION` (`SteamGameServerStats001`), call results `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`, `CSteamID`, async call-result flow.
- **Integration role:** Pull, mutate, and persist player stats from official game servers.
- **Risks:** Writes only valid for allowed stats and official server IP ranges; stale/out-of-date values can trigger invalid-param store responses; unloaded stats require re-request.
- **Study notes:** Cache per-user stat lifecycle; on store failure, re-read and reconcile server-returned canonical values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML renderer/browser surface with input injection and extensive callbacks.
- **Important symbols/config:** `ISteamHTMLSurface`, `HHTMLBrowser`, interface version `..._005`, mandatory response APIs (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`), large callback set (`HTML_NeedsPaint_t`, navigation/UI events).
- **Dependencies:** `steam_api_common.h`, callback packing/macros, texture/upload consumer on app side.
- **Integration role:** Embed web UI into game textures; handle navigation policy, JS dialogs, file dialogs, and paint streaming.
- **Risks:** Explicitly requires handlers for key callbacks or browser may appear hung; paint buffer lifetime tied to callback cycle; popup handling is limited (new windows auto-destroyed unless app recreates).
- **Study notes:** Implement a strict callback dispatcher first; treat `pBGRA` as transient; gate allowed URLs in `HTML_StartRequest_t`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteamhttp.h`
- **Purpose:** Async HTTP client (requests, streaming, headers/body retrieval, cookies, TLS policy).
- **Important symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `HTTPCookieContainerHandle`, interface `...003`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`, call-result/callback model.
- **Integration role:** General web service integration for client and gameserver contexts.
- **Risks:** Manual resource lifecycle (`ReleaseHTTPRequest`, cookie container release); many setters valid only pre-send; disabling cert verification is dangerous; offline mode changes request behavior (cache-only).
- **Study notes:** Always pair request creation with explicit release; choose full-body vs streaming path up front; implement timeout + retry policy via timeout APIs and completion status.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteaminput.h`
- **Purpose:** Modern Steam Input API for multi-device action mapping, glyphs, motion, haptics, and callbacks.
- **Important symbols/config:** `ISteamInput`, `STEAMINPUT_INTERFACE_VERSION` (`SteamInput006`), max constants (`STEAM_INPUT_MAX_*`), large `EInputActionOrigin`, motion structs (`InputMotionData_t`, `InputMotionDataV2_t`), `SetDualSenseTriggerEffect`.
- **Dependencies:** `steam_api_common.h`, callback framework, forward declaration of `ScePadTriggerEffectParam` (from `isteamdualsense.h`).
- **Integration role:** Primary input abstraction replacing `ISteamController`, with action sets/layers and per-device capability handling.
- **Risks:** Requires proper `Init`/`RunFrame` model; callback enabling choices affect latency and state visibility; enum expansion requires defensive bounds handling; mixed gamepad emulation slots can shift.
- **Study notes:** Resolve all action handles at startup; centralize per-frame input update path; use type/origin translation helpers for future-proof glyph/UI prompts.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_157/isteaminventory.h`
- **Purpose:** Async inventory query, proof/serialization, item grants/consumption/exchange, pricing, and property updates.
- **Important symbols/config:** `ISteamInventory`, `SteamInventoryResult_t`, `SteamItemDetails_t`, interface `STEAMINVENTORY_INTERFACE_V003`, callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryRequestPricesResult_t`.
- **Dependencies:** `steam_api_common.h`, `CSteamID`, `EResult`, callback/call-result model.
- **Integration role:** End-to-end item state management including secure result serialization for remote proof and backend-driven definitions/pricing.
- **Risks:** Heavy async handle lifecycle (`DestroyResult` mandatory); operations are rate-limited/cached; some APIs deprecated/prototyping-only/restricted; item mutation is irreversible (`ConsumeItem`).
- **Study notes:** Build robust result-handle state machine; distinguish definition metadata from per-instance properties; verify `DeserializeResult` status (`Expired` vs hard fail) before trust decisions.

