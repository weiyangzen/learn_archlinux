# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamunifiedmessages.h

Source group: `group-018090-2387faf4662d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamscreenshots.h`
- **Purpose:** Client API contract for screenshot capture, tagging, and VR screenshot submission into Steam library.
- **Important symbols/config:**
  - Limits: `k_nScreenshotMaxTaggedUsers`, `k_nScreenshotMaxTaggedPublishedFiles`, tag byte limits, `k_ScreenshotThumbWidth=200`.
  - Handle type: `ScreenshotHandle`, `INVALID_SCREENSHOT_HANDLE`.
  - Types: `EVRScreenshotType`.
  - Interface version: `STEAMSCREENSHOTS_INTERFACE_VERSION003`.
  - Callbacks: `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` types/macros (`CSteamID`, `PublishedFileId_t`, `EResult`, callback packing constants).
- **Integration role:** Used by games to either let overlay take screenshots or hook screenshot hotkey and feed image data/files back through Steam.
- **Risks:**
  - Thumbnail width/aspect rules can cause upload/UI issues if violated.
  - Handle lifetime is process-bound; persisting handles across runs is invalid.
  - Hook mode requires callback handling and timely `WriteScreenshot`/`AddScreenshotToLibrary`.
- **Study notes:** Track callback flow: `HookScreenshots(true)` -> `ScreenshotRequested_t` -> write/add -> `ScreenshotReady_t` -> optional tagging.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamugc.h`
- **Purpose:** Full Steam Workshop/UGC query, creation, update, subscription, and playtime-tracking interface.
- **Important symbols/config:**
  - Handles: `UGCQueryHandle_t`, `UGCUpdateHandle_t`, invalid constants.
  - Core enums: `EUGCMatchingUGCType`, `EUserUGCList`, `EUGCQuery`, `EItemState`, `EItemUpdateStatus`, `EItemPreviewType`.
  - Limits: `kNumUGCResultsPerPage=50`, `k_cchDeveloperMetadataMax=5000`.
  - Data struct: `SteamUGCDetails_t`.
  - Interface version: `STEAMUGC_INTERFACE_VERSION009`.
  - Rich callback set (`SteamUGCQueryCompleted_t`, `CreateItemResult_t`, `DownloadItemResult_t`, etc.).
- **Dependencies:** Heavy reuse of `isteamclient.h` types (`PublishedFileId_t`, `SteamAPICall_t`, `EResult`, `AppId_t`, `DepotId_t`, etc.).
- **Integration role:** Central workshop surface for both creator workflows (create/update items) and consumer workflows (query/subscribe/download/vote/favorites).
- **Risks:**
  - Many async paths require call-result wiring; missing callback handling causes silent state stalls.
  - Query handles require explicit `ReleaseQueryUGCRequest` to avoid leaks.
  - App ID constraints on query creation can invalidate requests if mismatched.
  - Item state is bitflags; treating as enum scalar will mis-handle combined states.
- **Study notes:** Map lifecycle as state machine: create query -> set options -> send -> consume results -> release; and create item -> start update -> set properties -> submit -> poll progress/callback.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamunifiedmessages.h`
- **Purpose:** Low-level binary RPC/notification interface to Steam “unified messages.”
- **Important symbols/config:**
  - `ClientUnifiedMessageHandle`, invalid handle constant.
  - Methods: `SendMethod`, response info/data retrieval, `ReleaseMethod`, `SendNotification`.
  - Interface version: `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`.
  - Callback: `SteamUnifiedMessagesSendMethodResult_t` (includes passthrough context).
- **Dependencies:** Uses callback packing macros and `EResult` from `isteamclient.h` expectations.
- **Integration role:** Language/runtime bridge for services that need serialized proto-like method calls without C++ helper layers.
- **Risks:**
  - Manual response buffer sizing and release semantics can cause truncation/leaks.
  - Binary payload format contract is external to this header; misuse is easy.
- **Study notes:** Treat as transport only; define strict serialization/versioning strategy outside this interface.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamuser.h`
- **Purpose:** User/session identity, auth handshakes, voice capture, entitlement checks, app tickets, and account security-state queries.
- **Important symbols/config:**
  - `CallbackMsg_t` IPC callback envelope.
  - Auth/ticket methods: `GetAuthSessionTicket`, `BeginAuthSession`, `CancelAuthTicket`, encrypted ticket APIs.
  - Voice pipeline: start/stop, availability, retrieval, decompression, optimal sample rate.
  - Interface version: `SteamUser019`.
  - Major callbacks: connection state, auth responses, microtxn auth, store URL response, etc.
- **Dependencies:** `isteamclient.h` types (`CSteamID`, `HAuthTicket`, `SteamAPICall_t`, enums).
- **Integration role:** Foundation for secure multiplayer identity and user-bound features across the SDK.
- **Risks:**
  - Auth APIs are handshake-coupled to server flow; wrong ordering yields invalid sessions.
  - Voice APIs drop unread frame data; low polling cadence loses audio.
  - Async ticket/store URL calls require callback handling and short-lived URL usage.
- **Study notes:** Build sequence diagrams for client-server auth path and ticket lifetime management.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamuserstats.h`
- **Purpose:** Stats/achievements/leaderboards/global stats API with async callback model.
- **Important symbols/config:**
  - Limits: `k_cchStatNameMax`, `k_cchLeaderboardNameMax`, `k_cLeaderboardDetailsMax`.
  - Handles: `SteamLeaderboard_t`, `SteamLeaderboardEntries_t`.
  - Enums: leaderboard request/sort/display/upload modes.
  - `LeaderboardEntry_t` layout.
  - Interface version: `STEAMUSERSTATS_INTERFACE_VERSION011`.
  - Callback structs for stats sync, leaderboard find/download/upload, global achievements/stats.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (`UGCHandle_t` for leaderboard attachment).
- **Integration role:** Player progression and competition backbone, plus aggregated telemetry retrieval.
- **Risks:**
  - Extensive async operations require robust callback dispatch.
  - `GetDownloadedLeaderboardEntry` data lifetime is tied to entry handle use cycle.
  - Notable header issue: both `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` use callback id `k_iSteamUserStatsCallbacks + 12` (collision risk in this version snapshot).
  - File trailer comment says `#endif // ISTEAMUSER_H` instead of `ISTEAMUSERSTATS_H` (documentation/maintenance hazard).
- **Study notes:** Verify callback IDs against adjacent SDK versions before generating strict bindings.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamutils.h`
- **Purpose:** Misc client utility surface: timing, locale, image extraction, overlay control, async call introspection, signature checks, Big Picture text input, VR mode helpers.
- **Important symbols/config:**
  - `ESteamAPICallFailure`, gamepad input enums.
  - Warning hook type: `SteamAPIWarningMessageHook_t`.
  - Interface version: `SteamUtils008`.
  - Callback/events: country change, low battery, async completion, shutdown, text input dismissed.
- **Dependencies:** `isteamclient.h` types and callback constants.
- **Integration role:** Shared utility layer used by many gameplay and platform features.
- **Risks:**
  - Overlay-driven rendering note (`BOverlayNeedsPresent`) is easy to ignore in event-driven render loops.
  - `GetAPICallResult` mismatch type risk (`k_ESteamAPICallFailureMismatchedCallback`).
  - Potential typo in comments (“an even needing a notification”) indicates docs quality variability.
- **Study notes:** In bindings, emphasize `SteamAPI_RunCallbacks` cadence and failure-reason handling.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamvideo.h`
- **Purpose:** Minimal Steam Video API (retrieve streaming URL for video app, check live broadcast status).
- **Important symbols/config:**
  - Interface version: `STEAMVIDEO_INTERFACE_V001`.
  - Callbacks via macros: `BroadcastUploadStart_t`, `BroadcastUploadStop_t`, `GetVideoURLResult_t`.
- **Dependencies:** `isteamclient.h` types/macros (`AppId_t`, `EResult`, callback packing and define macros).
- **Integration role:** Optional media/broadcast integration endpoint with callback-driven URL retrieval.
- **Risks:**
  - `GetVideoURL` is async-only; consumers must handle callback path.
  - Callback definitions depend on macro machinery not shown here; binding generators must parse those macros correctly.
- **Study notes:** Confirm macro expansion behavior in this SDK when building flat/FFI layers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/matchmakingtypes.h`
- **Purpose:** Shared data model for server browser/matchmaking server discovery.
- **Important symbols/config:**
  - Fixed-size limits for server strings/tags/data (`k_cbMaxGameServer*`).
  - `MatchMakingKeyValuePair_t` filter pair container.
  - `servernetadr_t` for IP/query/connection ports and string formatting helpers.
  - `gameserveritem_t` struct with server metadata/state.
- **Dependencies:** C stdlib headers plus optional `NETADR_H`, endian macro handling.
- **Integration role:** Common transport/data types consumed by matchmaking server APIs and likely by flat API wrappers.
- **Risks:**
  - Uses `strncpy` and static ring buffers in `ToString`; not thread-safe and easy to misuse in concurrent code.
  - “Key/value” semantics are filter-op specific; naming can mislead API users.
- **Study notes:** Treat address-string getters as transient; copy immediately if needed across threads.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steam_api.h`
- **Purpose:** Primary public C/C++ entry header for Steam client-side init/shutdown, global accessors, callback/call-result helpers, and exported glue.
- **Important symbols/config:**
  - Export macro `S_API` platform-conditional.
  - Lifecycle: `SteamAPI_Init`, `SteamAPI_Shutdown`, `SteamAPI_RunCallbacks`, restart helper.
  - Global accessors (`SteamUser()`, `SteamUGC()`, etc.).
  - Core callback helper classes/macros: `CCallbackBase`, `CCallResult`, `CCallback`, `STEAM_CALLBACK`.
  - Includes `steam_api_internal.h` for inline implementations.
- **Dependencies:** Includes broad interface surface (`isteam*.h`) and relies on shared callback constants/types.
- **Integration role:** Central integration point for all client-facing Steamworks services.
- **Risks:**
  - Header warns against caching interface pointers across modules/SDK versions.
  - Threading caveat: callbacks may execute on any calling thread if `RunCallbacks` is invoked from multiple threads.
- **Study notes:** For reliable architecture, centralize callback pump in one thread and use message dispatch internally.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steam_api_flat.h`
- **Purpose:** Auto-generated flat C ABI of Steam interfaces for non-C++/FFI consumers.
- **Important symbols/config:**
  - Re-declares primitive typedef universe and callback ID constants.
  - Exposes `SteamAPI_ISteam*_*` function-per-method wrappers.
  - Mirrors many interfaces (User, Friends, Utils, UGC, HTTP, Inventory, GameServer, etc.).
- **Dependencies:** Implicit dependency on many C++ enums/structs/types referenced but not defined in this fragment (`CSteamID`, `EResult`, etc.).
- **Integration role:** Language binding anchor (Rust/C#/Go/etc.) where vtable C++ ABI is undesirable.
- **Risks:**
  - Visible duplication bug: `typedef unsigned char uint8;` appears twice.
  - Uses C++ class types in function signatures despite “flat” intent, so pure-C consumers still need compatible declarations.
  - Very large surface area increases drift risk against interface version changes.
- **Study notes:** Validate generated header consistency against actual binary exports; consider generating per-language safe wrappers rather than direct exposure.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steam_api_internal.h`
- **Purpose:** Internal inline plumbing for context initialization, interface accessor implementations, callback macro internals, and template method bodies.
- **Important symbols/config:**
  - Internal entry points: `SteamInternal_ContextInit`, `SteamInternal_CreateInterface`.
  - Module context bootstrap (`SteamInternal_ModuleContext`) with static buffer aliasing trick.
  - Inline `CSteamAPIContext::Init/Clear` implementation loading each interface by version string.
  - Template implementations for `CCallResult` and `CCallback`.
- **Dependencies:** Assumes definitions from `steam_api.h` (classes/macros/types), interface version macros from included `isteam*.h`.
- **Integration role:** Connects public accessor API to actual steamclient interface retrieval and callback wiring.
- **Risks:**
  - Static buffer aliasing and manual layout assumptions are fragile across ABI/compiler changes.
  - `CSteamAPIContext::Clear` sets `m_pSteamMusic` twice and omits `m_pSteamVideo = NULL`; stale pointer hazard after `Clear()`.
- **Study notes:** High-priority candidate for defensive audit in this SDK snapshot due to subtle lifecycle bugs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steam_gameserver.h`
- **Purpose:** Game-server-side wrapper API around Steam initialization, context accessors, callbacks, and server-mode setup.
- **Important symbols/config:**
  - `EServerMode` auth/VAC/listing modes.
  - Init/shutdown/callback API (`SteamGameServer_Init`, `SteamGameServer_RunCallbacks`).
  - `CSteamGameServerAPIContext` with interface getters and inline `Init/Clear`.
  - Gameserver callback macros (`STEAM_GAMESERVER_CALLBACK*`).
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`; uses internal create-interface helper.
- **Integration role:** Server executable entry point for Steam authentication, server listing, networking/stats/ugc/http/inventory services.
- **Risks:**
  - Inline context access pattern mirrors client-side fragility; must ensure proper init ordering and callback pumping.
  - Mode choice (`eServerModeNoAuthentication` etc.) materially changes security/listing behavior.
- **Study notes:** Document operational runbook: init -> configure -> logon -> run callbacks loop -> shutdown, with explicit mode policy.

