# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteammasterserverupdater.h

Source group: `group-018092-6da933537db7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps and querying app name/install dir/build ID.
- **Important symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` at `k_iSteamAppListCallbacks + {1,2}`.
- **Dependencies:** Includes `isteamclient.h` for callback macros/packing and callback base IDs; `steamtypes.h` for `AppId_t`.
- **Integration role:** Obtained via `ISteamClient::GetISteamAppList`; useful for tooling/debug workflows that need installed-title discovery.
- **Risks:** Access-gated by Valve; APIs may return `-1` for missing name/dir; build IDs are explicitly mutable over time.
- **Study notes:** Callback packing (`VALVE_CALLBACK_PACK_*`) must match platform ABI to avoid struct layout mismatches.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamapps.h`
- **Purpose:** App entitlement/installation/DLC/language/launch-parameter interface for the running app context.
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `k_cubAppProofOfPurchaseKeyMax`, async `GetFileDetails` (`CALL_RESULT(FileDetailsResult_t)`), callbacks like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`.
- **Dependencies:** Uses Steam types (`AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`) and callback IDs from `isteamclient.h`.
- **Integration role:** Core runtime policy surface for ownership checks, DLC lifecycle, content integrity signaling, depot introspection, launch query parameters.
- **Risks:** Many values are time/backend-dependent (ownership/build/depot state); proof-of-purchase keys are sensitive; async callback handling is mandatory for correctness.
- **Study notes:** Different APIs reflect different scopes (`GetAppBuildId()` for current app vs AppList per-app ID); watch reserved launch key prefixes (`@`, `_`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamappticket.h`
- **Purpose:** Private, versioned accessor for app ownership ticket binary and offsets for appid/steamid/signature.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, etc.).
- **Integration role:** Low-level ownership proof path, likely consumed by DRM/anti-tamper wrappers needing signed ticket material.
- **Risks:** Buffer sizing and offset interpretation are caller-sensitive; comments imply implicit field sizes by interface version.
- **Study notes:** Treat returned blob/offsets as version-coupled wire format, not stable self-describing schema.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamclient.h`
- **Purpose:** Root factory/interface broker for Steamworks client-side subsystem interfaces and callback macro infrastructure.
- **Important symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`, handle types `HSteamPipe`/`HSteamUser`, callback base enums (`k_iSteam*Callbacks`), callback-definition macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_n`), `STEAM_PRIVATE_API`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; compile-time packing macros (`VALVE_CALLBACK_PACK_SMALL/LARGE`) and ABI assertions.
- **Integration role:** Central integration point used by wrappers (`SteamAPI_Init`) and by consumers to fetch typed interfaces by version string.
- **Risks:** Many methods are explicitly “NOT THREADSAFE”; ABI packing must match exactly across compilers/platforms; wrong interface version strings can fail silently/null.
- **Study notes:** This header defines most callback ID namespaces and struct-pack contract shared across the SDK.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamcontroller.h`
- **Purpose:** Steam Controller-era input/action-set API for digital/analog actions, haptics, glyph/origin mapping, and motion data.
- **Important symbols/config:** `ISteamController`, `STEAMCONTROLLER_INTERFACE_VERSION "SteamController005"`, max constants (`STEAM_CONTROLLER_MAX_*`), handle typedefs, rich `EControllerActionOrigin` enum across controller families.
- **Dependencies:** Includes `isteamclient.h`; uses Steam callback/packing conventions.
- **Integration role:** High-level action abstraction decoupling game logic from physical control layouts, including overlay binding UI and localized glyph/origin strings.
- **Risks:** Large evolving origin enum can create mapping drift across SDK versions; overlay-dependent calls fail when overlay unavailable; input state freshness depends on callback/runframe cadence.
- **Study notes:** Header packs action data structs with `#pragma pack(push,1)`; consumers must not assume default alignment.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamfriends.h`
- **Purpose:** Social graph/persona/presence/overlay/chat/clan interfaces and associated callbacks.
- **Important symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`, enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich presence limits, many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `SteamAPICall_t`, chat/presence enums.
- **Integration role:** Core friend-aware UX layer (invites, joins, overlay entry points, clan chat, follower APIs), tightly coupled to async callbacks/call results.
- **Risks:** Many APIs are visibility-scoped (friend/lobby/server context); returned `char*` pointers are transient; asynchronous persona/avatar fetch timing can cause stale/empty data.
- **Study notes:** Presence keys have strict key/value limits; lobby/game join flows cross-link with matchmaking callbacks.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamgamecoordinator.h`
- **Purpose:** Thin message queue API for app-specific Game Coordinator communication.
- **Important symbols/config:** `ISteamGameCoordinator`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, `EGCResults`, callbacks `GCMessageAvailable_t` and `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport bridge between client and backend GC service with explicit polling (`IsMessageAvailable`/`RetrieveMessage`) and type-tagged payloads.
- **Risks:** Caller-managed message framing/buffer sizes; queue head remains on `BufferTooSmall`; failure callback indicates transient backend reachability issues.
- **Study notes:** API is intentionally low-level; higher-level protocol contracts are out of scope of this header.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamgameserver.h`
- **Purpose:** Dedicated game-server Steam interface covering login, server metadata, player auth, VAC/security status, heartbeats, and compatibility checks.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`, server flags `k_unServerFlag*`, callback structs (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.), special port `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- **Dependencies:** `isteamclient.h` and shared Steam types/enums (`CSteamID`, auth/session/result enums).
- **Integration role:** Authoritative server-side identity/auth path plus master-server advertisement and server-browser metadata publication.
- **Risks:** Old/new auth APIs must not be mixed (explicit comment); many fields must be set pre-`LogOn`; heartbeat/socket-share misuse can break server visibility.
- **Study notes:** Includes both account login (`LogOn*`) and per-user ticket/session auth lifecycle (`GetAuthSessionTicket`/`BeginAuthSession`/`EndAuthSession`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamgameserverstats.h`
- **Purpose:** Server-authoritative access to player stats/achievements for officially controlled servers.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`; uses `CSteamID`, `SteamAPICall_t`, `EResult`.
- **Integration role:** Pull-update-store cycle for per-user stat state on server, with async completion.
- **Risks:** Write permissions are constrained by Steamworks server configuration/IP ranges; invalid-param store responses require reconciliation with returned canonical stats.
- **Study notes:** `GSStatsUnloaded_t` uses `k_iSteamUserStatsCallbacks + 8` (different callback namespace than the other two).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML surface API rendering pages to texture and relaying input/events.
- **Important symbols/config:** `ISteamHTMLSurface`, `STEAMHTMLSURFACE_INTERFACE_VERSION_003`, browser handle `HHTMLBrowser`, extensive callback set (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, JS/dialog/file callbacks).
- **Dependencies:** `isteamclient.h` for callback macros and IDs.
- **Integration role:** In-game browser/overlay-style web UI with explicit app-managed render loop and callback-driven navigation/security decisions.
- **Risks:** Mandatory callback-response contracts (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`) or browser may hang; pixel buffer lifetime is short (valid until next callbacks run).
- **Study notes:** Security posture depends heavily on host filtering in `AllowStartRequest`; includes cookie and JS execution APIs needing careful trust boundaries.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamhttp.h`
- **Purpose:** Asynchronous HTTP client abstraction with request handles, optional streaming, and cookie containers.
- **Important symbols/config:** `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION002`, handle types `HTTPRequestHandle`/`HTTPCookieContainerHandle`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Network utility layer for app web calls inside Steam runtime, supporting headers/params/raw body, timeouts, SSL policy flags, and progress retrieval.
- **Risks:** Requires strict request lifecycle (`ReleaseHTTPRequest`/cookie container release); streaming and non-streaming retrieval APIs are distinct; offline mode changes semantics to cache-only.
- **Study notes:** Two timeout models exist (network activity vs absolute duration); many mutators must run before send.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteaminventory.h`
- **Purpose:** Steam Inventory query, serialization, mutation, trading, and item-definition API.
- **Important symbols/config:** `ISteamInventory`, `STEAMINVENTORY_INTERFACE_V002`, core IDs (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`), status flags `ESteamItemFlags`, callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`.
- **Dependencies:** `isteamclient.h`; strong use of `EResult`, `CSteamID`, callback macros.
- **Integration role:** High-level inventory state machine built around async result handles and explicit `DestroyResult`, including secure cross-client proof via `SerializeResult`/`DeserializeResult`.
- **Risks:** Handle lifetime leaks are easy without disciplined cleanup; “expired” result semantics can be misunderstood; destructive APIs (`ConsumeItem`, exchange/trade) require robust UX/safety checks.
- **Study notes:** Many methods are rate-limited/cached; definition properties and localization depend on Steam language context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/unused header.
- **Important symbols/config:** Only `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Compile-time guard preventing accidental use of removed API surface.
- **Risks:** Any include of this header hard-fails build.
- **Study notes:** Signals migration away from older master server updater API.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteammatchmaking.h`
- **Purpose:** Client matchmaking: favorites/history servers, lobby lifecycle/metadata/chat, plus server-list query interfaces.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), enums `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`, many lobby callbacks (`LobbyEnter_t`, `LobbyDataUpdate_t`, etc.), filter mini-language for server queries.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Backbone for lobby discovery and pre-game session coordination; also provides direct server browser query APIs with callback interfaces.
- **Risks:** Heavy async/callback complexity; callback object lifetime mismanagement can crash if queries aren’t canceled before destruction; filter semantics are nontrivial.
- **Study notes:** Request filters are reset per `RequestLobbyList()` call; lobby membership/visibility/owner transitions have edge cases during rapid joins/leaves.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteammusic.h`
- **Purpose:** Control/query Steam client music playback state.
- **Important symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lightweight integration for games/tools that interact with Steam music player state and volume.
- **Risks:** Functionality depends on Steam music feature availability (`BIsEnabled`); external player state may change asynchronously.
- **Study notes:** Volume normalized to `0.0..1.0`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteammusicremote.h`
- **Purpose:** Remote music provider interface for exposing third-party player state/controls into Steam music UI.
- **Important symbols/config:** `ISteamMusicRemote`, limits `k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`, interface version `STEAMMUSICREMOTE_INTERFACE_VERSION001`, activation/control callbacks.
- **Dependencies:** `isteamclient.h`, `isteammusic.h` (`AudioPlayback_Status`).
- **Integration role:** Lets an app register as a Steam music remote, publish queue/playlist/current track metadata/art, and react to user control intents.
- **Risks:** Callback ID inconsistency appears present: several callbacks use `k_iSteamMusicCallbacks` instead of `k_iSteamMusicRemoteCallbacks`, which may be intentional legacy behavior but is integration-sensitive.
- **Study notes:** Update flows are staged (`WillChange`/mutations/`DidChange`) for entry, queue, and playlist consistency.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P and socket-style networking APIs for client/server communication.
- **Important symbols/config:** `ISteamNetworking`, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, enums `EP2PSessionError`, `EP2PSend`, socket handles/types, `P2PSessionState_t`, socket status callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing macros from `isteamclient.h`.
- **Integration role:** Provides sessionless P2P packet APIs and older listen/connect/retrieve socket APIs with optional relay fallback.
- **Risks:** Legacy interface with comments indicating eventual removal; reliable modes and buffering can affect latency; channel/session lifecycle handling mistakes can leak resources or drop traffic.
- **Study notes:** P2P acceptance is callback-driven (`P2PSessionRequest_t` -> `AcceptP2PSessionWithUser`), and MTU constraints are explicitly documented.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific host/render bridge for Steam overlay drawing/input.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, gradient enum `EOverlayGradientDirection`, ARGB component macros (`STEAM_COLOR_*`).
- **Dependencies:** `cell/pad.h` (PS3 SDK type `CellPadData`).
- **Integration role:** Game must implement host rendering callbacks so Steam overlay can upload/manage textures and draw quads; game calls back each frame/input poll.
- **Risks:** Platform-specific legacy surface (PS3); incorrect input forwarding or texture lifetime handling breaks overlay interaction/rendering.
- **Study notes:** Overlay input capture contract is explicit: if `BHandleCellPadData` returns true, game should ignore that frame’s input.

