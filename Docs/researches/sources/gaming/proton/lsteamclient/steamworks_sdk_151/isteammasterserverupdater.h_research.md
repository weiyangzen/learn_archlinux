# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteammasterserverupdater.h

Source group: `group-018138-b3e38ee8d05d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamapplist.h`
- **Purpose:** Restricted client-side interface to enumerate locally installed Steam apps for tooling/debug workflows.
- **Important symbols/config:** `ISteamAppList`; methods `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`; interface string `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t`, `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h`, `steamtypes.h`, `AppId_t`, callback packing macros (`VALVE_CALLBACK_PACK_*`), accessor macro `STEAM_DEFINE_USER_INTERFACE_ACCESSOR`.
- **Integration role:** Retrieved via `SteamAppList()` (or through `ISteamClient::GetISteamAppList`) and used to keep app lists in sync through install/uninstall callbacks.
- **Risks:** Access is explicitly gated to approved apps; name/dir lookups return `-1`; build IDs are mutable due to backend updates; callback packing mismatch would break ABI.
- **Study notes:** Treat this as a niche interface, not a general ownership/auth source; compare with `ISteamApps` for entitlement-focused checks.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamapps.h`
- **Purpose:** Main app entitlement/install/language/DLC metadata interface for client and game server contexts.
- **Important symbols/config:** `ISteamApps`; interface `STEAMAPPS_INTERFACE_VERSION008`; key calls like `BIsSubscribed*`, `BIsDlcInstalled`, `GetDLCCount`, `GetInstalledDepots`, `GetLaunchQueryParam`, `GetLaunchCommandLine`, `GetAppBuildId`, `BIsTimedTrial`; constants like `k_cubAppProofOfPurchaseKeyMax`.
- **Dependencies:** `steam_api_common.h`; types `AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`; callback/call-result structs (`DlcInstalled_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`, etc).
- **Integration role:** Core runtime checks for license state, DLC visibility/install, launch parameters, and branch/build identity; accessible via both `SteamApps()` and `SteamGameServerApps()`.
- **Risks:** Many states are asynchronous and callback-driven; launch parameter namespace has reserved prefixes (`@`, `_`); proof-of-purchase key flow is legacy and operationally sensitive; comments include minor typos (“weekened”, “asociated”) that can mislead when grepping.
- **Study notes:** Distinguish install presence (`BIsAppInstalled`) from ownership; wire callbacks early if using URL relaunch or key retrieval paths.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamappticket.h`
- **Purpose:** Minimal/private interface for extracting ownership ticket data used by DRM/ownership validation paths.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; interface `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`; raw buffer/index conventions (`piAppId`, `piSteamId`, `piSignature`, `pcbSignature`).
- **Integration role:** Supplies structured offsets into signed ticket blob rather than high-level entitlement APIs.
- **Risks:** Low-level parsing contract is version-sensitive; caller must manage buffer sizing and index interpretation correctly; misuse can create brittle auth code.
- **Study notes:** Prefer higher-level APIs unless ticket introspection is explicitly required by anti-tamper or cross-process verification logic.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamclient.h`
- **Purpose:** Root low-level factory/router for Steam interface acquisition, pipe/user lifecycle, and cross-interface access.
- **Important symbols/config:** `ISteamClient`; pipe/user primitives (`CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, `ReleaseUser`); many `GetISteam*` accessors; interface string `SteamClient020`.
- **Dependencies:** `steam_api_common.h`; many forward-declared interface types; accessor macro `STEAM_DEFINE_INTERFACE_ACCESSOR`; private/deprecated macros (`STEAM_PRIVATE_API`).
- **Integration role:** Underpins complex setups (multiplexed servers, manual version routing), while typical apps rely on `SteamAPI_Init` wrappers.
- **Risks:** Multiple methods marked **NOT THREADSAFE** around pipe/user creation/release; wrong version string yields null/incompatible interface pointers; deprecated endpoints still present and easy to misuse.
- **Study notes:** This is ABI glue and lifecycle control; safest pattern is centralized interface acquisition + strict thread ownership for init/shutdown paths.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamcontroller.h`
- **Purpose:** Deprecated controller API preserved for compatibility; superseded by `ISteamInput`.
- **Important symbols/config:** `ISteamController`; interface `SteamController008`; limits (`STEAM_CONTROLLER_MAX_*`), handle types, massive `EControllerActionOrigin` enum (incl. PS5 additions), haptics/LED/action-set APIs.
- **Dependencies:** `steam_api_common.h`, `isteaminput.h` (conditional type aliasing when included), packing pragmas for action data structs.
- **Integration role:** Legacy input integration path for titles not migrated to Steam Input; maps action sets to glyph/origin queries and output effects.
- **Risks:** Enum extension is ongoing; lookup tables must bounds-check; compatibility bridge with `isteaminput.h` creates conditional typedef behavior; API removal warning in header signals future maintenance risk.
- **Study notes:** When auditing modern code, treat this as migration debt surface; compare one-to-one with `ISteamInput` equivalents.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamfriends.h`
- **Purpose:** Social graph, persona, overlay, chat, rich presence, clan/group, and friend messaging interface.
- **Important symbols/config:** `ISteamFriends`; interface `SteamFriends017`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; limits like `k_cchPersonaNameMax`, rich presence key/value caps.
- **Dependencies:** `steam_api_common.h`; types `CSteamID`, `SteamAPICall_t`, chat enums, callback packing macros; large callback set (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameRichPresenceJoinRequested_t`, etc).
- **Integration role:** Primary UX integration point for friend state, invites, overlay navigation, rich join flows, clan chat, and unread message indicators.
- **Risks:** Heavy async behavior and visibility constraints (many calls only valid when relationship/source context exists); returned string pointers are non-owning and unstable; overlay protocol registration has mode prerequisites.
- **Study notes:** Separate synchronous cache reads from network-backed call results; audit callback handling coverage before relying on live social features.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamgamecoordinator.h`
- **Purpose:** Thin message queue interface for app-specific Game Coordinator (GC) protocol traffic.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; methods `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`; interface `SteamGameCoordinator001`.
- **Dependencies:** `steam_api_common.h`, callback IDs (`k_iSteamGameCoordinatorCallbacks`), packing pragmas.
- **Integration role:** Transport bridge between client/game and backend GC service using app-defined message IDs/payloads.
- **Risks:** Buffer management is caller-owned (`k_EGCResultBufferTooSmall` keeps message queued); no schema safety; login state dependency (`k_EGCResultNotLoggedOn`) can silently stall protocol flows.
- **Study notes:** Build robust polling + callback wakeup loop and explicit message framing/versioning at the application layer.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamgameserver.h`
- **Purpose:** Full dedicated/listen server interface for login, server metadata, player auth, heartbeat, and server reputation/compatibility features.
- **Important symbols/config:** `ISteamGameServer`; interface `SteamGameServer013`; lifecycle (`InitGameServer`, `LogOn*`, `LogOff`), server state setters, auth APIs (`SendUserConnectAndAuthenticate`, `BeginAuthSession`), packet share mode APIs, heartbeat controls.
- **Dependencies:** `steam_api_common.h`; many Steam types (`CSteamID`, `HAuthTicket`, `SteamIPAddress_t`, `EResult`, etc); numerous callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, ...).
- **Integration role:** Central server-side Steam identity/presence endpoint plus discovery advertisement to master server.
- **Risks:** Header warns not to mix old and new auth systems; ordering constraints (many properties must be set before `LogOn`); async callbacks determine final auth outcome even when initial checks pass.
- **Study notes:** Model it as a state machine with strict sequencing and callback-driven transitions; pay attention to NAT/GameSocketShare packet pump contract.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write path for player stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`; interface `SteamGameServerStats001`; calls `RequestUserStats`, `GetUserStat` overloads, `SetUserStat` overloads, `StoreUserStats`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`; `CSteamID`, `SteamAPICall_t`, `EResult`, call-result macro usage.
- **Integration role:** Lets approved official servers mutate player progression data and keep synced copies for connected users.
- **Risks:** Permissions are restricted to whitelisted official servers/IP ranges; callback result `k_EResultInvalidParam` requires server to re-read corrected values; stale cached stats for non-active users unless refreshed.
- **Study notes:** Handle this as transactional writeback with post-store reconciliation, not blind set-and-forget.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML rendering/input interface (HTML-in-texture) with extensive callback contract.
- **Important symbols/config:** `ISteamHTMLSurface`; browser handle `HHTMLBrowser`; interface `STEAMHTMLSURFACE_INTERFACE_VERSION_005`; must-respond callbacks for navigation/dialog/file chooser (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- **Dependencies:** `steam_api_common.h`; callback macros; large callback family (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, `HTML_NewWindow_t`, etc); input enums and key modifiers.
- **Integration role:** Embedded web UI, overlay-like browser surfaces, custom rendering pipelines using BGRA damage rect updates.
- **Risks:** Header explicitly says missing mandatory callback handlers can cause apparent hangs; paint buffer lifetime is only until next `SteamAPI_RunCallbacks`; popup/new-window behavior is limited and nonstandard.
- **Study notes:** Treat callback handling as required control-flow, not optional events; design render loop around incremental damage updates and strict buffer lifetime.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with request handles, streaming, cookies, and timeout/cert controls.
- **Important symbols/config:** `ISteamHTTP`; handles `HTTPRequestHandle`, `HTTPCookieContainerHandle`; interface `STEAMHTTP_INTERFACE_VERSION003`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`, `EHTTPMethod`, `EHTTPStatusCode`, `SteamAPICall_t`.
- **Integration role:** In-process network utility for games/tools needing web API access without external HTTP stack.
- **Risks:** Must explicitly `ReleaseHTTPRequest`/cookie containers to avoid leaks; some methods invalid after send; offline mode alters behavior via cache-only semantics; optional cert verification disable is security-sensitive.
- **Study notes:** Build a strict request lifecycle helper that tracks handle ownership, callback correlation (`context value`), and streamed vs non-streamed body paths.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteaminput.h`
- **Purpose:** Modern Steam Input API for action-based, device-agnostic input and output across controller ecosystems.
- **Important symbols/config:** `ISteamInput`; interface `SteamInput002`; handle types (`InputHandle_t`, action handles), data structs, enums `EInputSourceMode`, `EInputActionOrigin`, `ESteamInputType`; limits (`STEAM_INPUT_MAX_*`).
- **Dependencies:** `steam_api_common.h`; callback macros in annotations; closely related to deprecated `ISteamController`.
- **Integration role:** Canonical path for controller abstraction, glyph/origin localization, motion data, haptics, LED control, and Remote Play session mapping.
- **Risks:** Origin enum is intentionally extensible; code using fixed-size lookup tables must bounds-check; requires `RunFrame`/callbacks synchronization before reads; action-handle caching expected for performance.
- **Study notes:** Audit integration around action-set architecture and origin translation rather than raw device codes; this is the strategic replacement target for controller code.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteaminventory.h`
- **Purpose:** Inventory service API for querying, serializing, mutating, pricing, and property-updating Steam items.
- **Important symbols/config:** `ISteamInventory`; interface `STEAMINVENTORY_INTERFACE_V003`; core types `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `SteamInventoryUpdateHandle_t`; major async callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, price/purchase callbacks.
- **Dependencies:** `steam_api_common.h`; many call-result macros; `EResult`, `CSteamID`; callback pack macros.
- **Integration role:** End-to-end item economy surface including proof serialization (`SerializeResult`/`DeserializeResult`), crafting/exchange, promo grants, price lookup, and client-authorized purchases.
- **Risks:** Heavy async handle lifecycle; `DestroyResult` required; deserialized results can be `k_EResultExpired` (not hard-fail); destructive operations (`ConsumeItem`) irreversible; some APIs deprecated/unsupported.
- **Study notes:** Build wrappers for result-handle ownership and status checks; interesting header hygiene issue: final `#endif` comment says `ISTEAMCONTROLLER_H` instead of `ISTEAMINVENTORY_H` (comment-only but signals copy/paste debt).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_151/isteammasterserverupdater.h`
- **Purpose:** Explicitly retired placeholder.
- **Important symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None usable; inclusion intentionally fails compilation.
- **Integration role:** Guardrail to force migration away from legacy master-server-updater include path.
- **Risks:** Any direct include is a hard build break.
- **Study notes:** Search-and-remove references; replacement behavior now lives via current game server APIs (`ISteamGameServer` heartbeat/advertisement paths).

