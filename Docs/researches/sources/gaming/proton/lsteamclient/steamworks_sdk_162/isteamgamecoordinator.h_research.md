# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamgamecoordinator.h

Source group: `group-018184-ba9b1161cfdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamapps.h`
- **Purpose:** App/license/DLC/runtime branch metadata interface (`ISteamApps`) plus related callbacks.
- **Important symbols/config:**
  - `STEAMAPPS_INTERFACE_VERSION = "STEAMAPPS_INTERFACE_VERSION008"`.
  - Key APIs: ownership/subscription checks, DLC install/query, launch params/command line, beta branch APIs, file details, timed trial, family sharing.
  - `k_cubAppProofOfPurchaseKeyMax = 240`.
  - Callback structs: `DlcInstalled_t`, `NewUrlLaunchParameters_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h` for core typedefs/macros (`AppId_t`, `DepotId_t`, `SteamAPICall_t`, callback packing).
- **Integration role:** Central entitlement/state surface used by client code to gate features, DLC flows, branch selection, and launch routing.
- **Risks:** async callback ordering assumptions; launch/query params with reserved prefixes (`@`, `_`); branch/build IDs can change dynamically.
- **Study notes:** Track which methods are “ownership” vs “installed”; note end-of-stream sentinel behavior in `RequestAllProofOfPurchaseKeys`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamappticket.h`
- **Purpose:** Minimal interface (`ISteamAppTicket`) to extract ownership ticket bytes plus offsets for appid/steamid/signature.
- **Important symbols/config:**
  - `STEAMAPPTICKET_INTERFACE_VERSION = "STEAMAPPTICKET_INTERFACE_VERSION001"`.
  - `GetAppOwnershipTicketData(...)` returns size and index offsets (`piAppId`, `piSteamId`, `piSignature`, `pcbSignature`).
- **Dependencies:** `steamtypes.h` (`uint32`, etc.).
- **Integration role:** Used by DRM/ownership verification paths that need signed ticket material.
- **Risks:** Caller must manage buffer sizing and offset interpretation correctly.
- **Study notes:** Interface is intentionally narrow and versioned for forward compatibility.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamclient.h`
- **Purpose:** Root low-level factory/router (`ISteamClient`) for creating pipes/users and fetching all other Steam interfaces.
- **Important symbols/config:**
  - `STEAMCLIENT_INTERFACE_VERSION = "SteamClient021"`.
  - Pipe/user lifecycle: `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, `ReleaseUser`.
  - Massive getter set for subsystem interfaces (`GetISteamFriends`, `GetISteamApps`, `GetISteamInput`, etc.).
  - Perf/debug hooks: `GetIPCCallCount`, warning hook, shutdown, private/deprecated internals.
- **Dependencies:** `steam_api_common.h`; all returned interface types are declared there or related headers.
- **Integration role:** Bootstrap layer behind `SteamAPI_Init`; essential for custom multiplexed or advanced hosting flows.
- **Risks:** several APIs explicitly **not thread-safe**; version-string mismatches can break interface retrieval.
- **Study notes:** Map which getters are user vs gameserver contexts and which are deprecated/private.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamcontroller.h`
- **Purpose:** Deprecated Steam Controller API (`ISteamController`) retained for compatibility; superseded by `ISteamInput`.
- **Important symbols/config:**
  - `STEAMCONTROLLER_INTERFACE_VERSION = "SteamController008"`.
  - Constants for handle/action limits (`STEAM_CONTROLLER_MAX_*`).
  - Huge `EControllerActionOrigin` enum spanning Steam/PS/Xbox/Switch/PS5/SteamDeck/Horipad origins.
  - Action set/action layer/action data/haptics/LED/glyph helpers.
- **Dependencies:** `steam_api_common.h`, `isteaminput.h`; conditional duplicate typedef/enum definitions when `ISTEAMINPUT_H` is absent.
- **Integration role:** Backward-compatible abstraction for action-based input mapping and glyph prompts.
- **Risks:** enum growth over time; legacy callers using fixed lookup tables can overflow assumptions.
- **Study notes:** Prefer `ISteamInput`; treat this as migration/compat surface.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamdualsense.h`
- **Purpose:** Sony DualSense trigger-effect data model (`ScePadTriggerEffectParam`) used by Steam Input dual-sense API.
- **Important symbols/config:**
  - Trigger masks/index constants (`L2/R2`, `SCE_PAD_TRIGGER_EFFECT_TRIGGER_NUM=2`).
  - Modes: `OFF`, `FEEDBACK`, `WEAPON`, `VIBRATION`, multi-position/slope variants.
  - Fixed-size packed parameter structs with explicit ranges and padding.
  - `static_assert(sizeof(ScePadTriggerEffectParam) == 120)`.
- **Dependencies:** C integer types (`uint8_t`); consumed by `ISteamInput::SetDualSenseTriggerEffect`.
- **Integration role:** ABI-stable command payload for adaptive trigger effects.
- **Risks:** strict field ranges and binary layout; incorrect size/layout breaks hardware behavior.
- **Study notes:** Verify mode-specific constraints before populating command buffers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamfriends.h`
- **Purpose:** Social graph, persona, clan/chat, rich presence, overlay, followers, and profile item APIs (`ISteamFriends`).
- **Important symbols/config:**
  - `STEAMFRIENDS_INTERFACE_VERSION = "SteamFriends018"`.
  - Core enums: `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, overlay/profile item enums.
  - Limits: persona name lengths, rich presence key/value counts, group limits.
  - Extensive callbacks for persona changes, overlay activation, join requests, chat, followers, protocol navigation, equipped profile items.
- **Dependencies:** `steam_api_common.h` for `CSteamID`, `SteamAPICall_t`, callback macros.
- **Integration role:** Primary in-game social/overlay integration surface.
- **Risks:** many async/call-result paths; transient string pointers; privacy/visibility-dependent data availability.
- **Study notes:** Separate immediate getters from call-result workflows (`STEAM_CALL_RESULT`) and callback-driven updates.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamgamecoordinator.h`
- **Purpose:** Lightweight message queue interface (`ISteamGameCoordinator`) for app-specific GC RPC-style messaging.
- **Important symbols/config:**
  - `STEAMGAMECOORDINATOR_INTERFACE_VERSION = "SteamGameCoordinator001"`.
  - `EGCResults` return codes (`OK`, `NoMessage`, `BufferTooSmall`, etc.).
  - APIs: `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`.
  - Callbacks: `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Bidirectional opaque transport between client and game coordinator backend.
- **Risks:** manual buffer management; queue-head retention on too-small destination buffer.
- **Study notes:** Poll + callback hybrid model; callers should size from `IsMessageAvailable` before retrieval.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamgameserver.h`
- **Purpose:** Dedicated/listen server API (`ISteamGameServer`) for login, server listing, auth, user/session tracking, clan association.
- **Important symbols/config:**
  - `STEAMGAMESERVER_INTERFACE_VERSION = "SteamGameServer015"`.
  - Pre-login server identity/config setters (product, description, ports, tags, region).
  - Auth path: `GetAuthSessionTicket`, `BeginAuthSession`, `EndAuthSession`, license checks, group status.
  - Packet multiplexing helpers (`HandleIncomingPacket`, `GetNextOutgoingPacket`).
  - Many callbacks: approve/deny/kick, policy, reputation, clan association, compatibility.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Core backend-facing server registration and anti-abuse/authentication integration.
- **Risks:** deprecated APIs still present; ordering requirements (set properties before `LogOn`); async auth callbacks required for final decisions.
- **Study notes:** Distinguish hard requirements for modern auth flow vs deprecated compatibility functions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamgameserverstats.h`
- **Purpose:** Server-authoritative stats/achievements API for players connected to game servers.
- **Important symbols/config:**
  - `STEAMGAMESERVERSTATS_INTERFACE_VERSION = "SteamGameServerStats001"`.
  - Request/read/write/store user stats and achievements.
  - Call-result callbacks: `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Allows trusted official servers to mutate user progression data.
- **Risks:** writes only succeed for authorized official servers/stat definitions; `k_EResultInvalidParam` requires re-sync iteration.
- **Study notes:** Always pair request→mutate→store flow and handle unload callback for cache invalidation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser surface API (`ISteamHTMLSurface`) with rendering/input/callback control.
- **Important symbols/config:**
  - `STEAMHTMLSURFACE_INTERFACE_VERSION = "STEAMHTMLSURFACE_INTERFACE_VERSION_005"`.
  - Browser lifecycle: `Init/Shutdown`, `CreateBrowser`, `RemoveBrowser`.
  - Page/input features: navigation, JS execution, mouse/keyboard, scrolling, zoom, cookies, DPI scaling, devtools.
  - Mandatory callback-response contracts: `AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`.
  - Rich callback set for paint, URL/title changes, dialogs, popups, cursor, restart, etc.
- **Dependencies:** `steam_api_common.h`; callback macros heavily used.
- **Integration role:** In-game web UI embedding and controlled browsing.
- **Risks:** missing required callback handlers can stall navigation/dialog flows; pixel buffer pointer lifetime is short.
- **Study notes:** Treat as event-driven renderer with strict response obligations.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamhttp.h`
- **Purpose:** Async HTTP client interface (`ISteamHTTP`) with optional streaming and cookie-container management.
- **Important symbols/config:**
  - `STEAMHTTP_INTERFACE_VERSION = "STEAMHTTP_INTERFACE_VERSION003"`.
  - Request handles (`HTTPRequestHandle`) and cookie containers (`HTTPCookieContainerHandle`).
  - Full request setup surface: headers, params, post body, timeouts, user-agent, cert verification toggle.
  - Response accessors for headers/body/stream chunks and progress.
  - Callbacks: `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Steam-managed network HTTP path for client/gameserver integrations.
- **Risks:** handle/resource leaks if `ReleaseHTTPRequest`/`ReleaseCookieContainer` omitted; offline mode changes behavior (cache-only).
- **Study notes:** Choose non-streaming vs streaming early; buffer sizing APIs should precede reads.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteaminput.h`
- **Purpose:** Modern action-based, cross-device input API (`ISteamInput`) including callbacks, glyphs, motion, haptics, DualSense effects.
- **Important symbols/config:**
  - `STEAMINPUT_INTERFACE_VERSION = "SteamInput006"`.
  - Limits/constants (`STEAM_INPUT_MAX_*`, handle-all constant, analog min/max).
  - Large origin/type enums (`EInputActionOrigin`, `ESteamInputType`) with forward-extension guidance.
  - Data structs: `InputAnalogActionData_t`, `InputDigitalActionData_t`, `InputMotionData_t`, `SteamInputActionEvent_t`.
  - Callback enabling APIs (`EnableDeviceCallbacks`, `EnableActionEventCallbacks`) and callback structs for device/config/slot changes.
  - DualSense integration via forward-declared `ScePadTriggerEffectParam` and `SetDualSenseTriggerEffect`.
- **Dependencies:** `steam_api_common.h`; optional `isteamdualsense.h` for actual trigger-effect struct definition.
- **Integration role:** Preferred unified input layer across controller ecosystems and Steam configurations.
- **Risks:** enum expansion compatibility; requires manifest/action-handle discipline; runframe/data-flow ordering affects latency/state freshness.
- **Study notes:** Cache action handles at startup; understand callback-driven vs polling-driven update models.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteaminventory.h`
- **Purpose:** Steam Inventory querying, secure serialization, item definition access, promo/grant/consume/exchange, pricing, and property update APIs.
- **Important symbols/config:**
  - `STEAMINVENTORY_INTERFACE_VERSION = "STEAMINVENTORY_INTERFACE_V003"`.
  - Core IDs/handles: `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `SteamInventoryUpdateHandle_t`.
  - Result lifecycle: status/read/timestamp/ownership check/destroy.
  - Secure sharing: `SerializeResult` / `DeserializeResult` with signature + expiry semantics.
  - Mutation APIs: generate/promo/consume/exchange/transfer/drop/property updates.
  - Commerce APIs: `StartPurchase`, `RequestPrices`, item price queries.
  - Callbacks: `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, definition/promo/purchase/prices results.
- **Dependencies:** `steam_api_common.h` and callback packing macros.
- **Integration role:** End-to-end inventory and economy bridge between game client and Steam backend.
- **Risks:** strict async-handle lifecycle; rate limits/caching; destructive ops (`ConsumeItem`) are permanent; expired deserialized results need policy handling.
- **Study notes:** Build robust handle cleanup and state machine around `ResultReady`; verify `CheckResultSteamID` when consuming remote serialized data.

