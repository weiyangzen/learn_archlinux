# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamgamecoordinator.h

Source group: `group-018194-12e23b7c6796`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamapps.h`
- **Purpose:** App/license-facing Steam client interface: ownership, DLC, install state, launch params, beta branches, and proof-of-purchase/file metadata queries.
- **Important symbols/configuration:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION009`; `k_cubAppProofOfPurchaseKeyMax`; callbacks/results like `DlcInstalled_t`, `NewUrlLaunchParameters_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h` (`AppId_t`, `DepotId_t`, `SteamAPICall_t`, `EResult`, callback packing macros).
- **Integration role:** Consumed by game runtime for entitlement gating, DLC UX, install/depot introspection, secure launch parameter handling, and async result/callback flow.
- **Risks:** Many APIs are async/callback-driven; buffer-size correctness for string outputs; launch-parameter trust model (`@`/`_` reserved conventions); build/depot/beta data can change dynamically.
- **Study notes:** Map all callback IDs and app lifecycle moments (startup, relaunch, DLC install) to handler paths before modifying wrappers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamappticket.h`
- **Purpose:** Minimal interface to retrieve signed app ownership ticket data and offsets for appid/steamid/signature.
- **Important symbols/configuration:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (fixed-width integer and Steam primitive types).
- **Integration role:** Security/DRM-adjacent checks where caller validates ownership data from a raw ticket buffer.
- **Risks:** Caller must manage buffer length and interpret returned indices correctly; misuse can cause invalid verification logic.
- **Study notes:** Treat as low-level binary contract; confirm ticket parsing assumptions per interface version.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamclient.h`
- **Purpose:** Root factory/router for Steam interfaces, pipe/user lifecycle, and low-level client/server multiplexing.
- **Important symbols/configuration:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient023"`; pipe/user methods (`CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`); many `GetISteam*` accessors.
- **Dependencies:** `steam_api_common.h` plus all interface forward declarations/macros.
- **Integration role:** Central indirection layer used by loader/wrapper code to bind correct interface versions and obtain subsystem pointers.
- **Risks:** Explicit NOT THREADSAFE warnings on pipe/user lifecycle; version-string mismatch risk across accessor calls; deprecated/private APIs still present.
- **Study notes:** For compatibility work, track which `GetISteam*` versions are requested by Proton/lsteamclient and where fallback logic exists.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamcontroller.h`
- **Purpose:** Deprecated Steam Controller API façade (kept for compatibility), overlapping with modern Steam Input.
- **Important symbols/configuration:** `ISteamController`; `STEAMCONTROLLER_INTERFACE_VERSION "SteamController008"`; large `EControllerActionOrigin`; max constants (`STEAM_CONTROLLER_MAX_*`).
- **Dependencies:** `steam_api_common.h`, conditional overlap with `isteaminput.h`.
- **Integration role:** Legacy input integrations still using action sets/actions/haptics/origin glyph mapping.
- **Risks:** Enum growth over time (explicitly warned); dual-definition behavior when `ISTEAMINPUT_H` is/ isn’t present; migration gap between controller and input APIs.
- **Study notes:** Prefer studying alongside `isteaminput.h` to understand one-to-one/near-one-to-one migration points.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamdualsense.h`
- **Purpose:** Sony trigger-effect data model (DualSense adaptive trigger commands/params).
- **Important symbols/configuration:** `ScePadTriggerEffectParam` fixed-size contract (`static_assert sizeof == 120`), mode enum, per-trigger masks/indices, command union.
- **Dependencies:** C stdint-style types (`uint8_t`), consumed by Steam Input dual-sense method.
- **Integration role:** Binary parameter payload used by `ISteamInput::SetDualSenseTriggerEffect`.
- **Risks:** Strict ranges documented in comments; wrong mode/field combinations can produce undefined controller behavior; size/layout ABI sensitivity.
- **Study notes:** Keep packing/size invariants intact; validate value ranges before dispatch.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamfriends.h`
- **Purpose:** Social graph, persona, overlay interactions, clan/chat, rich presence, follower/profile item APIs.
- **Important symbols/configuration:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends018"`; key enums (`EFriendFlags`, `EPersonaState`, `EPersonaChange`); rich presence limits (`k_cchMaxRichPresence*`); many callbacks.
- **Dependencies:** `steam_api_common.h` for Steam IDs, call results, callback packing.
- **Integration role:** Core social integration layer for UI, invites, join flows, overlay, avatar/profile metadata.
- **Risks:** Heavy async event surface; privacy/availability constraints (data only known in certain contexts); string size constraints; many “magic key” semantics in rich presence.
- **Study notes:** Build callback-to-feature matrix (join, chat, overlay, profile updates) to avoid missing state transitions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamgamecoordinator.h`
- **Purpose:** Lightweight message queue transport to per-title Game Coordinator backend.
- **Important symbols/configuration:** `ISteamGameCoordinator`; `EGCResults`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** IPC-like request/response channel for game-specific protocols (message type + payload).
- **Risks:** Buffer sizing on `RetrieveMessage`; polling/callback synchronization; no schema safety at this layer.
- **Study notes:** Document message type registry elsewhere; this header only defines transport semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamgameserver.h`
- **Purpose:** Dedicated/listen server identity, auth, master-server advertisement, and player-session server-side Steam API.
- **Important symbols/configuration:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer015"`; auth ticket flow (`GetAuthSessionTicket`/`BeginAuthSession`/`EndAuthSession`); server metadata setters; callbacks like `GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`.
- **Dependencies:** `steam_api_common.h` for networking IDs, auth/result enums, callback macros.
- **Integration role:** Backbone for secure server registration, player validation, server browser visibility, and clan/reputation integrations.
- **Risks:** Ordering constraints (set core metadata before `LogOn`); deprecated auth paths still present; shared-socket packet handling requires careful frame sequencing.
- **Study notes:** Separate modern auth path from deprecated methods in audits; validate all callback handling for approval/deny/kick.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of user stats/achievements for connected players.
- **Important symbols/configuration:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`; call-result macros and Steam IDs.
- **Integration role:** Game server path for fetching/updating/storing player stats where backend permits official server edits.
- **Risks:** Async update races; invalid/out-of-date stat writes (`k_EResultInvalidParam` requires resync); permission gating to official server IP ranges.
- **Study notes:** On store failure, re-query and reconcile rather than retrying blind writes.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser-in-texture API with full input injection and callback-based navigation/dialog control.
- **Important symbols/configuration:** `ISteamHTMLSurface`; `STEAMHTMLSURFACE_INTERFACE_VERSION_005`; `HHTMLBrowser`; required callback-response methods (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- **Dependencies:** `steam_api_common.h`, Steam callback macros (`STEAM_CALLBACK_BEGIN/END`).
- **Integration role:** In-game web rendering/interaction surface used by overlays/tools/UX flows.
- **Risks:** Explicit requirement to implement specific callbacks or browser can appear hung; high-frequency paint callback handling/perf; security implications of URL/script handling.
- **Study notes:** Treat as state machine: creation -> ready -> navigation gate -> paint/update -> teardown/restart.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteamhttp.h`
- **Purpose:** Async HTTP client wrapper with request handles, streaming response mode, cookies, timeouts, and TLS policy toggles.
- **Important symbols/configuration:** `ISteamHTTP`; `STEAMHTTP_INTERFACE_VERSION003`; handle types (`HTTPRequestHandle`, `HTTPCookieContainerHandle`); callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h` (`EHTTPMethod`, `EHTTPStatusCode`).
- **Integration role:** Networking utility interface for both client and gameserver contexts (`SteamHTTP` and `SteamGameServerHTTP` accessors).
- **Risks:** Mandatory handle lifecycle cleanup (`ReleaseHTTPRequest`); buffering requirements for headers/body/stream chunks; optional disabling of cert verification is security-sensitive.
- **Study notes:** Prefer strict timeout and certificate defaults; only use streaming path when consumer handles chunk ordering/offsets robustly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteaminput.h`
- **Purpose:** Modern Steam Input API covering action sets, glyphs, callbacks, controller types, motion/haptics, and DualSense trigger effects.
- **Important symbols/configuration:** `ISteamInput`; `STEAMINPUT_INTERFACE_VERSION "SteamInput006"`; large `EInputActionOrigin`; action data structs; device/action callbacks (`SteamInputDeviceConnected_t`, `SteamInputConfigurationLoaded_t`, etc.).
- **Dependencies:** `steam_api_common.h`; forward declaration of `ScePadTriggerEffectParam` from `isteamdualsense.h`.
- **Integration role:** Primary input abstraction for multi-device/controller remapping and low-latency action polling.
- **Risks:** Enum can expand beyond SDK-known values; initialization/runframe model differences (`Init(bExplicitlyCallRunFrame)`); callback threading/timing assumptions.
- **Study notes:** Cache action handles at startup; guard lookup tables by bounds; align overlay glyph usage with reported input type and origin translation methods.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_164/isteaminventory.h`
- **Purpose:** Steam Inventory querying, secure result serialization, item definition metadata, promo/drop/purchase flows, and property updates.
- **Important symbols/configuration:** `ISteamInventory`; `STEAMINVENTORY_INTERFACE_V003`; IDs/handles (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `SteamInventoryUpdateHandle_t`); callbacks for result readiness/definition updates/prices/purchase.
- **Dependencies:** `steam_api_common.h` for result enums, IDs, call results, macros.
- **Integration role:** End-to-end economy/inventory integration layer, including anti-forgery item proof (`SerializeResult`/`DeserializeResult`) for multiplayer trust.
- **Risks:** Result-handle lifecycle leaks if `DestroyResult` missed; stale/expired deserialized data handling; rate limits/cached results on inventory queries; destructive operations (`ConsumeItem`, `ExchangeItems`) are irreversible.
- **Study notes:** Build strict result-status handling (`Pending/OK/Expired/error`) and explicit UX around destructive inventory changes.

