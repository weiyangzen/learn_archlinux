# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamnetworkingmessages.h

Source group: `group-018155-b365f8c3388b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteammatchmaking.h`
- Purpose: Main matchmaking surface for favorites, lobbies, server browser queries, game search, and party beacons.
- Important symbols/configuration: `ISteamMatchmaking`, `ISteamMatchmakingServers`, `ISteamGameSearch`, `ISteamParties`; enums like `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`; `k_nMaxLobbyKeyLength=255`; interface versions `SteamMatchMaking009`, `SteamMatchMakingServers002`, `SteamMatchGameSearch001`, `SteamParties002`.
- Dependencies: `steam_api_common.h`, `matchmakingtypes.h`, `isteamfriends.h`; heavy use of `CSteamID`, `SteamAPICall_t`, callback structs.
- Integration role: Defines async flow contracts (`STEAM_CALL_RESULT`, callback structs) that game code must pair with callback handling and handle lifecycle/cancellation.
- Risks: Request filters are reset per `RequestLobbyList`; many APIs are async and stateful; callback target destruction without `CancelQuery`/`CancelServerQuery` can crash; strict ownership semantics for lobby owner transitions and reservation/beacon lifecycle.
- Study notes: Map callback IDs to event handling paths first; separate “legacy server browser” vs “lobby” vs “game search” code paths; document required preconditions per call (membership, ownership, connection state).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteammusic.h`
- Purpose: Client-side control of Steam music playback.
- Important symbols/configuration: `ISteamMusic`, `AudioPlayback_Status`, interface version `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- Dependencies: `steam_api_common.h`.
- Integration role: Minimal control/status bridge for in-game UI that reflects/controls Steam client music.
- Risks: Volume expected in `[0.0,1.0]`; playback state may change asynchronously via callbacks.
- Study notes: Treat as optional feature gate with `BIsEnabled`; subscribe to callbacks instead of polling-heavy loops.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteammusicremote.h`
- Purpose: Lets a game/app register as a “music remote” so Steam UI can control external playback state/queue/playlist.
- Important symbols/configuration: `ISteamMusicRemote`, max constants `k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`, interface version `STEAMMUSICREMOTE_INTERFACE_VERSION001`, rich callback set for user intents.
- Dependencies: `steam_api_common.h`, `isteammusic.h` (`AudioPlayback_Status`).
- Integration role: Two-way contract: app advertises capabilities/state, Steam emits control callbacks.
- Risks: Strict change sequencing methods (`WillChange`/`DidChange`) for entry/queue/playlist; binary image buffers need size discipline; callback IDs for volume/selection use `k_iSteamMusicCallbacks` namespace here, which is easy to misread.
- Study notes: Build a single state-sync adapter that batches UI capability/state updates and validates activation (`BIsCurrentMusicRemote`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamnetworking.h`
- Purpose: Deprecated legacy Steam networking API covering P2P packet send and socket-like handles.
- Important symbols/configuration: `ISteamNetworking`; enums `EP2PSessionError`, `EP2PSend`, `ESNetSocketState`, `ESNetSocketConnectionType`; structs `P2PSessionState_t`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`; interface `SteamNetworking006`.
- Dependencies: `steam_api_common.h`.
- Integration role: Backward-compatible networking path used by older titles/wrappers.
- Risks: Deprecated surface (migration pressure to `ISteamNetworkingSockets`/`ISteamNetworkingMessages`); packet size constraints and reliable-mode stalls; explicit accept/close requirements for sessions/channels.
- Study notes: If maintaining compatibility, isolate this API behind an adapter and keep new logic on modern interfaces.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamnetworkingmessages.h`
- Purpose: UDP-style modern messaging API on top of networking sockets.
- Important symbols/configuration: `ISteamNetworkingMessages`; key calls `SendMessageToUser`, `ReceiveMessagesOnChannel`, `AcceptSessionWithUser`, `CloseSessionWithUser`; interface `SteamNetworkingMessages002`; callbacks for session request/failure.
- Dependencies: `steamnetworkingtypes.h`, `steam_api_common.h`; compiled in standalone-lib or SteamAPI modes.
- Integration role: Easier migration target for UDP-like code while retaining relays/reliability flags.
- Risks: Ordering guarantees are limited to reliable same-host same-channel; session failure is async and must be handled; message objects must be released.
- Study notes: Treat channels as logical destination ports; centralize session-failure recovery policy (`AutoRestartBrokenSession` behavior).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamnetworkingsockets.h`
- Purpose: Full connection-oriented modern networking API (message-based, reliable/unreliable, P2P/SDR/IP).
- Important symbols/configuration: `ISteamNetworkingSockets`; listen/connect/accept/close/send/receive APIs, poll groups, authentication, hosted dedicated server flows, custom signaling, FakeIP system; interface `SteamNetworkingSockets012`; callbacks `SteamNetConnectionStatusChangedCallback_t`, `SteamNetAuthenticationStatus_t`.
- Dependencies: `steamnetworkingtypes.h`, `steam_api_common.h`; forward-declared signaling/auth structs/interfaces.
- Integration role: Core high-control transport layer for multiplayer stacks and dedicated server connectivity.
- Risks: Strict connection state machine handling; callback timing races; mandatory cleanup on closed/problem states; lane configuration misuse can hurt delivery/perf; custom signaling objects must be thread-safe.
- Study notes: Implement a deterministic connection state dispatcher first; explicitly model acceptance and teardown paths; test with loopback `CreateSocketPair` before WAN/P2P.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamnetworkingutils.h`
- Purpose: Utility/config API for Steam networking runtime, relay readiness, ping estimation, debug output, FakeIP mapping.
- Important symbols/configuration: `ISteamNetworkingUtils`, `SteamRelayNetworkStatus_t`, config getters/setters (`SetConfigValue`, `GetConfigValue`), callback registration helpers, interface `SteamNetworkingUtils004`.
- Dependencies: `steamnetworkingtypes.h`, `steam_api_common.h`.
- Integration role: Shared control plane for networking behavior, diagnostics, and latency-informed matchmaking.
- Risks: Debug callback may run on service threads and must be fast/thread-safe; config typing must match exactly; stale/absent relay data can invalidate latency assumptions.
- Study notes: Initialize relay access early for P2P-heavy apps; use typed config wrapper utilities to prevent scope/type errors.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamparentalsettings.h`
- Purpose: Query Steam Family View/parental lock state for apps and features.
- Important symbols/configuration: `ISteamParentalSettings`, `EParentalFeature`, callback `SteamParentalSettingsChanged_t`, interface `STEAMPARENTALSETTINGS_INTERFACE_VERSION001`.
- Dependencies: `steam_api_common.h`.
- Integration role: Runtime policy gate for UI/features/content.
- Risks: Distinction between “blocked now” vs “in block list” can affect UX decisions.
- Study notes: Gate sensitive entry points with both lock state and feature/app checks; refresh on settings-changed callback.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamps3overlayrenderer.h`
- Purpose: PS3-specific overlay rendering/input bridge between game engine and Steam overlay.
- Important symbols/configuration: `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB color helper macros, `CellPadData` integration.
- Dependencies: `cell/pad.h`.
- Integration role: Platform adapter contract: game provides rendering primitives/texture management; Steam drives overlay rendering and input consumption.
- Risks: Texture lifetime requirements are strict (“must not evict” until delete); incorrect input handoff can break game controls while overlay active.
- Study notes: Keep overlay rendering path isolated from main renderer state; robustly handle `BHandleCellPadData` ownership transitions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamremoteplay.h`
- Purpose: Inspect and interact with active Steam Remote Play sessions.
- Important symbols/configuration: `ISteamRemotePlay`, `RemotePlaySessionID_t`, `ESteamDeviceFormFactor`, callbacks for session connect/disconnect, interface `STEAMREMOTEPLAY_INTERFACE_VERSION001`.
- Dependencies: `steam_api_common.h`.
- Integration role: Session-aware UI/UX adjustments (device form factor, resolution) and invite flow via Remote Play Together.
- Risks: Session IDs can become invalid asynchronously; client resolution may be unavailable (`0x0`).
- Study notes: Rebuild session cache on connect/disconnect callbacks instead of holding stale indices.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamremotestorage.h`
- Purpose: Steam Cloud file APIs plus legacy Workshop/UGC publishing and subscription flows.
- Important symbols/configuration: `ISteamRemoteStorage`; cloud constants (`k_unMaxCloudFileChunkSize`), file/platform enums, UGC/workshop handles, many async result structs; interface `STEAMREMOTESTORAGE_INTERFACE_VERSION016`.
- Dependencies: `steam_api_common.h`.
- Integration role: Persistence backend for saves/config/content with both sync and async IO; also legacy content publishing surface.
- Risks: File naming is case-insensitive/normalized; large file chunking constraints; many async call-result paths and EResult handling; mixed concerns (cloud + workshop) increase coupling.
- Study notes: Separate “cloud file” vs “workshop content” adapters; enforce batch writes around multi-file save transactions (`BeginFileWriteBatch`/`EndFileWriteBatch`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamscreenshots.h`
- Purpose: Add/tag screenshots in Steam library and optionally hook screenshot capture.
- Important symbols/configuration: `ISteamScreenshots`, `ScreenshotHandle`, `EVRScreenshotType`, limits for tagged users/files, thumbnail width constant, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`, interface `STEAMSCREENSHOTS_INTERFACE_VERSION003`.
- Dependencies: `steam_api_common.h` and `PublishedFileId_t` via included API types.
- Integration role: Bridge between in-game capture pipeline and Steam screenshot ecosystem.
- Risks: Hook mode transfers capture responsibility to game; raw `WriteScreenshot` expects RGB buffer format; metadata/tagging only valid after handle creation success.
- Study notes: In hook mode, implement deterministic callback-to-save pipeline and check `m_eResult` in `ScreenshotReady_t`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_155/isteamugc.h`
- Purpose: Modern Steam Workshop/UGC query, publishing, subscription, dependency, and playtime tracking API.
- Important symbols/configuration: `ISteamUGC`; query/update handles (`UGCQueryHandle_t`, `UGCUpdateHandle_t`), rich query enums (`EUGCQuery`, `EUGCMatchingUGCType`), item lifecycle/status enums, `SteamUGCDetails_t`, interface `STEAMUGC_INTERFACE_VERSION016`.
- Dependencies: `steam_api_common.h`, `isteamremotestorage.h` (shared types like `PublishedFileId_t`, visibility/file type enums).
- Integration role: Primary high-level UGC surface replacing older RemoteStorage workshop flows.
- Risks: Many optional query-return toggles impact payload size and behavior; paging differences (page vs cursor deep paging); update workflow is multi-step and easy to partially apply.
- Study notes: Build reusable query builder and item-update transaction helper; always release query handles; track item state transitions (`NeedsUpdate`, `Downloading`, `Installed`) before touching disk content.

