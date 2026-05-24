# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteammasterserverupdater.h

Source group: `group-018114-1eea1eef87d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (mainly tooling/debug workflows).
- **Important symbols/config:** `ISteamAppList`; `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t`, `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h`, `steamtypes.h`; callback packing requires `VALVE_CALLBACK_PACK_SMALL/LARGE`.
- **Integration role:** Accessed via `SteamAppList()` and exposed through `ISteamClient::GetISteamAppList`.
- **Risks:** API is access-restricted by Valve; app install/build info is mutable at runtime; string buffer sizing must be handled correctly (`-1` on missing data).
- **Study notes:** Track callback IDs (`k_iSteamAppListCallbacks + ...`) when mapping event dispatch.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamapps.h`
- **Purpose:** Core app entitlement/install/DLC metadata interface for game clients and game servers.
- **Important symbols/config:** `ISteamApps`; interface version `STEAMAPPS_INTERFACE_VERSION008`; entitlement checks (`BIsSubscribed*`, `BIsDlcInstalled`), install/depot info (`GetInstalledDepots`, `GetAppInstallDir`), launch params (`GetLaunchQueryParam`, `GetLaunchCommandLine`), PoP keys APIs, `GetFileDetails` call result.
- **Dependencies:** `steam_api_common.h`; async callbacks/call-results (`SteamAPICall_t`, `STEAM_CALL_RESULT`); callback structs like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`.
- **Integration role:** Main ownership/content gate checks used during startup, DLC UX, and anti-corruption flows.
- **Risks:** Ownership/branch/build can change server-side; launch param namespaces (`@`, `_`) have reserved semantics; PoP key flow is legacy and callback-driven.
- **Study notes:** Distinguish `SteamApps()` vs `SteamGameServerApps()` paths; treat `GetAppBuildId` as non-stable.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamappticket.h`
- **Purpose:** Minimal private interface to extract ownership-ticket data offsets for DRM/ownership validation.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Low-level ticket buffer/offset retrieval for systems that verify signed ticket payloads.
- **Risks:** Offset-based parsing is version-sensitive; caller must manage buffer sizing and interpret indices correctly.
- **Study notes:** The header explicitly describes implicit field sizes (appid `uint32`, steamid `uint64`) tied to interface versioning.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamclient.h`
- **Purpose:** Root factory/router for obtaining all Steamworks interfaces and managing `HSteamPipe`/`HSteamUser`.
- **Important symbols/config:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient018"`; pipe/user lifecycle (`CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, `ReleaseUser`); many `GetISteam*` accessors.
- **Dependencies:** `steam_api_common.h`; many forward-declared Steam interfaces; accessor macros (`STEAM_DEFINE_INTERFACE_ACCESSOR`).
- **Integration role:** Central glue layer underneath `SteamAPI_Init` for advanced multi-user/multiplexed server scenarios.
- **Risks:** Several lifecycle calls are explicitly **not thread-safe**; version-string mismatch can break interface fetches; deprecated/private APIs coexist.
- **Study notes:** `GetIPCCallCount` is useful for perf profiling IPC-heavy code paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamcontroller.h`
- **Purpose:** Deprecated controller abstraction (superseded by `ISteamInput`) retained for compatibility.
- **Important symbols/config:** `ISteamController`; `STEAMCONTROLLER_INTERFACE_VERSION "SteamController007"`; large origin enums (`EControllerActionOrigin`), action sets/layers, haptics, glyph/string lookup, controller binding revision.
- **Dependencies:** `steam_api_common.h`, `isteaminput.h` (with conditional typedef bridging when included).
- **Integration role:** Legacy input path for titles not migrated to `ISteamInput`.
- **Risks:** Enum growth over time can break fixed lookup tables; mixed legacy/new input handling can create prompt mismatches.
- **Study notes:** Header explicitly warns not to infer controller type from origins; use `GetInputTypeForHandle`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamfriends.h`
- **Purpose:** Social graph/persona/presence/chat/overlay interface.
- **Important symbols/config:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends017"`; rich presence limits (`k_cchMaxRichPresence*`), friend/clan/group APIs, overlay activations, chat interception APIs.
- **Dependencies:** `steam_api_common.h`; many Steam ID/types and callback structs; callback pack pragmas.
- **Integration role:** Drives friends UI, invites, join flows, overlay navigation, avatars, clan chat, follower APIs.
- **Risks:** Heavy async/event model (`PersonaStateChange_t`, joins/invites/chat callbacks) can race with UI state; pointer-returned strings are transient; privacy/restriction flags must be honored.
- **Study notes:** Use change flags (`EPersonaChange`) to diff updates; avatar loading requires callback-based retry (`GetLargeFriendAvatar` may return `-1`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamgamecoordinator.h`
- **Purpose:** Message queue API between client and game-specific Game Coordinator service.
- **Important symbols/config:** `ISteamGameCoordinator`; `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`; `EGCResults`; interface version `SteamGameCoordinator001`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`; callback packing.
- **Integration role:** Transport for custom protobuf/binary app protocols to backend coordinator.
- **Risks:** Queue handling is manual; buffer-too-small leaves message queued; must implement retry/backpressure behavior.
- **Study notes:** Pair `IsMessageAvailable` size probing with safe dynamic buffer allocation before `RetrieveMessage`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamgameserver.h`
- **Purpose:** Full game-server identity, login, auth, server browser metadata, and heartbeat interface.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; login (`LogOn`, `LogOnAnonymous`), auth (`SendUserConnectAndAuthenticate`, auth session APIs), metadata setters (`SetGameTags`, `SetGameData`), socket-share packet APIs, heartbeat controls.
- **Dependencies:** `steam_api_common.h`; many shared Steam types/enums; callback structs (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Integration role:** Core dedicated/listed server integration path (master server, VAC posture, player auth/license checks).
- **Risks:** Old and new auth systems must not be mixed; login/state ordering is strict; incorrect heartbeat/metadata can break discoverability.
- **Study notes:** `GetPublicIP` and socket-share (`HandleIncomingPacket`/`GetNextOutgoingPacket`) matter for NAT/firewall deployments.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamgameserverstats.h`
- **Purpose:** Server-authoritative user stats/achievement read-write APIs.
- **Important symbols/config:** `ISteamGameServerStats`; `RequestUserStats`, `GetUserStat`, `SetUserStat`, `StoreUserStats`; interface version `SteamGameServerStats001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`; call-result macro usage.
- **Integration role:** Lets official servers update player progression in trusted flows.
- **Risks:** Writes only succeed for permitted stats and authorized server IP ranges; invalid-param store responses require resync logic.
- **Study notes:** Stats cache invalidates (`GSStatsUnloaded_t`); callers should re-request before reading stale handles.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser rendered to texture with full input/callback plumbing.
- **Important symbols/config:** `ISteamHTMLSurface`; interface `STEAMHTMLSURFACE_INTERFACE_VERSION_005`; browser handle `HHTMLBrowser`; lifecycle (`CreateBrowser`, `RemoveBrowser`), navigation/input APIs, mandatory response APIs (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`), large callback set for paint/nav/dialog/tooltips.
- **Dependencies:** `steam_api_common.h`; callback macros and packing.
- **Integration role:** In-game web UI/overlay-like surfaces with app-managed rendering and event handling.
- **Risks:** Header explicitly states required callbacks must be handled or browser may appear hung; paint buffer lifetime is short (until next callback pump); popup handling is limited.
- **Study notes:** Track `unPageSerial` from `HTML_NeedsPaint_t` to drop stale draws during navigation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with optional streaming and cookie containers.
- **Important symbols/config:** `ISteamHTTP`; interface `STEAMHTTP_INTERFACE_VERSION003`; request/cookie handles (`HTTPRequestHandle`, `HTTPCookieContainerHandle`); send modes (`SendHTTPRequest`, `SendHTTPRequestAndStreamResponse`); TLS verification toggle; timeout APIs.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Integration role:** In-client network requests without external HTTP stack dependency.
- **Risks:** Must release request/cookie handles to avoid leaks; streaming/non-streaming body retrieval APIs are not interchangeable; disabling cert verification is security-sensitive.
- **Study notes:** Offline Steam mode alters behavior (`only-if-cached` semantics); use context values for robust callback correlation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteaminput.h`
- **Purpose:** Modern Steam Input API for device-agnostic actions, glyphs, motion, rumble/haptics.
- **Important symbols/config:** `ISteamInput`; `STEAMINPUT_INTERFACE_VERSION "SteamInput001"`; handles (`InputHandle_t`, action handles), action sets/layers, origin enums (`EInputActionOrigin`), utility mapping APIs.
- **Dependencies:** `steam_api_common.h`; packed action/motion structs.
- **Integration role:** Primary controller integration surface replacing `ISteamController`.
- **Risks:** Origin enums are extensible and sparse; lookup tables must bounds-check; RunFrame/callback cadence affects latency and visibility of connected devices.
- **Study notes:** Query action handles at startup for performance; use translation APIs to keep prompts future-proof across new device classes.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteaminventory.h`
- **Purpose:** Inventory service API for querying items, secure serialization, promo grants, crafting/consumption, pricing, and property updates.
- **Important symbols/config:** `ISteamInventory`; interface `STEAMINVENTORY_INTERFACE_V003`; core IDs (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`), result lifecycle (`GetResultStatus`, `DestroyResult`), serialization (`SerializeResult`/`DeserializeResult`), mutations (`ConsumeItem`, `ExchangeItems`, `TransferItemQuantity`), pricing/purchase callbacks.
- **Dependencies:** `steam_api_common.h`; many callback structs and call-result annotations.
- **Integration role:** Backend-authoritative item economy surface used by gameplay, cosmetics, drops, and store UX.
- **Risks:** Async handle management is easy to misuse; expired deserialized results are valid-but-stale; destructive calls (`ConsumeItem`) are irreversible; promo/dev-only APIs have account restrictions.
- **Study notes:** Validate ownership with `CheckResultSteamID` when consuming remote serialized proofs; always `DestroyResult` after use.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed shim header.
- **Important symbols/config:** Hard `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Prevents compilation if legacy include path is still referenced.
- **Risks:** Any transitive include of this file is an immediate build break.
- **Study notes:** Replace legacy master-server updater usage with supported `ISteamGameServer` APIs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteammatchmaking.h`
- **Purpose:** Lobby matchmaking, server browser query interfaces, game search, and parties/beacons APIs.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), `ISteamGameSearch`, `ISteamParties`; lobby filters/types/comparisons; callback-rich structs (`Lobby*`, search callbacks, beacon callbacks).
- **Dependencies:** `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`; callback packing.
- **Integration role:** High-level multiplayer session discovery and party/lobby coordination layer.
- **Risks:** Many async operations and ownership constraints (lobby owner-only operations); callback interfaces for server list querying can crash if object lifetime/cancel flow is wrong.
- **Study notes:** Request filters are per-call and cleared each `RequestLobbyList`; always cancel server queries before destroying callback handlers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_145/isteammusic.h`
- **Purpose:** Control Steam client music playback and volume.
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; interface `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `steam_api_common.h`; callback packing macros.
- **Integration role:** Optional UX integration for in-Steam music controls from game context.
- **Risks:** Feature availability is client-dependent (`BIsEnabled`/`BIsPlaying` checks required); minimal state model may not cover richer media expectations.
- **Study notes:** Volume range is normalized `0.0..1.0`; prefer callback-driven UI updates over polling.

