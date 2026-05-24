# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamgameserverstats.h

Source group: `group-018158-b443967383c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (mainly tooling/debug flows).
- **Important symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` / `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h`, callback packing macros, `AppId_t`.
- **Integration role:** Optional interface retrieved through Steam client plumbing for install discovery and app metadata lookup (`name`, `install dir`, `buildid`).
- **Risks:** Access is approval-gated; string buffer sizing and `-1` return handling are caller-sensitive; callback packing mismatch can break ABI.
- **Study notes:** Verify where `GetISteamAppList` is requested and whether callback handlers exist for install/uninstall churn.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamapps.h`
- **Purpose:** App ownership/licensing/DLC/build/runtime launch-parameter surface for the running title.
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `k_cubAppProofOfPurchaseKeyMax`, key callbacks (`DlcInstalled_t`, `NewUrlLaunchParameters_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`).
- **Dependencies:** `steam_api_common.h`, `AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`/call-result macros.
- **Integration role:** Core runtime checks (subscription, DLC state, install depots, branch, build ID, family sharing, trial limits).
- **Risks:** Heavy async/callback semantics; launch query params have reserved namespaces (`@`, `_`); proof-of-purchase and trial logic can regress entitlement flows.
- **Study notes:** Map call-result handling paths and ensure polling/dispatch (`RunCallbacks`) is wired where app/license state changes matter.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamappticket.h`
- **Purpose:** Private versioned accessor for extracting ownership ticket data offsets/signature.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`, fixed-width assumptions (appid `uint32`, steamid `uint64` per comment).
- **Integration role:** Supplies DRM/ownership-verification consumers with structured view into signed ticket buffer.
- **Risks:** Low-level offset API is fragile if caller misinterprets layout/version; buffer length and index outputs require strict validation.
- **Study notes:** Confirm all consumers gate on returned size and treat offsets as untrusted until bounds-checked.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamclient.h`
- **Purpose:** Master factory/router for Steam interfaces and process-level pipe/user lifecycle.
- **Important symbols/config:** `ISteamClient`, `SteamClient020`, `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, many `GetISteam*` accessors.
- **Dependencies:** `steam_api_common.h`, version-string based interface lookup, numerous forward interface types.
- **Integration role:** Central ABI entrypoint used to obtain subsystem interfaces (friends/apps/input/http/inventory/etc.) for user or gameserver contexts.
- **Risks:** Multiple APIs marked **NOT THREADSAFE**; wrong interface version strings break retrieval; deprecated/private methods still present for compatibility.
- **Study notes:** Trace pipe/user ownership and shutdown path (`BShutdownIfAllPipesClosed`) to avoid leaks or invalid handles.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamcontroller.h`
- **Purpose:** Legacy Steam Controller API retained for compatibility; superseded by `ISteamInput`.
- **Important symbols/config:** `STEAMCONTROLLER_INTERFACE_VERSION "SteamController008"`, max constants, huge `EControllerActionOrigin` enum, action-set/action APIs.
- **Dependencies:** `steam_api_common.h`, includes `isteaminput.h` and aliases types when available.
- **Integration role:** Backward-compat controller binding/input/haptics/origin glyph path for older integrations.
- **Risks:** Deprecation drift vs modern input API; very large origin enum can outgrow static lookup tables; dual API surface increases maintenance complexity.
- **Study notes:** Prefer mapping usage to `ISteamInput`; keep enum-bound checks anywhere origin→UI lookup tables exist.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamdualsense.h`
- **Purpose:** DualSense trigger-effect data model (Sony-defined modes/params) used by Steam Input integration.
- **Important symbols/config:** Trigger masks/indexes, `ScePadTriggerEffectMode`, command unions/structs, `static_assert(sizeof(...)=120)`.
- **Dependencies:** C fixed-width types (`uint8_t`), C/C++ compatibility guards.
- **Integration role:** Parameter payload format passed into Steam Input’s `SetDualSenseTriggerEffect`.
- **Risks:** Tight binary layout requirements; invalid range values (position/strength/frequency) can produce undefined device behavior.
- **Study notes:** Treat this as ABI contract; validate mode-specific fields before submitting commands.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamfriends.h`
- **Purpose:** Comprehensive social layer: persona/friends/clans/chat/rich presence/overlay/profile items.
- **Important symbols/config:** `ISteamFriends`, `SteamFriends017`, many enums (`EFriendFlags`, `EPersonaState`, `EPersonaChange`, overlay modes), rich presence limits.
- **Dependencies:** `steam_api_common.h`, callback packing, many Steam core types (`CSteamID`, `AppId_t`, `SteamAPICall_t`).
- **Integration role:** Drives in-game social UX and overlay interactions; extensive callback ecosystem for state changes and async results.
- **Risks:** Pointer lifetime notes on returned strings; async state lag (persona/avatar data); large callback surface increases missed-handler risk.
- **Study notes:** Audit callback registrations (`PersonaStateChange_t`, join requests, unread changes) and rich presence key usage against documented limits.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamgamecoordinator.h`
- **Purpose:** Thin message-queue interface between game client and app-specific Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `SteamGameCoordinator001`, callbacks `GCMessageAvailable_t` / `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`, callback constants.
- **Integration role:** Transport for custom protobuf/binary game messages outside generic Steam APIs.
- **Risks:** Caller-managed buffering and message framing; handling `BufferTooSmall` correctly is required to avoid stuck queue head.
- **Study notes:** Inspect consumers for robust loop: check availability, size probe, retrieve, decode, and backoff on `NotLoggedOn`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamgameserver.h`
- **Purpose:** Dedicated server-side Steam integration: login, auth, browser metadata, reputation, clan association.
- **Important symbols/config:** `ISteamGameServer`, `SteamGameServer015`, auth/session APIs (`GetAuthSessionTicket`, `BeginAuthSession`), many callbacks (`GSClientApprove_t`, `GSClientDeny_t`, etc.).
- **Dependencies:** `steam_api_common.h`, game-server callback domains, Steam networking identity/IP abstractions.
- **Integration role:** Core for authenticated multiplayer server presence and policy/security signaling (VAC/secure status, listings, user validation).
- **Risks:** Ordering constraints (set product/description/etc. before `LogOn`); deprecated auth APIs still present and easy to misuse; server listing data can desync if update methods not called.
- **Study notes:** Confirm migration to `BeginAuthSession` path and check heartbeat/advertisement lifecycle around startup/shutdown.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamgameserverstats.h`
- **Purpose:** Server-authoritative stats/achievement read-write for connected users.
- **Important symbols/config:** `ISteamGameServerStats`, `SteamGameServerStats001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`, call-result patterns, `CSteamID`.
- **Integration role:** Enables official servers to update whitelisted stats and achievements, then persist to Steam backend.
- **Risks:** Only approved stats/servers can write; stale data and `InvalidParam` store responses require reconciliation; async sequencing is mandatory.
- **Study notes:** Verify request→mutate→store workflow and retry/refresh behavior on callback errors.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML renderer into app-managed texture with full input/event bridge.
- **Important symbols/config:** `ISteamHTMLSurface`, `STEAMHTMLSURFACE_INTERFACE_VERSION_005`, `HHTMLBrowser`, many callbacks (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, JS/file dialog callbacks).
- **Dependencies:** `steam_api_common.h`, callback packing, browser handle lifecycle.
- **Integration role:** In-game web UI/offscreen browser integration with explicit rendering and interaction callbacks.
- **Risks:** Mandatory callback responses (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`) or browser can appear hung; paint buffer validity is frame-limited.
- **Study notes:** Ensure callback thread/timing assumptions are respected and page navigation policy is explicit.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction (request construction, send/stream, headers/body/cookies/timeouts).
- **Important symbols/config:** `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION003`, handles (`HTTPRequestHandle`, cookie containers), callbacks (`HTTPRequestCompleted_t`, headers/data received).
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`, call handle + callback dispatch.
- **Integration role:** Network utility layer shared by client and gameserver contexts (`SteamHTTP`, `SteamGameServerHTTP`).
- **Risks:** Resource leaks if `ReleaseHTTPRequest`/cookie containers not freed; streaming vs non-streaming APIs are distinct; certificate verification can be disabled.
- **Study notes:** Audit timeout strategy (`network activity` vs `absolute`) and enforce cert-verification policy for production endpoints.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/isteaminput.h`
- **Purpose:** Modern Steam Input API for action-based, device-agnostic controller integration.
- **Important symbols/config:** `ISteamInput`, `SteamInput006`, action manifest path API, action sets/layers, large `EInputActionOrigin`, callback/event hooks, DualSense trigger hook.
- **Dependencies:** `steam_api_common.h`, shared controller types, forward `ScePadTriggerEffectParam` from DualSense header.
- **Integration role:** Primary input abstraction across controller families, glyph/text localization, motion/haptics/LED, device lifecycle callbacks.
- **Risks:** Requires proper `Init` + `RunFrame` strategy; origin enums are extensible and can exceed static tables; misuse of callback mode can introduce latency/race bugs.
- **Study notes:** Check whether project uses explicit-runframe mode, validates action handles at startup, and bounds-checks origin-to-glyph mapping paths.

