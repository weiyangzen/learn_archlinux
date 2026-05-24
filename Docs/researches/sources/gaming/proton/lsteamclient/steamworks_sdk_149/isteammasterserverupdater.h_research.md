# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteammasterserverupdater.h

Source group: `group-018130-8fadcb57d7e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (primarily tooling/debug workflows).
- **Important symbols/config:** `ISteamAppList`, `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` / `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h`, `steamtypes.h`, callback packing macros (`VALVE_CALLBACK_PACK_*`).
- **Integration role:** Optional interface retrieved via `SteamAppList()` / `ISteamClient::GetISteamAppList`; bridges local client install metadata into higher-level tooling.
- **Risks:** Access is permission-gated by Valve; string buffer sizing and `-1` sentinel handling are easy footguns; build ID is explicitly volatile.
- **Study notes:** Track where callback IDs (`k_iSteamAppListCallbacks + n`) are consumed and ensure pack alignment is consistent across all callback structs.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamapps.h`
- **Purpose:** Main app entitlement/runtime metadata surface (ownership, DLC, install state, launch params, proof-of-purchase keys, build/trial state).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `k_cubAppProofOfPurchaseKeyMax`, `GetLaunchQueryParam`, `GetLaunchCommandLine`, `BIsTimedTrial`, `GetFileDetails` (`STEAM_CALL_RESULT`).
- **Dependencies:** `steam_api_common.h`; shared Steam scalar types (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`) from common headers.
- **Integration role:** Core user/game-server accessor pair (`SteamApps()`, `SteamGameServerApps()`), heavily used for license/DLC gating and launch-context parsing.
- **Risks:** Mix of sync + async callback flows (key requests/file details) can cause ordering bugs; comments mark reserved query-param namespaces (`@`, `_`); many APIs are policy-sensitive (family sharing, free weekend).
- **Study notes:** Map all callback structs to their initiating calls and audit consumer code for robust fallback when APIs return false/empty despite valid runtime.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamappticket.h`
- **Purpose:** Private versioned interface to extract verifiable ownership ticket payload/offset metadata.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Security/DRM-adjacent helper for components validating ownership with signed ticket buffers.
- **Risks:** API returns raw blob + offsets, so callers must avoid trust mistakes, bounds bugs, and incorrect type-width assumptions.
- **Study notes:** Verify downstream code treats returned offsets/signature length as untrusted input and validates buffer boundaries before parsing.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamclient.h`
- **Purpose:** Low-level factory/router for Steam interfaces, users, and pipes; backbone beneath high-level `SteamAPI_Init` flows.
- **Important symbols/config:** `ISteamClient`, `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, large `GetISteam*` family, `SetWarningMessageHook`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient020"`.
- **Dependencies:** `steam_api_common.h`; many forward-declared Steam interfaces resolved by version-string dispatch.
- **Integration role:** Central integration pivot used by both user and gameserver accessors; manages lifecycle and interface version negotiation.
- **Risks:** Multiple methods explicitly **NOT THREADSAFE**; pipe/user lifecycle misuse can corrupt state; version-string mismatches can silently break interface retrieval.
- **Study notes:** Audit call sites for strict create/connect/release ordering and verify all requested interface version constants match this SDK snapshot.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamcontroller.h`
- **Purpose:** Legacy Steam Controller API (deprecated in favor of `ISteamInput`) kept for compatibility.
- **Important symbols/config:** max constants (`STEAM_CONTROLLER_MAX_*`), `EControllerActionOrigin` (large extensible enum), handle typedefs, `ISteamController`, `STEAMCONTROLLER_INTERFACE_VERSION "SteamController007"`.
- **Dependencies:** `steam_api_common.h`, optional aliasing to `isteaminput.h` types if included first.
- **Integration role:** Back-compat layer for old action-set/action-origin integrations and controller glyph/localization paths.
- **Risks:** Enum growth requires bounds-safe lookup tables; deprecated surface increases long-term migration risk; requires `RunFrame` cadence for fresh state.
- **Study notes:** Identify whether codebase still uses `ISteamController`; if yes, plan migration to `ISteamInput` while preserving action mappings and glyph prompts.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamfriends.h`
- **Purpose:** Social graph, persona, clan/group, rich presence, chat, invite, and overlay control interface.
- **Important symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends017"`, enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), rich presence size caps, overlay modes.
- **Dependencies:** `steam_api_common.h`; shared Steam IDs/types and chat enums from common headers.
- **Integration role:** High-traffic runtime layer for friend state UI, invites/lobby join UX, overlay web/chat flows, and presence-based matchmaking.
- **Risks:** Many APIs are async/event-driven; persona/avatar data may be unavailable initially; returned `const char*` lifetimes are non-owning; chat/overlay features vary with user restrictions.
- **Study notes:** Trace callback handling (`PersonaStateChange_t`, `GameLobbyJoinRequested_t`, `GameRichPresenceJoinRequested_t`, etc.) and confirm debouncing/state reconciliation logic.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamgamecoordinator.h`
- **Purpose:** Thin message-queue interface to app-specific Game Coordinator backend.
- **Important symbols/config:** `EGCResults`, `ISteamGameCoordinator::{SendMessage,IsMessageAvailable,RetrieveMessage}`, `SteamGameCoordinator001`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`, callback pack macros.
- **Integration role:** Transport bridge for protobuf/custom binary GC protocols (common in Valve multiplayer ecosystems).
- **Risks:** Caller-managed buffers/size reporting can cause truncation loops; failed sends are only signaled asynchronously; message type namespace discipline is external.
- **Study notes:** Inspect consumers for proper retry/backoff and for handling `k_EGCResultBufferTooSmall` without dropping queue head.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamgameserver.h`
- **Purpose:** Full server-side Steam integration: login/auth, server browser metadata, heartbeats, user auth/licensing, and reputation/compatibility.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer013"`, server flags (`k_unServerFlag*`), `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, many auth/heartbeat methods.
- **Dependencies:** `steam_api_common.h`; wide shared type usage (`CSteamID`, `EResult`, `SteamIPAddress_t`, auth enums).
- **Integration role:** Primary contract for dedicated/listed servers and anti-abuse/account-auth flows.
- **Risks:** Old vs new auth APIs are explicitly non-mixable; server property timing constraints (must set before `LogOn` for basics); packet-sharing mode requires strict per-frame IO sequence.
- **Study notes:** Validate server startup sequence and callback coverage (`GSClientApprove_t`, `GSClientDeny_t`, `GSPolicyResponse_t`, etc.) against actual daemon lifecycle.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamgameserverstats.h`
- **Purpose:** Game-server authority path for reading/updating user stats/achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `RequestUserStats`, overloaded `GetUserStat`/`SetUserStat`, `StoreUserStats`, `SteamGameServerStats001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Supplements `ISteamGameServer` with per-player progression updates from trusted servers.
- **Risks:** Updates only valid for officially configured server IP ranges and allowed stat definitions; async result failures require reconciliation.
- **Study notes:** Ensure stat writes are followed by `StoreUserStats` and error path for `k_EResultInvalidParam` re-pulls canonical values.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML renderer to texture with input injection and callback-driven navigation/dialog control.
- **Important symbols/config:** `ISteamHTMLSurface`, `HHTMLBrowser`, `INVALID_HTMLBROWSER`, `STEAMHTMLSURFACE_INTERFACE_VERSION_005`, extensive `HTML_*` callbacks.
- **Dependencies:** `steam_api_common.h`, callback pack macros.
- **Integration role:** In-game browser/overlay-like UI rendering path where app owns presentation and event loop.
- **Risks:** API requires mandatory callback responses (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); missing handlers can deadlock navigation; raw BGRA pointer validity is frame-limited.
- **Study notes:** Confirm render loop consumes `HTML_NeedsPaint_t` correctly and invalidates stale pages using `unPageSerial`.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteamhttp.h`
- **Purpose:** Async HTTP client wrapper with request handles, streaming responses, cookie containers, and timeout/TLS controls.
- **Important symbols/config:** `ISteamHTTP`, handle types (`HTTPRequestHandle`, `HTTPCookieContainerHandle`), `STEAMHTTP_INTERFACE_VERSION003`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** General outbound web transport for game/client/services without embedding separate HTTP stack.
- **Risks:** Strict pre-send mutability rules; handle lifecycle leaks if `ReleaseHTTPRequest`/`ReleaseCookieContainer` omitted; optional cert verification toggle is security-sensitive.
- **Study notes:** Audit callers for consistent timeout policy (`network activity` vs `absolute`) and for safe streaming offset/size handling.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteaminput.h`
- **Purpose:** Modern Steam Input API for cross-device action abstraction (preferred over `ISteamController`).
- **Important symbols/config:** `ISteamInput`, max constants (`STEAM_INPUT_MAX_*`), `EInputActionOrigin` (extensible), `EInputSourceMode`, `ESteamInputType`, handle typedefs, `STEAMINPUT_INTERFACE_VERSION "SteamInput001"`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Unified controller action/glyph/motion/haptics layer supporting diverse physical devices and remapping.
- **Risks:** Origin enum extension can break hardcoded tables; polling correctness depends on `RunFrame`; action handles should be cached to avoid repeated lookups.
- **Study notes:** Compare existing action schema names to calls to `Get*ActionHandle` and verify dead-action handling (`bActive`) is respected in gameplay code.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteaminventory.h`
- **Purpose:** Full Steam Inventory API: query, serialization/authentication, item definition metadata, grants/consumption/exchange, prices, and property updates.
- **Important symbols/config:** `ISteamInventory`, result/update handles (`SteamInventoryResult_t`, `SteamInventoryUpdateHandle_t`), `SteamItemDetails_t`, `ESteamItemFlags`, interface `STEAMINVENTORY_INTERFACE_V003`, multiple inventory callbacks.
- **Dependencies:** `steam_api_common.h`; heavy use of `EResult`, `CSteamID`, and async call-result macros.
- **Integration role:** Economy backbone for item ownership proofs, drops, crafting, promo grants, and purchase flows.
- **Risks:** Asynchronous handle lifecycle complexity (`DestroyResult` required); deserialize can return `k_EResultExpired` soft-fail; destructive operations (`ConsumeItem`, `ExchangeItems`) need strong UX and server trust model.
- **Study notes:** Verify all result handles are destroyed, and that ownership proof paths check `CheckResultSteamID` before trusting remote-serialized inventory data.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed placeholder.
- **Important symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Guardrail preventing accidental inclusion of obsolete API.
- **Risks:** Any transitive include of this file will hard-fail compilation.
- **Study notes:** If build touches this header, update includes to `ISteamGameServer` heartbeat/query mechanisms.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteammatchmaking.h`
- **Purpose:** Large matchmaking umbrella: favorites/history, lobbies, server browser queries, game search queueing, and party beacons.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), `ISteamGameSearch` (`SteamMatchGameSearch001`), `ISteamParties` (`SteamParties002`), key enums (`ELobbyType`, `ELobbyDistanceFilter`, `EChatMemberStateChange`) and many callbacks.
- **Dependencies:** `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** Core discovery/session-assembly layer across peer lobbies, dedicated server listings, and party reservation flows.
- **Risks:** Very callback-heavy; request handles/queries must be canceled before callback object destruction to avoid crashes; lobby metadata and ownership edge cases require careful state handling.
- **Study notes:** Map each async request to its completion callback and confirm object lifetime discipline for `ISteamMatchmakingServerListResponse` / ping/player/rules response interfaces.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_149/isteammusic.h`
- **Purpose:** Control Steam client music playback from game context.
- **Important symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `steam_api_common.h`, callback packing macros.
- **Integration role:** Niche utility interface for in-game music transport controls and volume sync.
- **Risks:** Feature availability depends on client capability (`BIsEnabled`); interaction conflicts possible with in-game audio UX if not gated.
- **Study notes:** Check whether project actually consumes this API; many modern titles ignore it in favor of internal audio systems.

