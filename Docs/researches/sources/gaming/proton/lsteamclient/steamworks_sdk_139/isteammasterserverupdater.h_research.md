# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteammasterserverupdater.h

Source group: `group-018089-fa9bae81d69d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps (primarily tooling/debug scenarios).
- **Key symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` (`k_iSteamAppListCallbacks + 1/+2`).
- **Dependencies:** `isteamclient.h` for callback bases/macros and packing mode, `steamtypes.h` for `AppId_t`.
- **Integration role:** Obtained from `ISteamClient::GetISteamAppList`; complements `ISteamApps` with local-install visibility.
- **Risks:** Access-restricted API; callback packing mismatch can break ABI; `GetAppName`/`GetAppInstallDir` return `-1` on missing data and need buffer correctness.
- **Study notes:** Verify approval requirements and test behavior when app list changes while process is running.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamapps.h`
- **Purpose:** App entitlement/install/DLC/language/launch-parameter interface for the running app and related app IDs.
- **Key symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `k_cubAppProofOfPurchaseKeyMax`, async `GetFileDetails`, callbacks like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`.
- **Dependencies:** Uses `AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`, callback ID base `k_iSteamAppsCallbacks`.
- **Integration role:** Central client-side license/install state surface used by launch flow, DLC UI, integrity checks, and telemetry.
- **Risks:** Many methods are async/callback-driven; build ID and backend-driven data can change at runtime; proof-of-purchase key handling is sensitive and legacy.
- **Study notes:** Map which calls are “ownership” vs “installed” semantics to avoid false entitlement assumptions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamappticket.h`
- **Purpose:** Private/versioned method to retrieve app ownership ticket blob plus offsets to app/steam/signature fields.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for basic integer and app types.
- **Integration role:** Supports DRM/ownership verification components that need signed ticket material.
- **Risks:** Caller must manage raw buffer size and offset interpretation correctly; version-coupled assumptions (`uint32` app ID, `uint64` steam ID).
- **Study notes:** Trace where returned offsets are consumed and validate bounds checks before parsing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamclient.h`
- **Purpose:** Root factory/transport interface for Steamworks subsystem interfaces and callback ABI definitions.
- **Key symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`, handle types (`HSteamPipe`, `HSteamUser`), callback-pack selection macros, callback macro framework (`DEFINE_CALLBACK`, etc.), callback ID namespace enum blocks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; all other interfaces depend on this header’s packing and callback base IDs.
- **Integration role:** Entry point behind `SteamAPI_Init` wrappers; critical for interface acquisition by version string and lifecycle (`CreateSteamPipe`, `ConnectToGlobalUser`).
- **Risks:** Non-threadsafe calls explicitly noted; ABI/packing mismatches are high-impact; incorrect version strings cause null/wrong interfaces.
- **Study notes:** Treat this as authoritative for callback ID ranges and struct packing expectations across the SDK.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamcontroller.h`
- **Purpose:** Steam Input-era controller API for action sets, digital/analog actions, haptics, motion, glyph/origin introspection.
- **Key symbols/config:** `ISteamController`, `STEAMCONTROLLER_INTERFACE_VERSION "SteamController005"`, limits (`STEAM_CONTROLLER_MAX_*`), handle typedefs, large `EControllerActionOrigin` enum, action data structs.
- **Dependencies:** `isteamclient.h` for interface acquisition and packing conventions.
- **Integration role:** Abstraction layer over device families (Steam Controller, PS4, Xbox variants) for remappable in-game actions.
- **Risks:** Requires startup handle caching for performance; origin enum churn/version drift can break UI prompt mappings; overlay-dependent APIs may fail outside Big Picture.
- **Study notes:** Verify game loop timing (`RunFrame`) and fallback behavior when no Steam controller runtime is active.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamfriends.h`
- **Purpose:** Social graph/persona/clan/chat/overlay/rich-presence APIs and related callback types.
- **Key symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`, enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`, restrictions), callbacks from `PersonaStateChange_t` through `SetPersonaNameResponse_t`.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; callback base `k_iSteamFriendsCallbacks`.
- **Integration role:** Powers friends list UI, presence-driven joins, overlay activation, clan chat, and social invites.
- **Risks:** Many strings are transient pointers; data availability is asynchronous and scope-limited (friend/lobby/server contexts); chat/restriction states vary by platform/account.
- **Study notes:** Distinguish immediate cache reads vs request-and-callback flows (`RequestUserInformation`, clan officer list).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamgamecoordinator.h`
- **Purpose:** Lightweight message queue API between game client and app-specific Game Coordinator service.
- **Key symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`; callback base `k_iSteamGameCoordinatorCallbacks`.
- **Integration role:** Transport bridge for custom protocol messages (e.g., matchmaking/economy gameplay backends).
- **Risks:** Caller must manage message sizing and queue draining; buffer-too-small leaves message queued; offline/logon state returns explicit failures.
- **Study notes:** Build robust polling + callback hybrid handling to avoid stuck head-of-queue messages.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamgameserver.h`
- **Purpose:** Dedicated game-server login, server-browser metadata, player auth, group checks, heartbeats, and master-server socket-sharing control.
- **Key symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`, server flags `k_unServerFlag*`, callbacks `GSClientApprove_t`…`ComputeNewPlayerCompatibilityResult_t`.
- **Dependencies:** `isteamclient.h`; relies on many shared Steam types/enums from public headers.
- **Integration role:** Core authoritative server identity and authentication plane for multiplayer titles.
- **Risks:** Clear sequencing constraints (set identity fields before `LogOn`); old and new auth systems must not be mixed; packet/heartbeat mismanagement impacts visibility/connectivity.
- **Study notes:** Audit auth path currently used (`SendUserConnectAndAuthenticate` vs `BeginAuthSession`) and enforce consistent callback handling.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamgameserverstats.h`
- **Purpose:** Server-side read/write of player stats and achievements with async store/load flow.
- **Key symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, callback bases `k_iSteamGameServerStatsCallbacks` and one cross-base usage for unload.
- **Integration role:** Enables authoritative server progression updates where allowed by Steamworks configuration.
- **Risks:** Writes only succeed for sanctioned “official” servers/stat fields; invalid-param store response implies server-side correction required.
- **Study notes:** Confirm retry/reload strategy after `k_EResultInvalidParam` and unload events.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamhtmlsurface.h`
- **Purpose:** Offscreen embedded HTML browser rendered to BGRA texture with full input and dialog callback choreography.
- **Key symbols/config:** `ISteamHTMLSurface`, `STEAMHTMLSURFACE_INTERFACE_VERSION_003`, `HHTMLBrowser`, extensive `HTML_*` callback set (paint/navigation/dialog/tooltips/new window), mandatory response APIs (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- **Dependencies:** `isteamclient.h` callback macros/packing.
- **Integration role:** In-game web UI layer with app-controlled rendering and event routing.
- **Risks:** Missing mandatory callback responses causes apparent browser hangs; paint buffer lifetime only until next callbacks tick; script/cookie surfaces increase security exposure.
- **Study notes:** Treat callbacks as required state machine, not optional notifications.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamhttp.h`
- **Purpose:** Async HTTP client API (request creation, headers/body, streaming, cookies, TLS policy, timeout controls).
- **Key symbols/config:** `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION002`, handles (`HTTPRequestHandle`, `HTTPCookieContainerHandle`), callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Steam-mediated network I/O channel used by games/tools for web API calls.
- **Risks:** Must release request/cookie handles to avoid leaks; streaming APIs require strict offset/size matching; offline mode changes behavior (cache-only lookup).
- **Study notes:** Standardize one request wrapper for timeout, certificate requirement, and cleanup invariants.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteaminventory.h`
- **Purpose:** Steam Inventory query, serialization/authentication, item mutation, promo/drop/trade, and item-definition metadata APIs.
- **Key symbols/config:** `ISteamInventory`, `STEAMINVENTORY_INTERFACE_V001`, IDs (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`), result callbacks (`SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, etc.), item flags `ESteamItemFlags`.
- **Dependencies:** `isteamclient.h`, callback base `k_iClientInventoryCallbacks`.
- **Integration role:** Economies/items subsystem for ownership proofs, crafting, drops, promo grants, and UI definitions.
- **Risks:** Result-handle lifecycle is explicit (`DestroyResult` required); some mutation APIs are high-risk (`ConsumeItem`, dev-only `GenerateItems`); expired-but-usable deserialize status can be misinterpreted.
- **Study notes:** Enforce strict result status checks and timestamp freshness policy for anti-cheat/economy integrity.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteammasterserverupdater.h`
- **Purpose:** Hard-disabled legacy header.
- **Key symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Signals removal; functionality migrated elsewhere (not defined in this file).
- **Risks:** Any include of this header is a build breaker by design.
- **Study notes:** Search codebase for stale includes and replace with current server APIs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteammatchmaking.h`
- **Purpose:** Lobby lifecycle/search/chat/metadata API plus server list query interfaces and callbacks.
- **Key symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), callbacks `Lobby*`, `FavoritesListChanged_t`, etc.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Primary client matchmaking plane for lobby discovery and community/server browser interaction.
- **Risks:** Filter state is per-request and reset each `RequestLobbyList`; callback object lifetime management is critical for server-list interfaces (`CancelQuery/ReleaseRequest`).
- **Study notes:** Separate lobby APIs from server-list APIs in architecture docs; they have different async and ownership models.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteammusic.h`
- **Purpose:** Control Steam client music playback and volume.
- **Key symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional in-game bridge to client media controls.
- **Risks:** Feature availability depends on Steam client state (`BIsEnabled`); API is minimal and stateful.
- **Study notes:** Guard calls with capability checks and treat as non-critical UX enhancement.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteammusicremote.h`
- **Purpose:** Lets a game/app expose itself as a remote music provider controllable from Steam UI.
- **Key symbols/config:** `ISteamMusicRemote`, max lengths (`k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`), interface version `STEAMMUSICREMOTE_INTERFACE_VERSION001`, activation/control callbacks.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Bidirectional bridge: app publishes track/queue/playlist state; Steam sends user intent callbacks.
- **Risks:** Callback ID inconsistency appears present (`MusicPlayerWantsVolume_t` and select callbacks use `k_iSteamMusicCallbacks` base instead of remote base), worth validation against upstream SDK.
- **Study notes:** Verify callback IDs before relying on event wiring; sequencing methods (`WillChange`/`DidChange`) imply transactional UI updates.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamnetworking.h`
- **Purpose:** Legacy Steam networking API for P2P packet sessions and older listen/connect socket-style transport.
- **Key symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles/types, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`, interface `SteamNetworking005`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing from `isteamclient.h`.
- **Integration role:** Provides NAT traversal/relay-assisted client transport and backward-compatible socket abstractions.
- **Risks:** API notes indicate legacy/deprecation trajectory; strict packet size/ordering semantics vary by send type; session acceptance flow is mandatory for inbound traffic.
- **Study notes:** Prefer newer networking stacks where possible; if retained, formalize channel usage and relay policy.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input host contract between game engine and Steam overlay.
- **Key symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, gradient enum, ARGB color extraction macros.
- **Dependencies:** PS3 `cell/pad.h`.
- **Integration role:** Platform adapter layer for texture upload/draw/input forwarding when overlay is active.
- **Risks:** Platform-locked; incorrect input-consumption handling can break gameplay controls while overlay active.
- **Study notes:** Mostly archival for modern non-PS3 targets; keep isolated behind platform guards.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/isteamremotestorage.h`
- **Purpose:** Steam Cloud file I/O, async file ops, UGC/workshop publish/subscribe/download, and remote storage sync callbacks.
- **Key symbols/config:** `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION014`, size limits (`k_unMaxCloudFileChunkSize` etc.), UGC/published file handle typedefs, extensive `RemoteStorage*` callback structs.
- **Dependencies:** `isteamclient.h`; uses many Steam core types (`AppId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`).
- **Integration role:** Persistence and workshop content backbone (cloud saves + UGC ecosystem).
- **Risks:** Large surface with mixed sync/async behavior; chunk/size constraints are strict; workshop flows require robust result handling and legal-agreement states.
- **Study notes:** Build a thin internal facade that centralizes filename normalization, async call tracking, and workshop pagination/error policy.

