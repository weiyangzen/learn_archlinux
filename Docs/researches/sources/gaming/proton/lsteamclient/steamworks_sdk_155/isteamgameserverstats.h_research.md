# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamgameserverstats.h

Source group: `group-018154-b079a4cd4822`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamapplist.h`
- Purpose: Restricted app-list API for enumerating locally installed Steam apps (primarily tooling/debug workflows).
- Important symbols/config: `ISteamAppList`, `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`, interface version `STEAMAPPLIST_INTERFACE_VERSION001`.
- Dependencies: `steam_api_common.h`, `AppId_t`, `STEAM_DEFINE_USER_INTERFACE_ACCESSOR`, callback packing macros.
- Integration role: Accessed via `SteamAppList()`/`ISteamClient::GetISteamAppList`; emits install/uninstall callbacks (`SteamAppInstalled_t`, `SteamAppUninstalled_t`).
- Risks: Access is explicitly permission-gated; string buffer sizing and `-1` sentinel handling are caller responsibility; callback struct packing must match ABI.
- Study notes: Track where install folder index is consumed, and verify behavior across multi-library setups.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamapps.h`
- Purpose: Main app entitlement/runtime metadata interface (ownership, DLC, install info, launch params, trial status, proof-of-purchase keys).
- Important symbols/config: `ISteamApps`, `BIsSubscribed*`, `BIsDlcInstalled`, `GetDLCCount`/`BGetDLCDataByIndex`, `GetLaunchQueryParam`, `GetLaunchCommandLine`, `BIsTimedTrial`, `SetDlcContext`, interface `STEAMAPPS_INTERFACE_VERSION008`.
- Dependencies: `steam_api_common.h`, many shared SDK types (`AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`), callback packing.
- Integration role: User-side app state provider, exposed via `SteamApps()` and `ISteamClient::GetISteamApps`; async via call results/callback structs (`FileDetailsResult_t`, `TimedTrialStatus_t`, etc.).
- Risks: Mixed sync/async semantics can be misused; reserved launch param namespaces (`@`, `_`); backend-driven values (build ID, ownership) can change at runtime.
- Study notes: Map each async method to callback handling paths and ensure branch/DLC UX uses fresh state.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamappticket.h`
- Purpose: Narrow/private interface to extract ownership-ticket data fields for stronger ownership checks.
- Important symbols/config: `ISteamAppTicket::GetAppOwnershipTicketData`, interface `STEAMAPPTICKET_INTERFACE_VERSION001`.
- Dependencies: `steamtypes.h`; raw buffer/index protocol (appid/steamid/signature offsets).
- Integration role: Low-level ticket parsing input for DRM/ownership validation layers.
- Risks: Buffer length/index handling is error-prone; interface comments imply version-coupled field sizes (currently `uint32` appid, `uint64` steamid).
- Study notes: Verify callers validate returned lengths/offsets before dereferencing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamclient.h`
- Purpose: Root factory/transport interface to create pipes/users and fetch all major Steam interfaces.
- Important symbols/config: `ISteamClient`, `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, many `GetISteam*` accessors, `SetWarningMessageHook`, interface `SteamClient020`.
- Dependencies: `steam_api_common.h`; all interface forward declarations/types; accessor macro `STEAM_DEFINE_INTERFACE_ACCESSOR`.
- Integration role: Central integration hub underneath high-level `SteamAPI_Init`; also supports complex multiplexed/game-server scenarios.
- Risks: Multiple methods explicitly “NOT THREADSAFE”; version-string mismatches can break interface acquisition; contains deprecated/private APIs still visible.
- Study notes: Audit pipe/user lifecycle ordering and shutdown (`BShutdownIfAllPipesClosed`) in hosting code.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamcontroller.h`
- Purpose: Deprecated controller API kept for compatibility; superseded by `ISteamInput`.
- Important symbols/config: `ISteamController`, large `EControllerActionOrigin` enum, limits (`STEAM_CONTROLLER_MAX_*`), interface `SteamController008`.
- Dependencies: `steam_api_common.h`, optional coupling to `isteaminput.h` via macro aliasing of data structs.
- Integration role: Legacy action-set/action-origin input path, glyph/string lookup, haptics, LED, binding panel.
- Risks: Enum growth across Steam client versions (bounds checks required); deprecation implies future SDK removal; duplicated types when `ISTEAMINPUT_H` not present can drift.
- Study notes: Prefer migration map from controller handles/actions to `ISteamInput` equivalents.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamdualsense.h`
- Purpose: Defines DualSense adaptive trigger effect parameter ABI used by Steam Input.
- Important symbols/config: `ScePadTriggerEffectParam` (size asserted to 120), mode enum `ScePadTriggerEffectMode`, trigger masks/index constants.
- Dependencies: C types (`uint8_t`), consumed by forward declaration in `isteaminput.h` (`SetDualSenseTriggerEffect`).
- Integration role: Data contract for per-trigger effect commands (L2/R2) including feedback/weapon/vibration/slope variants.
- Risks: Strict value ranges documented but not enforced in header; ABI size/layout critical; proprietary/confidential origin notice.
- Study notes: Validate mode-specific fields before submission and keep struct packing/toolchain compatibility.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamfriends.h`
- Purpose: Social graph/persona/overlay/rich-presence/clan-chat/profile-item interface.
- Important symbols/config: `ISteamFriends`, enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), interface `SteamFriends017`, many callback structs.
- Dependencies: `steam_api_common.h`, `CSteamID`, `SteamAPICall_t`, chat/overlay-related shared enums and callback packing.
- Integration role: Primary runtime social API for friend iteration, invites, overlay navigation, rich presence, chat, followers, profile cosmetics.
- Risks: Heavy async/event-driven model; pointer-returned strings are transient; friend data visibility depends on relationship/context.
- Study notes: Build a callback matrix (which methods require which callback/call result) to avoid stale UI/state races.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamgamecoordinator.h`
- Purpose: Thin message-queue interface for app-specific Game Coordinator traffic.
- Important symbols/config: `ISteamGameCoordinator`, `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`, `EGCResults`, interface `SteamGameCoordinator001`.
- Dependencies: `steam_api_common.h`, callback IDs `GCMessageAvailable_t`/`GCMessageFailed_t`.
- Integration role: Binary protocol bridge between client and backend coordinator service.
- Risks: Caller-managed framing/serialization; buffer-too-small leaves message queued; not logged-on state handling required.
- Study notes: Confirm message type namespace and retry/backoff policy around `k_EGCResultInvalidMessage`/`GCMessageFailed_t`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamgameserver.h`
- Purpose: Full game-server API for login, server listing metadata, client auth, and server reputation/group functions.
- Important symbols/config: `ISteamGameServer`, login (`LogOn`, `LogOnAnonymous`), server metadata setters, auth session APIs, packet multiplexing APIs, interface `SteamGameServer014`.
- Dependencies: `steam_api_common.h`, many shared enums/types (`CSteamID`, `EResult`, deny/auth results), callback packing and numerous GS callbacks.
- Integration role: Core server-side Steam integration entrypoint (dedicated servers and shared-socket browser/query support).
- Risks: Required pre-login configuration ordering; deprecated auth/connect methods still present; callback-driven auth approval/deny flow must be enforced.
- Study notes: Prefer `BeginAuthSession` path and verify deprecation cleanup in server code.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamgameserverstats.h`
- Purpose: Server-authoritative user stats/achievement read-write interface.
- Important symbols/config: `ISteamGameServerStats`, `RequestUserStats`, `GetUserStat` overloads, `SetUserStat` overloads, `StoreUserStats`, interface `SteamGameServerStats001`.
- Dependencies: `steam_api_common.h`, `CSteamID`, `SteamAPICall_t`, callback structs (`GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`).
- Integration role: Companion to game-server auth/session flow for trusted progression updates.
- Risks: Writes only valid for officially authorized servers/stat schemas; async errors (`k_EResultInvalidParam`) require re-sync iteration.
- Study notes: Ensure caller caches/invalidates per-user stats around `GSStatsUnloaded_t`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamhtmlsurface.h`
- Purpose: Offscreen HTML renderer/input bridge for in-game browser surfaces.
- Important symbols/config: `ISteamHTMLSurface`, lifecycle (`Init`/`Shutdown`/`CreateBrowser`), paint/input APIs, mandatory response callbacks (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`), interface `_005`.
- Dependencies: `steam_api_common.h`, `HHTMLBrowser` handle type, extensive callback macro definitions and packed callback structs.
- Integration role: Embeds browser content into game textures with app-handled navigation/security/dialog policy.
- Risks: Header explicitly states browser may hang if required callback handlers are not implemented; raw BGRA pointer lifetime is only until next callbacks run.
- Study notes: Audit navigation allowlist flow and per-frame paint copy timing to avoid use-after-invalid data.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamhttp.h`
- Purpose: Async HTTP client abstraction with optional streaming, cookies, and timeout/certificate controls.
- Important symbols/config: `ISteamHTTP`, request/cookie handles, `CreateHTTPRequest`, `SendHTTPRequest(AndStreamResponse)`, body/header getters, `SetHTTPRequestRequiresVerifiedCertificate`, interface `_003`.
- Dependencies: `steam_api_common.h`, `steamhttpenums.h`, `SteamAPICall_t`, callback structs for completed/headers/data.
- Integration role: Shared transport utility usable by client and gameserver (`SteamHTTP()` and `SteamGameServerHTTP()` accessors).
- Risks: Manual handle lifecycle (`ReleaseHTTPRequest`, cookie container release) is easy to leak; offline mode changes semantics (cache-only).
- Study notes: Validate streaming offset/size contract in `GetHTTPStreamingResponseBodyData` and timeout diagnostics via `GetHTTPRequestWasTimedOut`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteaminput.h`
- Purpose: Modern Steam Input API for action-based controller integration across many device types.
- Important symbols/config: `ISteamInput`, action set/action handles, huge `EInputActionOrigin`, callbacks (`SteamInputDeviceConnected_t`, config loaded), `SetDualSenseTriggerEffect`, interface `SteamInput006`.
- Dependencies: `steam_api_common.h`; forward-declares `ScePadTriggerEffectParam` (from `isteamdualsense.h`); packed input data structs and callback macros.
- Integration role: Primary replacement for `ISteamController`; supports low-latency polling, callback-driven events, glyph assets, rumble/haptics/LED, remote play session mapping.
- Risks: Initialization mode affects runframe responsibility; enum extension requires robust bounds handling; manifest path correctness is critical (`SetInputActionManifestFilePath`).
- Study notes: Compare legacy call sites and migrate to action-handle caching plus explicit callback enablement.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteaminventory.h`
- Purpose: Steam Inventory query, serialization, item definition metadata, promo/purchase, and property update API.
- Important symbols/config: `ISteamInventory`, `SteamInventoryResult_t` lifecycle, `GetAllItems`, `SerializeResult`/`DeserializeResult`, mutation APIs (`ConsumeItem`, `ExchangeItems`), price APIs, interface `STEAMINVENTORY_INTERFACE_V003`.
- Dependencies: `steam_api_common.h`, item/result/update handle types, `CSteamID`, call results, packed callback structs.
- Integration role: End-to-end inventory state and commerce bridge, including secure result transfer between peers via signed serialized payloads.
- Risks: Result-handle ownership (`DestroyResult`) and async state handling are mandatory; many methods are rate-limited/cached; deprecated methods remain present and should be avoided.
- Study notes: Build strict state machine for pending/ready/expired results and verify anti-cheat use of `CheckResultSteamID` after deserialize.

