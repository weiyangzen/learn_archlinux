# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamgameserverstats.h

Source group: `group-018174-3162dbfb1fe3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamapps.h`
- **Purpose:** App/license-facing Steamworks interface for ownership, DLC, install state, launch params, beta branches, and content integrity.
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION`=`"STEAMAPPS_INTERFACE_VERSION008"`, `k_cubAppProofOfPurchaseKeyMax`=240, callbacks like `DlcInstalled_t`, `NewUrlLaunchParameters_t`, `AppProofOfPurchaseKeyResponse_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h`, Steam typedefs (`AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`), callback packing macros.
- **Integration role:** Runtime gatekeeper for entitlement-sensitive behavior (DLC paths, family sharing, timed trials, app owner checks, branch/build awareness).
- **Risks:** Async-heavy flows can be misused if callbacks are ignored; launch query keys reserve `@` and `_` prefixes; build/branch data can change dynamically; ownership checks must not be cached too aggressively.
- **Study notes:** Track which calls are immediate vs callback/call-result based; map DLC lifecycle across `BIsDlcInstalled`, install/uninstall calls, and `DlcInstalled_t`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamappticket.h`
- **Purpose:** Narrow interface to extract verifiable ownership-ticket data and offsets into the raw signed ticket buffer.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, interface version `"STEAMAPPTICKET_INTERFACE_VERSION001"`.
- **Dependencies:** `steamtypes.h` and fixed-width integer semantics.
- **Integration role:** Used by DRM/ownership verification code paths that need appid/steamid/signature segments.
- **Risks:** Offset-based parsing is ABI-sensitive; caller must supply correct buffer sizes and validate returned lengths before trust.
- **Study notes:** Treat outputs as binary protocol metadata, not high-level identity truth without signature verification path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamclient.h`
- **Purpose:** Low-level root factory for Steam interfaces, pipes/users, and cross-interface versioned access.
- **Important symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION`=`"SteamClient021"`, accessors `SteamClient()` / `SteamGameServerClient()`, many `GetISteam*` methods.
- **Dependencies:** `steam_api_common.h`, all interface forward declarations, interface version strings.
- **Integration role:** Central multiplexing layer used by wrapper/runtime glue (especially non-standard init, multi-user, or game-server-in-one-process scenarios).
- **Risks:** Several lifecycle APIs are explicitly **not thread-safe**; version-string mismatch breaks interface retrieval; deprecated/private hooks still present and easy to misuse.
- **Study notes:** Model this as “interface locator + IPC session manager”; verify lifecycle ordering for create/connect/release paths.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamcontroller.h`
- **Purpose:** Legacy Steam Controller API retained for compatibility, superseded by `ISteamInput`.
- **Important symbols/config:** `ISteamController`, `"SteamController008"`, large `EControllerActionOrigin` compatibility enum across device families, limits like `STEAM_CONTROLLER_MAX_COUNT`.
- **Dependencies:** `steam_api_common.h`, conditional coupling with `isteaminput.h` (`#ifdef ISTEAMINPUT_H` aliases/types).
- **Integration role:** Back-compat layer for older action-set integrations and glyph/origin translation.
- **Risks:** Deprecation means long-term migration pressure; giant origin enum is extensible and non-contiguous assumptions are unsafe; mixed compile paths with/without `ISTEAMINPUT_H` can subtly change typedef behavior.
- **Study notes:** Compare one-to-one method families with `ISteamInput` to plan migration and reduce dual-path maintenance.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamdualsense.h`
- **Purpose:** Defines DualSense trigger-effect parameter ABI (modes, payload shapes, packed command block).
- **Important symbols/config:** `ScePadTriggerEffectMode`, `ScePadTriggerEffectParam`, control-point constants, trigger masks, compile-time size check `sizeof(...) == 120`.
- **Dependencies:** C fixed-width integer types and C/C++ ABI layout expectations.
- **Integration role:** Data contract consumed by Steam Input’s DualSense trigger-effect setter (`SetDualSenseTriggerEffect` in `isteaminput.h`).
- **Risks:** Binary layout is critical; padding fields must remain exact; invalid range values for positions/strength/frequency can produce undefined device behavior.
- **Study notes:** Treat this header as wire-format spec, not business logic.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamfriends.h`
- **Purpose:** Full social graph/persona/overlay/rich-presence/clan chat interface.
- **Important symbols/config:** `ISteamFriends`, version `"SteamFriends017"`, enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), size limits (`k_cchMaxRichPresenceValueLength`, etc.), extensive callback structs.
- **Dependencies:** `steam_api_common.h`, Steam IDs/types, callback packing macros.
- **Integration role:** Primary user-social integration point for UI overlays, invites, chat, and presence-driven joining.
- **Risks:** Data freshness is asynchronous; many APIs depend on prior requests/callbacks; rich presence key/value limits can silently truncate intent; overlay actions require careful URI/protocol handling.
- **Study notes:** Map high-level features to callback chains (persona updates, join requests, avatar loading, equipped profile items).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamgamecoordinator.h`
- **Purpose:** Thin message-queue interface to app-specific Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, interface version `"SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Transport boundary for custom GC protocols (message type + opaque payload).
- **Risks:** Buffer sizing and queue handling errors are common (`k_EGCResultBufferTooSmall` preserves head message); caller owns protocol framing/validation.
- **Study notes:** Implement robust poll/retrieve loops keyed by callback notifications and exact message-size handling.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamgameserver.h`
- **Purpose:** Dedicated/hosted server-side Steam identity, listing, auth, and policy interface.
- **Important symbols/config:** `ISteamGameServer`, version `"SteamGameServer015"`, login (`LogOn`, `LogOnAnonymous`), auth (`GetAuthSessionTicket`, `BeginAuthSession`), server metadata setters, callbacks like `GSClientApprove_t`, `GSClientDeny_t`.
- **Dependencies:** `steam_api_common.h`, networking identity/IP types, many auth/result enums.
- **Integration role:** Core online-server integration layer tying server browser advertisement, trust, player auth, and Steam backend state.
- **Risks:** Init/login ordering constraints are strict; deprecated auth APIs still present and should be avoided; incorrect advertise/query packet handling can break discoverability or leak bad metadata.
- **Study notes:** Separate pre-login immutable config from post-login mutable state, then map auth session lifecycle end-to-end.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamgameserverstats.h`
- **Purpose:** Server-authoritative stats/achievement read-write API for connected users.
- **Important symbols/config:** `ISteamGameServerStats`, version `"SteamGameServerStats001"`, callback-driven methods (`RequestUserStats`, `StoreUserStats`) and result structs (`GSStatsReceived_t`, `GSStatsStored_t`).
- **Dependencies:** `steam_api_common.h`, Steam call-result/callback mechanism.
- **Integration role:** Backend-synced stat mutation channel for official servers with permissioned stat definitions.
- **Risks:** Writes only succeed for authorized server IP ranges/stat configs; stale or invalid param uploads can be rejected and require re-sync iteration.
- **Study notes:** Always gate reads/writes on successful `RequestUserStats` result and reconcile after `k_EResultInvalidParam`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamhtmlsurface.h`
- **Purpose:** Offscreen embedded HTML renderer with input injection and callback-driven navigation/paint lifecycle.
- **Important symbols/config:** `ISteamHTMLSurface`, `HHTMLBrowser`, invalid handle constant, interface `"STEAMHTMLSURFACE_INTERFACE_VERSION_005"`, large callback suite (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.).
- **Dependencies:** `steam_api_common.h`, callback macros/packing.
- **Integration role:** In-game web UI/overlay texture rendering surface with explicit browser object lifecycle.
- **Risks:** Header explicitly requires handlers for `HTML_StartRequest_t`, JS dialog callbacks, and file dialog callback; missing responses can stall navigation/UI flows.
- **Study notes:** Treat as state machine: create browser, handle mandatory callbacks, render on paint callbacks, and enforce navigation policy via `AllowStartRequest`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteamhttp.h`
- **Purpose:** Asynchronous HTTP client abstraction (request handles, callbacks, streaming, cookies, TLS controls).
- **Important symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `HTTPCookieContainerHandle`, version `"STEAMHTTP_INTERFACE_VERSION003"`, completion/headers/data callbacks.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Generic transport utility for game/client services without bundling a separate HTTP stack.
- **Risks:** Requires explicit request/cookie handle cleanup; streaming vs buffered response APIs are distinct; disabling certificate verification is dangerous; offline Steam mode alters behavior (`only-if-cached`).
- **Study notes:** Standardize a wrapper that enforces timeout, TLS verification, callback dispatch, and `ReleaseHTTPRequest`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteaminput.h`
- **Purpose:** Modern Steam Input API for cross-device action abstraction, glyphs, haptics, callbacks, and DualSense extensions.
- **Important symbols/config:** `ISteamInput`, version `"SteamInput006"`, action/origin enums (`EInputActionOrigin`), action handles, callback structs (`SteamInputDeviceConnected_t`, `SteamInputConfigurationLoaded_t`), DualSense method `SetDualSenseTriggerEffect`.
- **Dependencies:** `steam_api_common.h`; forward declaration linkage to `ScePadTriggerEffectParam` (from `isteamdualsense.h`).
- **Integration role:** Preferred input integration layer replacing `ISteamController`, with richer callback model and device/session config introspection.
- **Risks:** Large extensible enums require bounds-safe lookup; requires manifest path/handle caching discipline; callback timing occurs inside `RunFrame`/`SteamAPI_RunCallbacks` and can create reentrancy surprises.
- **Study notes:** Prioritize manifest-driven handle initialization and migration off legacy controller APIs; verify per-frame update policy (`Init` mode + `RunFrame` strategy).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_160/isteaminventory.h`
- **Purpose:** Steam Inventory query, serialization, mutation, pricing, and item-definition interface.
- **Important symbols/config:** `ISteamInventory`, `SteamItemInstanceID_t`, `SteamItemDef_t`, result/update handles, interface `"STEAMINVENTORY_INTERFACE_V003"`, callbacks (`SteamInventoryResultReady_t`, definition/pricing/purchase result structs).
- **Dependencies:** `steam_api_common.h`, callback packing macros, Steam identity/result types.
- **Integration role:** End-to-end inventory platform bridge for entitlement-like items, promos, crafting/exchange, property updates, and store-linked purchase flows.
- **Risks:** Asynchronous result-handle lifecycle must be managed (`DestroyResult`); result expiration semantics require timestamp-aware trust; destructive APIs (`ConsumeItem`, exchanges) need strong server/game-side guardrails.
- **Study notes:** Treat inventory ops as transactional async workflows; isolate unsafe mutation paths behind higher-level validation and audit logging.

