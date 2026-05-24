# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteammasterserverupdater.h

Source group: `group-018045-b2605de69641`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamapplist.h`
- **Purpose:** Restricted client API for enumerating locally installed Steam apps.
- **Important symbols/config:** `ISteamAppList` (`GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`), `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t`/`SteamAppUninstalled_t` on `k_iSteamAppListCallbacks`.
- **Dependencies:** `isteamclient.h` (callback base IDs + packing macros), `steamtypes.h`.
- **Integration role:** Optional utility interface exposed via `ISteamClient::GetISteamAppList`; useful for tooling/debug launchers.
- **Risks:** Access is explicitly restricted; callback packing must match platform defines or ABI breaks.
- **Study notes:** Track lifecycle via install/uninstall callbacks, not polling only.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamapps.h`
- **Purpose:** Ownership/subscription/DLC/install/runtime-launch metadata for the current app.
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION006`; DLC management (`GetDLCCount`, `BGetDLCDataByIndex`, `InstallDLC`), launch params (`GetLaunchQueryParam`), depots/install dir; callbacks/structs like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, callback IDs from `isteamclient.h`.
- **Integration role:** Core entitlement and content-state gate for game startup/features.
- **Risks:** Async flows (proof-of-purchase, launch-param updates) can be mishandled if treated as immediate.
- **Study notes:** Separate “owned” vs “installed” checks (`BIsSubscribedApp` vs `BIsAppInstalled`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamappticket.h`
- **Purpose:** Minimal private interface to extract ownership ticket data for DRM/ownership checks.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, interface `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Low-level ticket parsing helper for systems that validate signed ticket segments.
- **Risks:** Buffer/offset handling is caller-owned; misuse can corrupt parsing or trust model.
- **Study notes:** API returns offsets into opaque buffer, not structured C++ object.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamclient.h`
- **Purpose:** Root factory for Steam interfaces and shared ABI/callback plumbing.
- **Important symbols/config:** `ISteamClient` creation/access methods, `STEAMCLIENT_INTERFACE_VERSION "SteamClient014"`, callback ID namespaces (`k_iSteam*Callbacks`), callback reflection macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_n`), packing policy (`VALVE_CALLBACK_PACK_SMALL/LARGE`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Central dispatch entry used by `SteamAPI_Init` wrappers and manual multi-version binding.
- **Risks:** ABI fragility: packing + interface-version mismatch; macro errors can break callback metadata. Notably `END_DEFINE_CALLBACK_5/8/9` use inconsistent counts (likely historical bug/typo risk).
- **Study notes:** This header defines cross-file callback ID contracts used everywhere else.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamcontroller.h`
- **Purpose:** Early/native Steam Controller API (pre-Steam Input modern surface).
- **Important symbols/config:** `ISteamController`, `MAX_STEAM_CONTROLLERS`, `ESteamControllerPad`, `STEAMCONTROLLER_INTERFACE_VERSION` (no numeric suffix).
- **Dependencies:** `isteamclient.h`, `steamcontrollerpublic.h`.
- **Integration role:** Runtime pad state and haptics with optional mode overrides.
- **Risks:** Non-versioned-looking interface string can be confusing during compatibility audits.
- **Study notes:** `RunFrame` + polling model; callback section is mostly placeholder.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamfriends.h`
- **Purpose:** Social graph, personas, overlays, clan chat, rich presence, follows.
- **Important symbols/config:** Enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EUserRestriction`), `ISteamFriends` large method surface, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends014"`, many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, chat/lobby/join/follow events).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, shared chat/ID types.
- **Integration role:** Primary social integration and invitation/join UX entry.
- **Risks:** Many async data paths (avatars/persona/rich presence) are eventually consistent; stale pointers from returned `const char*` if cached improperly.
- **Study notes:** Strong coupling with matchmaking/lobby workflows and overlay actions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamgamecoordinator.h`
- **Purpose:** Message queue API between game client and app-specific Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator` (`SendMessage`, `IsMessageAvailable`, `RetrieveMessage`), `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Backbone for games using protobuf/binary GC protocols (e.g., inventory/match services).
- **Risks:** Caller-managed buffers; `BufferTooSmall` must be handled without losing queue head semantics.
- **Study notes:** Use `GCMessageAvailable_t` as wake-up signal for pull loop.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamgameserver.h`
- **Purpose:** Dedicated/listen server registration, auth, player validation, and master server advertisement.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`, server flags (`k_unServerFlag*`), auth APIs (legacy + session ticket), heartbeat controls, callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h` and many types from public headers.
- **Integration role:** Core server-side Steam identity + listing + VAC/security posture.
- **Risks:** Mixing old/new auth APIs is explicitly discouraged; lifecycle sequencing before `LogOn` is strict.
- **Study notes:** `GameSocketShare` path requires packet pump integration each frame.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamgameserverstats.h`
- **Purpose:** Server-authoritative player stats/achievement mutation API.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lets official servers update player progression under Steam constraints.
- **Risks:** Writes only succeed for configured official server ranges; callback ID for `GSStatsUnloaded_t` uses `k_iSteamUserStatsCallbacks + 8` (cross-namespace subtlety).
- **Study notes:** `StoreUserStats` may return `InvalidParam` requiring local stat re-sync.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamhttp.h`
- **Purpose:** Async Steam-managed HTTP client abstraction.
- **Important symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `STEAMHTTP_INTERFACE_VERSION002`, request setup/send/stream/read/release methods, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-process HTTP with Steam networking/offline-mode behavior integration.
- **Risks:** Manual handle lifecycle (`ReleaseHTTPRequest`) mandatory; streaming vs non-streaming APIs are incompatible by design.
- **Study notes:** Comments mention only-if-cached behavior when Steam offline.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Hard-stop to prevent old include usage.
- **Risks:** Any transitive include immediately fails compile.
- **Study notes:** Replace with modern server APIs in `isteamgameserver.h`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteammatchmaking.h`
- **Purpose:** Lobbies, favorites/history, and server browser query interfaces.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, filter enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), callback interfaces for server queries, callback structs (`LobbyEnter_t`, `LobbyChatMsg_t`, `LobbyCreated_t`, etc.), interface versions `"SteamMatchMaking009"` and `"SteamMatchMakingServers002"`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Main multiplayer discovery + lobby orchestration surface.
- **Risks:** Heavy async/callback ownership; failure to cancel/release request handles can crash (callbacks into destroyed objects).
- **Study notes:** Filter operations include prefix boolean expression grammar in key/value pairs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteammusic.h`
- **Purpose:** Control Steam client music playback from game.
- **Important symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional UX integration with Steam Music subsystem.
- **Risks:** Client feature may be unavailable; always gate with `BIsEnabled`.
- **Study notes:** Volume normalized `0.0..1.0`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamnetworking.h`
- **Purpose:** Legacy P2P packet and socket-like networking APIs.
- **Important symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles/types (`SNetSocket_t`, `SNetListenSocket_t`), `ESNetSocketState`, `ESNetSocketConnectionType`, interface `"SteamNetworking005"`, callbacks for session/socket state.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport layer for peer or direct server traffic (older API generation).
- **Risks:** MTU/packet-size constraints; reliability choices can induce latency/head-of-line issues; API marked as older versus preferred newer approaches.
- **Study notes:** Channel IDs multiplex logical streams over one P2P session.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input host contract.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB helper macros.
- **Dependencies:** `cell/pad.h` (PS3 SDK).
- **Integration role:** Game-provided rendering bridge for Steam overlay on PS3.
- **Risks:** Platform-locked; texture lifetime rules are strict (“must not evict” after upload).
- **Study notes:** Input interception contract (`BHandleCellPadData`) controls gameplay input suppression.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamremotestorage.h`
- **Purpose:** Steam Cloud file IO + Workshop/UGC publishing/subscription APIs.
- **Important symbols/config:** `ISteamRemoteStorage`, size constants (`k_unMaxCloudFileChunkSize`), handles (`UGCHandle_t`, `PublishedFileId_t`, stream handles), enums for conflict/platform/visibility/workshop types/read actions, interface `"STEAMREMOTESTORAGE_INTERFACE_VERSION012"`, extensive callback set for sync/publish/download/subscribe/votes.
- **Dependencies:** `isteamclient.h`; compile-time asserts rely on macros from it.
- **Integration role:** Persistent cloud save + content distribution backbone.
- **Risks:** Large API surface combines simple file IO and legacy Workshop endpoints; careful handle/async management required.
- **Study notes:** Filenames are case-insensitive and normalized to lowercase.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamscreenshots.h`
- **Purpose:** Add/annotate screenshots in Steam library and screenshot hook control.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, limits for tagged users/files, `k_ScreenshotThumbWidth=200`, interface `"STEAMSCREENSHOTS_INTERFACE_VERSION002"`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** In-game screenshot pipeline integration with Steam overlay/workflow.
- **Risks:** Hook mode transfers capture responsibility to game; failure to write screenshot after request breaks user expectation.
- **Study notes:** `AddScreenshotToLibrary` supports JPEG/TGA/PNG; thumbnail requirements are strict.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamugc.h`
- **Purpose:** Query/read metadata for Workshop UGC using query handles.
- **Important symbols/config:** `ISteamUGC`, query/update handles, matching/list/sort/query enums (`EUGCMatchingUGCType`, `EUserUGCList`, `EUGCQuery`), `SteamUGCDetails_t`, interface `"STEAMUGC_INTERFACE_VERSION002"`, callbacks `SteamUGCQueryCompleted_t`, `SteamUGCRequestUGCDetailsResult_t`.
- **Dependencies:** `isteamclient.h` plus types defined in remote storage headers (`PublishedFileId_t`, `EWorkshopFileType`, etc.).
- **Integration role:** Modernized metadata query layer complementary to remote storage.
- **Risks:** Requires explicit `ReleaseQueryUGCRequest`; page indexing starts at 1 (easy off-by-one).
- **Study notes:** Supports cached-response age tuning and tag include/exclude filters.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamunifiedmessages.h`
- **Purpose:** Generic RPC-style binary messaging API (“unified messages”).
- **Important symbols/config:** `ISteamUnifiedMessages`, `ClientUnifiedMessageHandle`, `SendMethod`/response retrieval/release, `SendNotification`, interface `"STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001"`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** callback packing macros and `EResult`/`uint32` types via prior includes.
- **Integration role:** Low-level service-method transport, especially for non-C++ bindings per comment.
- **Risks:** Manual response buffer sizing and handle release required.
- **Study notes:** `GetMethodResponseInfo` gates readiness before fetching bytes.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamuser.h`
- **Purpose:** Logged-in user identity, auth tickets, voice capture, session/account linkage.
- **Important symbols/config:** `ISteamUser`, interface `"SteamUser017"`, callback payload `CallbackMsg_t`, auth/session APIs (`GetAuthSessionTicket`, `BeginAuthSession`, etc.), encrypted app ticket flow, many connection/auth callbacks.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Core per-user gateway for multiplayer auth and account state.
- **Risks:** Strict connect/disconnect/auth lifecycle; voice APIs require frequent polling to avoid data loss.
- **Study notes:** Distinguish server auth handshakes (`InitiateGameConnection`) from peer auth sessions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamuserstats.h`
- **Purpose:** Player stats, achievements, leaderboards, and global aggregate stats.
- **Important symbols/config:** `ISteamUserStats`, leaderboard handles/types, constants (`k_cchStatNameMax`, details max), interface `"STEAMUSERSTATS_INTERFACE_VERSION011"`, callbacks for stats and leaderboard operations.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t` in leaderboard entries).
- **Integration role:** Progression/competition layer for client-side game telemetry.
- **Risks:** Async-heavy API; potential callback ID collision here (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both use `k_iSteamUserStatsCallbacks + 12`) is a notable compatibility hazard.
- **Study notes:** `RequestCurrentStats` is prerequisite for most local stat/achievement reads/writes.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/isteamutils.h`
- **Purpose:** Utility/system APIs: timing, locale, images, overlay state, async call inspection, Big Picture text input.
- **Important symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, gamepad text enums, interface `"SteamUtils007"`, callbacks (`IPCountry_t`, `LowBatteryPower_t`, `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, etc.).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Cross-cutting runtime helper service shared by many feature modules.
- **Risks:** Event-driven games may need explicit `BOverlayNeedsPresent` polling to avoid overlay starvation.
- **Study notes:** `GetServerRealTime` is authoritative Steam time source for time-based logic.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_129/matchmakingtypes.h`
- **Purpose:** Shared data types/helpers for server browser and matchmaking filters.
- **Important symbols/config:** size constants for server fields, `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C stdlib headers; optional `NETADR_H` integration.
- **Integration role:** Struct/schema layer consumed by `ISteamMatchmakingServers`.
- **Risks:** Uses static rotating buffers in `servernetadr_t::ToString` (not thread-safe); fixed-size char arrays can truncate silently.
- **Study notes:** Key/value filter “key” is an operation code, not just a literal field name.

