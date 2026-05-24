# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamgameserverstats.h

Source group: `group-018189-644e0d0f71a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamapps.h`
- **Purpose:** User-side app entitlement/runtime metadata interface (ownership, DLC, install state, launch params, betas, trial/family sharing state).
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION008"`; `k_cubAppProofOfPurchaseKeyMax`; callbacks `DlcInstalled_t`, `NewUrlLaunchParameters_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h`; Steam scalar/types (`AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`); callback packing macros.
- **Integration role:** Queried by game runtime for license gates, content branching, and secure launch/connect handling; async pieces rely on callback pump (`SteamAPI_RunCallbacks` path).
- **Risks:** Many string/buffer APIs require caller-managed sizes; ownership/install semantics differ (`BIsAppInstalled` vs subscribed); callback ordering and free-weekend/family-sharing edge-cases can cause wrong entitlement UX.
- **Study notes:** Distinguish immediate getters vs async (`GetFileDetails`, proof-of-purchase requests); track branch/build APIs (`GetNumBetas`, `SetActiveBeta`) for deployment tooling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamappticket.h`
- **Purpose:** Minimal API to extract app ownership ticket data for DRM/ownership verification.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION "STEAMAPPTICKET_INTERFACE_VERSION001"`.
- **Dependencies:** `steamtypes.h`; raw buffer/index output contract.
- **Integration role:** Supplies signed ticket blob plus offsets (`appid`, `steamid`, signature) for external verification logic.
- **Risks:** Low-level buffer API is easy to misuse (size, offsets, signature parsing); header comments imply version-coupled field sizes.
- **Study notes:** Treat output as opaque signed artifact; avoid hardcoding beyond version guarantees.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamclient.h`
- **Purpose:** Root factory/router for Steam interfaces and IPC pipe/user lifecycle.
- **Important symbols/config:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient023"`; pipe/user management (`CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`); many `GetISteam*` accessors.
- **Dependencies:** `steam_api_common.h`; all interface type forward declarations/macros.
- **Integration role:** Central bootstrap for advanced embedding/multiplexed server scenarios beyond `SteamAPI_Init()`.
- **Risks:** Several calls explicitly not thread-safe; wrong pipe/user pairing can break interface access; deprecated/private hooks still present and easy to overuse.
- **Study notes:** Understand separation of global user vs local user; accessor version strings are critical for ABI compatibility.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamcontroller.h`
- **Purpose:** Deprecated controller API shim (pre-`ISteamInput`) still kept for compatibility.
- **Important symbols/config:** `ISteamController`; `STEAMCONTROLLER_INTERFACE_VERSION "SteamController008"`; large `EControllerActionOrigin`; action-set/action-layer model; haptics/LED/glyph helpers.
- **Dependencies:** `steam_api_common.h`, optionally `isteaminput.h` (type alias fallback paths when absent).
- **Integration role:** Legacy input integrations map digital/analog actions to device origins and prompts.
- **Risks:** Enum is extensible and may exceed SDK-known values; deprecated status means migration pressure; dual definition paths (`#ifndef ISTEAMINPUT_H`) can create type confusion.
- **Study notes:** Prefer `ISteamInput` for new work; if maintaining legacy paths, validate origin bounds and cache action handles at startup.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamdualsense.h`
- **Purpose:** Sony DualSense trigger-effect data definitions (modes and packed parameter structs).
- **Important symbols/config:** `ScePadTriggerEffectParam` (static-asserted size 120), trigger masks/index constants, mode enum `ScePadTriggerEffectMode`, per-mode command unions.
- **Dependencies:** Standard integer types (`uint8_t` etc.); consumed by Steam Input dualsense API (`SetDualSenseTriggerEffect` in other header).
- **Integration role:** Shared ABI struct layout for adaptive trigger effects across L2/R2 commands.
- **Risks:** Strict layout/range expectations; invalid per-mode value ranges can produce undefined hardware behavior; confidential-origin header suggests licensing/compliance sensitivity.
- **Study notes:** Keep packing/size intact; respect documented field ranges and trigger masks.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamfriends.h`
- **Purpose:** Friends/social graph interface plus overlay, rich presence, clan chat, follower, and profile-item APIs.
- **Important symbols/config:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends018"`; core enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`); many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `steam_api_common.h`; callback packing; chat/overlay/community related enums/types from common headers.
- **Integration role:** Drives social UX, invites/join flows, rich presence connect strings, and overlay integrations.
- **Risks:** Heavy async/event-driven behavior; stale persona/avatar data until callbacks complete; many APIs depend on visibility scope (friend/lobby/server/clan) and may return partial data.
- **Study notes:** Audit all callback handlers for invite/join paths; enforce key/value limits for rich presence constants.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamgamecoordinator.h`
- **Purpose:** Thin message queue API to app-specific Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`; callback macros.
- **Integration role:** Transport layer for game-specific protobuf/binary GC protocols.
- **Risks:** Manual message framing/sizing; queue head remains on too-small buffer (`k_EGCResultBufferTooSmall`) requiring retry discipline; no schema safety in interface.
- **Study notes:** Implement robust receive loop with size probe + bounded buffers; tie retries to callback notifications.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamgameserver.h`
- **Purpose:** Dedicated server API for login, advertising, auth sessions, server browser data, and compatibility checks.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer015"`; lifecycle (`LogOn`, `SetAdvertiseServerActive`), auth (`GetAuthSessionTicket`, `BeginAuthSession`), packet multiplexing (`HandleIncomingPacket`).
- **Dependencies:** `steam_api_common.h`; many shared enums/types (`EDenyReason`, `EResult`, `SteamIPAddress_t`, `SteamNetworkingIdentity`); callbacks (`GSClientApprove_t`, `GSClientDeny_t`, etc.).
- **Integration role:** Core authority path for multiplayer server identity, VAC/security state, and master-server listing.
- **Risks:** Ordering constraints (set metadata before logon); deprecated auth/connect APIs still present; incorrect auth session teardown can leak player state.
- **Study notes:** Prefer modern auth ticket path and avoid deprecated connect/disconnect calls; monitor async approval/deny callbacks before admitting players.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamgameserverstats.h`
- **Purpose:** Game-server-side read/write access to player stats/achievements.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; call-results `GSStatsReceived_t`, `GSStatsStored_t`, unload callback `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`; relies on authenticated `CSteamID` context.
- **Integration role:** Server-authoritative stat updates for official server IP ranges.
- **Risks:** Writes accepted only for allowed stats and trusted server ranges; stale/out-of-date conflicts can return `k_EResultInvalidParam` requiring refresh.
- **Study notes:** Implement request-modify-store cycle with conflict handling and re-read fallback.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML rendering/input API with callback-driven navigation and JS dialog control.
- **Important symbols/config:** `ISteamHTMLSurface`; `HHTMLBrowser`; `STEAMHTMLSURFACE_INTERFACE_VERSION "STEAMHTMLSURFACE_INTERFACE_VERSION_005"`; required callback-response methods (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- **Dependencies:** `steam_api_common.h`; extensive callback macro block for paint/navigation/input lifecycle.
- **Integration role:** In-game web UI/browser surface integration (texture updates via `HTML_NeedsPaint_t`).
- **Risks:** Missing mandatory callback responses can deadlock perceived navigation; paint buffer lifetime is short (until next callbacks run); popup/new-window behavior is constrained.
- **Study notes:** Treat this as strict state machine; centralize callback dispatcher and lifetime rules for `pBGRA`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamhttp.h`
- **Purpose:** Asynchronous HTTP client interface with optional streaming and cookie containers.
- **Important symbols/config:** `ISteamHTTP`; handles `HTTPRequestHandle`, `HTTPCookieContainerHandle`; `STEAMHTTP_INTERFACE_VERSION "STEAMHTTP_INTERFACE_VERSION003"`; completion/stream callbacks.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Game/runtime network requests routed through Steam client HTTP stack.
- **Risks:** Explicit resource lifecycle (`ReleaseHTTPRequest`, cookie container release) is mandatory; request mutation after send fails; streaming vs non-streaming body access APIs differ.
- **Study notes:** Always tag requests with context values; branch codepaths for streamed responses and validate timeout semantics (`network` vs `absolute`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteaminput.h`
- **Purpose:** Current Steam Input API for action-based input, glyphs, haptics, motion, callbacks, and DualSense trigger effects.
- **Important symbols/config:** `ISteamInput`; `STEAMINPUT_INTERFACE_VERSION "SteamInput006"`; action handles/types (`InputHandle_t`, `InputDigitalActionHandle_t`), large extensible `EInputActionOrigin`, callback structs for device/config/slot changes.
- **Dependencies:** `steam_api_common.h`; forward declaration of `ScePadTriggerEffectParam` from dualsense header.
- **Integration role:** Primary abstraction over many controller families with remapping-aware action sets/layers.
- **Risks:** Must call `RunFrame` (or opt into callback-driven updates) before data is valid; origin enums extend over time; manifest path and action-handle lookup mismatches can silently break controls.
- **Study notes:** Cache handles at init; use input-type queries for device logic, not origin identity; verify callback threading expectations.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteaminventory.h`
- **Purpose:** Full Steam Inventory API: query, secure serialization, item mutation/crafting/consumption, definitions, promos, pricing, and property updates.
- **Important symbols/config:** `ISteamInventory`; `STEAMINVENTORY_INTERFACE_VERSION "STEAMINVENTORY_INTERFACE_V003"`; core IDs (`SteamItemInstanceID_t`, `SteamItemDef_t`), async result handle model, callbacks (`SteamInventoryResultReady_t`, `SteamInventoryDefinitionUpdate_t`, price/purchase results).
- **Dependencies:** `steam_api_common.h`; callback packing; SteamID and call-result infrastructure.
- **Integration role:** Authoritative player item state plus secure proof transfer between clients via signed serialized results.
- **Risks:** Strong async lifecycle requirements (`DestroyResult`); stale/expired deserialized proofs; irreversible operations (`ConsumeItem`); rate limits/caching behaviors can surprise polling code.
- **Study notes:** Build around result-handle state machine; treat serialized results as session-scoped evidence, with timestamp/ownership verification (`CheckResultSteamID`).

