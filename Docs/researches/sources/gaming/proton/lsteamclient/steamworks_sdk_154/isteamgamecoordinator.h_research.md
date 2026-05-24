# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamgamecoordinator.h

Source group: `group-018150-ad69bb51d3f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamapplist.h`
- **Purpose:** Restricted Steam interface for enumerating locally installed apps and basic install metadata (name, dir, build ID).
- **Important symbols/config:** `ISteamAppList`, `GetNumInstalledApps`, `GetInstalledApps`, `GetAppInstallDir`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` / `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h` for `AppId_t`, callback macros, packing macros, accessor macro.
- **Integration role:** Usually retrieved through `ISteamClient::GetISteamAppList`; useful for tooling/debug workflows rather than normal game runtime.
- **Risks:** Access is approval-gated; callers must handle `-1` returns for missing name/dir; callback struct packing must match Steam ABI.
- **Study notes:** Track this as a low-level inventory-of-installed-apps API separate from ownership/license APIs in `ISteamApps`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamapps.h`
- **Purpose:** App entitlement/state API for client games (subscription, DLC, install state, launch params, branch/build info, trial/family sharing state).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `BIsDlcInstalled`, `GetInstalledDepots`, `GetAppOwner`, `GetLaunchQueryParam`, `GetLaunchCommandLine`, `BIsTimedTrial`; callback/result structs like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h` types/macros (`AppId_t`, `DepotId_t`, `SteamAPICall_t`, `STEAM_CALL_RESULT`).
- **Integration role:** Core runtime gatekeeper for content unlock decisions and launch-context handling; async operations tied into Steam callback pump.
- **Risks:** Data is dynamic (`GetAppBuildId` may change); ownership and install are distinct; launch params reserve `@` and `_` prefixes; several flows require handling callback series termination (`k_uAppIdInvalid`).
- **Study notes:** Distinguish synchronous checks (ownership/installed) from asynchronous operations (proof keys, file details).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamappticket.h`
- **Purpose:** Minimal private interface to extract verifiable app ownership ticket data.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for base integer/types.
- **Integration role:** DRM/ownership verification component; returns raw signed buffer + offsets for appid/steamid/signature.
- **Risks:** Buffer sizing and offset handling are caller-critical; interface intentionally sparse and version-sensitive.
- **Study notes:** Treat output as binary protocol data, not stable high-level fields beyond documented offset semantics.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamclient.h`
- **Purpose:** Root factory/router for Steam interfaces and pipe/user lifecycle control.
- **Important symbols/config:** `ISteamClient`, `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, many `GetISteam*` accessors, `GetIPCCallCount`, `SetWarningMessageHook`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient020"`.
- **Dependencies:** `steam_api_common.h`; all subsystem interfaces referenced by pointer.
- **Integration role:** Central bootstrap for advanced/multiplexed scenarios; normal apps usually hide this behind `SteamAPI_Init`.
- **Risks:** Several lifecycle functions marked **NOT THREADSAFE**; version string mismatches break interface retrieval; includes deprecated/private hooks that should not be used for new code.
- **Study notes:** Map this as the dependency hub tying user/pipe handles to every subsystem API.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamcontroller.h`
- **Purpose:** Deprecated Steam Controller-era input API maintained for compatibility; superseded by `ISteamInput`.
- **Important symbols/config:** `ISteamController`, `STEAMCONTROLLER_INTERFACE_VERSION "SteamController008"`, extensive `EControllerActionOrigin`, action-set/action-layer APIs, haptics/LED/output functions.
- **Dependencies:** `steam_api_common.h`, conditional coupling to `isteaminput.h` (type aliasing if included).
- **Integration role:** Legacy input abstraction for action-based control mappings and glyph/origin lookup.
- **Risks:** Enum expansion over time can exceed static lookup tables; deprecated status implies migration pressure; mixed compile path (`#ifndef ISTEAMINPUT_H`) can alter type definitions.
- **Study notes:** Use as compatibility surface; prefer `ISteamInput` for new work.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamfriends.h`
- **Purpose:** Social graph + persona + overlay + rich presence + clan/follow/profile-item interfaces.
- **Important symbols/config:** `ISteamFriends`, `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich presence key limits, overlay modes, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends017"`, large callback set (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameLobbyJoinRequested_t`, etc.).
- **Dependencies:** `steam_api_common.h` (`CSteamID`, `SteamAPICall_t`, chat/result enums, callback macros).
- **Integration role:** Main client social integration layer; heavily callback-driven and stateful.
- **Risks:** Many APIs depend on relationship/visibility context; async freshness issues (names/avatars/clan data); pointer-returned strings are transient; message buffer size limits matter.
- **Study notes:** Separate concerns: friend enumeration, overlay actions, rich presence, clan chat, and newer profile-item/follower APIs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamgamecoordinator.h`
- **Purpose:** Queue-based messaging channel between game and Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`, `EGCResults`, callbacks `GCMessageAvailable_t`/`GCMessageFailed_t`, interface `"SteamGameCoordinator001"`.
- **Dependencies:** `steam_api_common.h` for callback IDs/macros and core types.
- **Integration role:** Thin transport endpoint for game-specific GC protocols (payload schema external to this header).
- **Risks:** Caller must manage message framing/type IDs and buffer sizing; queue-head message remains on `BufferTooSmall`.
- **Study notes:** Treat this as transport only; protocol contract lives elsewhere.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamgameserver.h`
- **Purpose:** Dedicated server identity, listing, auth, and master-server integration interface.
- **Important symbols/config:** `ISteamGameServer`, login methods (`LogOn`, `LogOnAnonymous`), server metadata setters, auth session APIs (`GetAuthSessionTicket`, `BeginAuthSession`), packet mux APIs (`HandleIncomingPacket`/`GetNextOutgoingPacket`), interface `"SteamGameServer014"`, many server callbacks.
- **Dependencies:** `steam_api_common.h` for `CSteamID`, auth/result enums, `SteamIPAddress_t`, callback IDs.
- **Integration role:** Server-side counterpart to client auth/state APIs; controls discoverability and enforcement flows.
- **Risks:** Ordering constraints (set key fields before `LogOn`); multiple deprecated APIs still present; async auth and reputation callbacks require robust state handling.
- **Study notes:** Distinguish server advertisement/state APIs from user-auth lifecycle APIs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write path for player stats/achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `RequestUserStats`, overloaded `GetUserStat`/`SetUserStat`, `StoreUserStats`, interface `"SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h` for `CSteamID`, `SteamAPICall_t`, `EResult`, macro wrappers.
- **Integration role:** Lets official game servers mutate permitted user stats and achievements.
- **Risks:** Writes only allowed for authorized server contexts/stat definitions; async result handling required; invalid-param responses indicate server-side constraint rejection and resync need.
- **Study notes:** Keep local cache coherent by reacting to unload/stored/received callbacks.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamhtmlsurface.h`
- **Purpose:** Embedded browser rendered into app-managed texture with input/event bridge.
- **Important symbols/config:** `ISteamHTMLSurface`, browser handle `HHTMLBrowser`, required callbacks around request/dialog flow, `CreateBrowser`, `LoadURL`, input APIs, `SetBackgroundMode`, `SetDPIScalingFactor`, interface `"STEAMHTMLSURFACE_INTERFACE_VERSION_005"`, rich callback family (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.).
- **Dependencies:** `steam_api_common.h` callback macros/types.
- **Integration role:** In-game web UI surface with explicit host-app control over navigation, dialogs, and rendering.
- **Risks:** Header explicitly states mandatory callback responses (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`) or browser may hang; paint buffer lifetime is short (until next callback pump).
- **Study notes:** Model as event-driven browser embed, not DOM API; lifecycle and callback compliance are critical.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with request handles, optional streaming, cookies, and timeout/cert controls.
- **Important symbols/config:** `ISteamHTTP`, `CreateHTTPRequest`, `SendHTTPRequest`/`SendHTTPRequestAndStreamResponse`, response accessors, cookie container APIs, TLS verification toggle, interface `"STEAMHTTP_INTERFACE_VERSION003"`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Generic network utility surface for client and gameserver contexts (both accessors defined).
- **Risks:** Must release request/cookie handles; buffer size contracts are strict; streaming vs non-streaming response APIs are not interchangeable; offline mode behavior can force cache-only semantics.
- **Study notes:** Treat as handle-driven state machine: configure → send → consume callbacks/data → release.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteaminput.h`
- **Purpose:** Modern Steam Input API for action-based multi-device controller support.
- **Important symbols/config:** `ISteamInput`, `STEAMINPUT_INTERFACE_VERSION "SteamInput006"`, action set/layer/action handles, huge `EInputActionOrigin`, glyph APIs (PNG/SVG), motion/haptics/LED, callback enabling and direct action-event callback (`SteamInputActionEvent_t`).
- **Dependencies:** `steam_api_common.h`; callback packing macros; many shared enums/types with legacy controller concepts.
- **Integration role:** Preferred runtime input abstraction replacing `ISteamController`; supports device callbacks and low-latency polling/waiting.
- **Risks:** Origin enum is forward-extended; callers must bounds-check lookup tables; callback-vs-polling mode choices affect latency/threading complexity.
- **Study notes:** Key migration path: legacy controller APIs map conceptually to action handles/origins here with broader device support.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_154/isteaminventory.h`
- **Purpose:** Steam Inventory query, serialization/auth proof, item definition access, modification, promo, pricing, and property updates.
- **Important symbols/config:** `ISteamInventory`, `SteamInventoryResult_t`, `SteamItemDetails_t`, `ESteamItemFlags`, `GetAllItems`, `SerializeResult`/`DeserializeResult`, `ConsumeItem`/`ExchangeItems`, `LoadItemDefinitions`, `RequestPrices`, update-property transaction (`StartUpdateProperties`...), interface `"STEAMINVENTORY_INTERFACE_V003"`, callbacks `SteamInventoryResultReady_t` et al.
- **Dependencies:** `steam_api_common.h` (IDs, `EResult`, callback/call-result macros).
- **Integration role:** Full item-economy integration layer for ownership display, secure peer proof, crafting/promo/purchase flows.
- **Risks:** Result handles must be destroyed; async/error states include `Expired` semantics; modification APIs can be destructive (`ConsumeItem`); some methods are deprecated or publisher-restricted.
- **Study notes:** Separate read model (result handles + properties) from mutation model (async operations + callbacks), and from definition/price metadata model.

