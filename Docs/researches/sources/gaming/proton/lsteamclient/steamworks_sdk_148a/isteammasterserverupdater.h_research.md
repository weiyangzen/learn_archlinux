# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteammasterserverupdater.h

Source group: `group-018126-88133b3b7ad6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamapplist.h`
- Purpose: Restricted API for enumerating locally installed Steam apps, names, install dirs, and per-app build IDs.
- Important symbols/configuration: `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t`, pack-mode dependency on `VALVE_CALLBACK_PACK_*`.
- Dependencies: `steam_api_common.h`, `steamtypes.h`, accessor macro `STEAM_DEFINE_USER_INTERFACE_ACCESSOR`.
- Integration role: Optional side interface exposed via `ISteamClient::GetISteamAppList`; useful for tooling/debug UX that needs installed app discovery.
- Risks: Access is explicitly approval-gated; app name/install-dir APIs are buffer-based and return `-1` on miss; build IDs are mutable backend data.
- Study notes: Treat callbacks as install-state invalidation signals and refresh cached app lists on receipt.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamapps.h`
- Purpose: Core app entitlement/runtime metadata interface (subscription, DLC, launch params, install info, ownership, beta branch, file details).
- Important symbols/configuration: `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `k_cubAppProofOfPurchaseKeyMax`, callbacks/results like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `NewUrlLaunchParameters_t`.
- Dependencies: `steam_api_common.h` plus common Steam types (`AppId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`).
- Integration role: Game/client entitlement checks and launch-context handling; also mirrored accessor for game server side (`SteamGameServerApps`).
- Risks: Frequent async behavior via callbacks/call-results; launch params include reserved prefixes (`@`, `_`); install/ownership states can differ (`installed` vs `owned`).
- Study notes: Separate synchronous checks (`BIsDlcInstalled`) from callback-driven flows (`RequestAllProofOfPurchaseKeys`, `GetFileDetails`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamappticket.h`
- Purpose: Private/versioned interface for extracting ownership-ticket buffer metadata (appid/steamid/signature offsets).
- Important symbols/configuration: `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- Dependencies: `steamtypes.h`.
- Integration role: DRM/ownership verification helper path where signed ticket payload is needed.
- Risks: Raw buffer + offset contract is low-level and version-sensitive; caller must manage buffer length and interpret offsets correctly.
- Study notes: Treat as binary protocol surface; validate lengths before offset dereference.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamclient.h`
- Purpose: Root low-level interface broker for creating pipes/users and fetching all major Steam interfaces.
- Important symbols/configuration: `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient020"`, thread-safety warnings on pipe/user lifecycle methods, many `GetISteam*` factories.
- Dependencies: `steam_api_common.h` and all interface version strings passed as `pchVersion`.
- Integration role: Central entry point beneath higher-level `SteamAPI_Init`; critical for custom multiplexed or advanced embedding scenarios.
- Risks: Explicit NOT THREADSAFE notes on lifecycle methods; interface-version mismatches can break retrieval; includes deprecated/private methods.
- Study notes: Map which subsystems are user-bound vs pipe-bound; track destruction order (`ReleaseUser`, `BReleaseSteamPipe`, optional shutdown).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamcontroller.h`
- Purpose: Deprecated controller API shim (pre-`ISteamInput`) still maintained for compatibility.
- Important symbols/configuration: `ISteamController`, `STEAMCONTROLLER_INTERFACE_VERSION "SteamController007"`, large `EControllerActionOrigin` enum, handle typedefs and max constants.
- Dependencies: `steam_api_common.h`, `isteaminput.h` (conditional type aliasing to input structs when available).
- Integration role: Legacy action-set/action-origin input pipeline and haptics/LED/output control for older integrations.
- Risks: Deprecated surface may lag feature growth; action-origin enums are explicitly non-stable for lookup-table assumptions; must call `RunFrame` for fresh state.
- Study notes: Prefer `ISteamInput` for new code; if maintaining legacy code, harden bounds checks on origin enum values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamfriends.h`
- Purpose: Social graph/persona/overlay/rich-presence/chat/clan interface.
- Important symbols/configuration: `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends017"`, enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), many callbacks.
- Dependencies: `steam_api_common.h`; callback pack macros required.
- Integration role: Friend presence, invites, overlay navigation, clan chat integration, avatar loading, follower APIs.
- Risks: Many returned `const char*` values are transient; much data is async and may be unavailable until callbacks; multiple permission/visibility constraints apply.
- Study notes: Build around callback-driven cache updates (`PersonaStateChange_t`, `FriendRichPresenceUpdate_t`, avatar callbacks) rather than assuming immediate consistency.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamgamecoordinator.h`
- Purpose: Message queue interface between game client and game coordinator service.
- Important symbols/configuration: `ISteamGameCoordinator`, `EGCResults`, `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`, callbacks `GCMessageAvailable_t` / `GCMessageFailed_t`.
- Dependencies: `steam_api_common.h`.
- Integration role: Transport for app-specific protobuf/binary GC protocols (common in Valve-networked titles).
- Risks: Buffer sizing and queue-head retention behavior on `k_EGCResultBufferTooSmall`; not logged-on path; message type correctness is caller-owned.
- Study notes: Poll/consume loop should handle partial capacity and backpressure cleanly.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamgameserver.h`
- Purpose: Game server-side Steam integration: login, server advertisement, user auth, ticket/session handling, heartbeats.
- Important symbols/configuration: `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer013"`, server flags (`k_unServerFlag*`), auth/session APIs, many server callbacks.
- Dependencies: `steam_api_common.h`.
- Integration role: Dedicated/listed server lifecycle and trust pipeline (VAC/security state, ownership checks, master-server visibility).
- Risks: Explicit “do not mix old/new auth APIs”; property timing constraints (some fields must be set before `LogOn`); heartbeat/socket-share misuse can break discoverability.
- Study notes: Separate bootstrap config phase from mutable runtime fields; ensure callback handling for approve/deny/kick paths is complete.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamgameserverstats.h`
- Purpose: Server-authoritative read/write access to player stats and achievements.
- Important symbols/configuration: `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, call-results `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- Dependencies: `steam_api_common.h`.
- Integration role: Backend-integrated stat mutation for official servers and live players.
- Risks: Permission-scoped writes only; stale/unloaded user stats require refresh; invalid-param store results imply server-side correction path.
- Study notes: Treat stats as cached session state with explicit refresh/store checkpoints.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamhtmlsurface.h`
- Purpose: Offscreen HTML browser surface API with input injection and paint callbacks.
- Important symbols/configuration: `ISteamHTMLSurface`, `HHTMLBrowser`, `STEAMHTMLSURFACE_INTERFACE_VERSION_005`, required callback-response methods (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- Dependencies: `steam_api_common.h`; callback packing macros.
- Integration role: In-game web UI rendering pipeline (texture updates via `HTML_NeedsPaint_t`) and controlled navigation/input.
- Risks: API explicitly requires handling specific callbacks or browser may appear hung; paint buffer lifetime is short (until next callback pump); popup/new-window behavior is constrained.
- Study notes: Build deterministic callback state machine around browser handle lifecycle and restart callback remapping.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteamhttp.h`
- Purpose: Async HTTP client wrapper with request handles, streaming callbacks, cookie containers, and timeout controls.
- Important symbols/configuration: `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION003`, handles (`HTTPRequestHandle`, `HTTPCookieContainerHandle`), callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- Dependencies: `steam_api_common.h`, `steamhttpenums.h`.
- Integration role: Steam-mediated network requests for client and game server contexts (`SteamHTTP`, `SteamGameServerHTTP`).
- Risks: Must release request/cookie handles to avoid leaks; offline mode behavior changes request semantics (cache-only); streaming and non-streaming body retrieval APIs are distinct.
- Study notes: Normalize around one request lifecycle abstraction: create/configure/send/callback/read/release.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteaminput.h`
- Purpose: Modern Steam Input API (successor to `ISteamController`) for action sets, origins, haptics, device typing, and remote-play linkage.
- Important symbols/configuration: `ISteamInput`, `STEAMINPUT_INTERFACE_VERSION "SteamInput001"`, `EInputActionOrigin`, `EInputSourceMode`, handle typedefs, max constants.
- Dependencies: `steam_api_common.h`.
- Integration role: Unified controller abstraction across many physical devices, including glyph/string translation and action-origin mapping.
- Risks: Origin enums are extensible and must be bounds-checked; action handles should be cached at init for performance; `RunFrame` timing affects latency/state freshness.
- Study notes: Compare one-to-one with `ISteamController` to identify migration points and deprecated assumptions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteaminventory.h`
- Purpose: Full Steam Inventory API for querying item state, serialization proof, grants/consumption/exchange, pricing, and property updates.
- Important symbols/configuration: `ISteamInventory`, `STEAMINVENTORY_INTERFACE_V003`, result/update handles, `SteamItemDetails_t`, many async call-results and inventory callbacks.
- Dependencies: `steam_api_common.h`; callback packing macros.
- Integration role: Server-backed economy/item ownership layer with anti-forgery result serialization for peer verification.
- Risks: Heavy async/stateful handle management (`DestroyResult` required); multiple operations are privileged/restricted/deprecated; expired deserialized results are valid-but-stale.
- Study notes: Build strict handle lifecycle and status-check discipline before touching result contents.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteammasterserverupdater.h`
- Purpose: Explicitly retired header.
- Important symbols/configuration: Single `#error "This file isn't used any more"`.
- Dependencies: None usable.
- Integration role: Compile-time guard preventing accidental use of obsolete interface.
- Risks: Any include path reaching this file hard-fails build.
- Study notes: Search for stale includes and replace with current game server/master-server paths.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteammatchmaking.h`
- Purpose: Matchmaking/lobby/server-browser/game-search/party-beacon interfaces and callback contracts.
- Important symbols/configuration: `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), `ISteamGameSearch` (`SteamMatchGameSearch001`), `ISteamParties` (`SteamParties002`), extensive callback structs.
- Dependencies: `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- Integration role: End-to-end discovery and session coordination: lobby metadata/chat, server queries, host/player matchmaking search, party beacons.
- Risks: High callback volume and object-lifetime hazards (must cancel/release requests before callback targets die); filter composition is complex and order-sensitive.
- Study notes: Model each subsystem separately (lobby vs server-list vs game-search vs parties) to avoid conflating callback domains.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_148a/isteammusic.h`
- Purpose: Thin control surface for Steam client music playback.
- Important symbols/configuration: `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- Dependencies: `steam_api_common.h`.
- Integration role: Optional UX integration for in-client music controls/volume state.
- Risks: State depends on Steam client capability (`BIsEnabled`) and may not map to game audio expectations.
- Study notes: Treat as optional feature-gate path; no complex async beyond basic status/volume callbacks.

