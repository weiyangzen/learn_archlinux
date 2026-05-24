# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamgamecoordinator.h

Source group: `group-018170-fe1a7c8e7c57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamapps.h`
- **Purpose:** Client-side app metadata and ownership surface (subscription, DLC, install state, launch params, build ID, trial/family-sharing state).
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION008"`; `k_cubAppProofOfPurchaseKeyMax`; callbacks `DlcInstalled_t`, `NewUrlLaunchParameters_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h` types/macros (`AppId_t`, `DepotId_t`, `SteamAPICall_t`, `EResult`, callback packing macros).
- **Integration role:** Used by game/runtime code to gate content/features and react to Steam-side app state changes asynchronously.
- **Risks:** Pointer-returned strings are ephemeral; many APIs are async/callback-driven; DLC/install ownership semantics differ (installed vs owned); launch param namespace rules (`@`/`_`) can cause collisions.
- **Study notes:** Track callback IDs + call-result flows; map which checks are entitlement vs local install vs temporary license.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamappticket.h`
- **Purpose:** Minimal/private interface to fetch ownership ticket bytes plus offsets for app ID/SteamID/signature.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for fixed-width integer types.
- **Integration role:** Likely consumed by DRM/ownership-verification layers needing signed ticket material.
- **Risks:** Offset-based parsing is brittle if caller assumes wrong layout/version; buffer sizing and signature bounds must be handled carefully.
- **Study notes:** Treat returned indices as authoritative per interface version; validate all returned lengths before parsing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamclient.h`
- **Purpose:** Root low-level factory/router for Steam interfaces, user/pipe lifecycle, and process-wide hooks.
- **Important symbols/config:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient021"`; `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, `GetISteam*` family; warning hook; IPC call counter.
- **Dependencies:** `steam_api_common.h`; numerous forward-declared interface types.
- **Integration role:** Central entry point for obtaining all other SDK interfaces in custom init/multiplexing scenarios.
- **Risks:** Explicit **NOT THREADSAFE** operations around pipe/user lifecycle; version-string mismatches break interface retrieval; deprecated/private APIs still present.
- **Study notes:** Build a lifecycle map: pipe -> user -> interface retrieval -> callback loop -> release/shutdown.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamcontroller.h`
- **Purpose:** Deprecated controller API compatibility layer (superseded by `ISteamInput`) with action sets, glyphs, haptics, motion.
- **Important symbols/config:** `ISteamController`; `STEAMCONTROLLER_INTERFACE_VERSION "SteamController008"`; large `EControllerActionOrigin`; limits (`STEAM_CONTROLLER_MAX_*`).
- **Dependencies:** `steam_api_common.h`, optionally `isteaminput.h` (type aliasing when present).
- **Integration role:** Supports legacy integrations while Steam client keeps backward compatibility.
- **Risks:** Enum growth beyond SDK-known values; legacy API divergence from modern `ISteamInput`; origin-based device inference explicitly discouraged.
- **Study notes:** Prefer studying as migration shim: map old handles/functions to `ISteamInput` equivalents.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamdualsense.h`
- **Purpose:** DualSense trigger-effect data contract (Sony struct/enum definitions) for adaptive triggers.
- **Important symbols/config:** `ScePadTriggerEffectParam` (size asserted to 120), per-mode structs, trigger masks (`L2`/`R2`), control-point count 10.
- **Dependencies:** C fixed types (`uint8_t`), standalone header used by Steam Input DualSense call.
- **Integration role:** Consumed by `ISteamInput::SetDualSenseTriggerEffect` to pass hardware-specific effect payloads.
- **Risks:** Strict field ranges and packed size expectations; wrong padding/size breaks ABI; platform/legal provenance is vendor-specific.
- **Study notes:** Keep a mode/range cheat-sheet; validate parameter ranges before issuing effects.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamfriends.h`
- **Purpose:** Friends/social graph, persona state, overlay control, clan chat, rich presence, profile item metadata.
- **Important symbols/config:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends017"`; enums for relationships/states/flags; many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `steam_api_common.h`; callback packing macros; shared types (`CSteamID`, `AppId_t`, `EChatEntryType`, `EResult`).
- **Integration role:** Social UX backbone for invites, join flows, overlay navigation, chat, avatar/name updates.
- **Risks:** Heavy async/event dependency; local cache staleness (persona/avatar/rich presence); privacy/restriction flags affect behavior; transient string pointer lifetime.
- **Study notes:** Separate sync query APIs from async call-results/callback streams; document which callbacks are required for each feature path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamgamecoordinator.h`
- **Purpose:** Lightweight message queue interface to game-specific backend coordinator.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Bidirectional app-defined protocol transport layered on Steam connectivity.
- **Risks:** Manual buffer sizing/retry logic (`BufferTooSmall` keeps message queued); no schema here, so protocol discipline is external; requires poll/callback handling.
- **Study notes:** Implement robust framing + backpressure handling around `IsMessageAvailable`/`RetrieveMessage`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamgameserver.h`
- **Purpose:** Dedicated/server-side Steam integration: login, server listing metadata, user auth, reputation, packet handling.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer015"`; auth functions (`GetAuthSessionTicket`, `BeginAuthSession`), server browser metadata setters, numerous server callbacks (`GSClientApprove_t`, `GSClientDeny_t`, etc.).
- **Dependencies:** `steam_api_common.h`; networking/auth-related shared types.
- **Integration role:** Core contract for authoritative multiplayer servers and Steam master-server presence.
- **Risks:** Ordering constraints (many properties set before `LogOn`); deprecated auth APIs still exposed; mixed async callbacks and call-results; NAT/shared-socket packet plumbing complexity.
- **Study notes:** Build startup/auth state machine and deprecation migration checklist (old connect/disconnect APIs -> auth session APIs).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamgameserverstats.h`
- **Purpose:** Server-authoritative user stats/achievement read-write interface.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Enables approved game servers to sync player progression/stats with Steam backend.
- **Risks:** Permission constraints (official server IP ranges); stale/out-of-date stat conflict handling (`k_EResultInvalidParam`); async result dependency.
- **Study notes:** Ensure per-user stats lifecycle: request -> read/modify -> store -> unload/re-request.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser rendered to texture with input injection and extensive callback surface.
- **Important symbols/config:** `ISteamHTMLSurface`; `HHTMLBrowser`; `STEAMHTMLSURFACE_INTERFACE_VERSION_005`; required response methods (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); many `HTML_*` callbacks.
- **Dependencies:** `steam_api_common.h`; callback macro framework.
- **Integration role:** In-game web UI/overlay-like browser embedding with app-managed rendering and interaction loop.
- **Risks:** Must-handle callbacks or browser can stall; raw pixel pointer lifetime only until next callback pump; navigation/security policy must be explicitly enforced.
- **Study notes:** Treat as event-driven browser runtime; define mandatory callback handlers first before feature work.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteamhttp.h`
- **Purpose:** Async HTTP client with request handles, streaming response mode, cookies, TLS controls, timeouts.
- **Important symbols/config:** `ISteamHTTP`; `STEAMHTTP_INTERFACE_VERSION003`; handle types (`HTTPRequestHandle`, `HTTPCookieContainerHandle`); callbacks `HTTPRequestCompleted_t`, `HeadersReceived`, `DataReceived`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Network utility layer for client/server contexts via Steam runtime, integrated with Steam callback loop.
- **Risks:** Resource leaks if `ReleaseHTTPRequest`/cookie container release omitted; offline mode behavior changes request semantics (cache-only); streaming offset/size must match callback data exactly; certificate verification can be disabled.
- **Study notes:** Standardize request lifecycle wrappers with automatic release and timeout/error normalization.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteaminput.h`
- **Purpose:** Modern Steam Input API for multi-device action-based input, glyphs, haptics, callbacks, and DualSense trigger effects.
- **Important symbols/config:** `ISteamInput`; `STEAMINPUT_INTERFACE_VERSION "SteamInput006"`; action handle types, large `EInputActionOrigin`, config flags, glyph enums, device callbacks, `SetDualSenseTriggerEffect`.
- **Dependencies:** `steam_api_common.h`; forward declaration of `ScePadTriggerEffectParam` (from `isteamdualsense.h`).
- **Integration role:** Primary controller abstraction for current Steamworks integrations (replacing `ISteamController`).
- **Risks:** Requires manifest path/config correctness; enum extension requires bounds-safe UI lookup; explicit frame/update model can be misused (`RunFrame`, `BWaitForData`, callbacks).
- **Study notes:** Focus on action-manifest pipeline, callback enablement strategy, and migration from legacy controller API.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_159/isteaminventory.h`
- **Purpose:** Full inventory domain API: query, item properties, secure serialization, item grants/consumption/exchange, pricing/purchase, definition metadata.
- **Important symbols/config:** `ISteamInventory`; `STEAMINVENTORY_INTERFACE_V003`; core IDs (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`), async result model, callbacks (`SteamInventoryResultReady_t`, `SteamInventoryDefinitionUpdate_t`, purchase/prices results).
- **Dependencies:** `steam_api_common.h`; callback packing macros.
- **Integration role:** Commerce/inventory backbone for itemized economies and entitlements.
- **Risks:** Strict async handle lifecycle (`DestroyResult` required); rate limits/cached results; expired deserialization semantics; irreversible operations (`ConsumeItem`); server-side rule enforcement for recipes/promos/prices.
- **Study notes:** Model result-handle state transitions and safe serialization verification flow (`CheckResultSteamID`, timestamp checks).

