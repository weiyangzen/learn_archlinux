# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamps3overlayrenderer.h

Source group: `group-018135-b440cb42467d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteammusicremote.h`
- **Purpose:** Contract for a game/app to register as a Steam music remote and drive Steam UI playback metadata/controls.
- **Important symbols/config:** `ISteamMusicRemote`; limits `k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`; interface version `STEAMMUSICREMOTE_INTERFACE_VERSION001`; callback structs for activation/playback intent.
- **Dependencies:** `steam_api_common.h`, `isteammusic.h` (`AudioPlayback_Status`, callback macros, interface accessors).
- **Integration role:** Lets client code expose play/pause/queue/playlist state to Steam overlay/music UI and react to user control callbacks.
- **Risks/study notes:** Sequencing matters (`CurrentEntryWillChange`/`DidChange`, queue/playlist begin/end). Callback IDs mix `k_iSteamMusicRemoteCallbacks` and `k_iSteamMusicCallbacks` for some events; verify this is intentional in surrounding SDK bindings.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamnetworking.h`
- **Purpose:** Legacy P2P/socket networking API (deprecated in favor of newer sockets/messages APIs).
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, `SNetSocket_t`, `ESNetSocketState`, `ISteamNetworking`, `SteamNetworking006`.
- **Dependencies:** `steam_api_common.h`; Steam callback packing macros.
- **Integration role:** Back-compat path for old game networking code using `SendP2PPacket` or listen/connect socket handles.
- **Risks/study notes:** Deprecated surface; reliability semantics and MTU constraints are easy misuse points. Requires strict callback handling (`P2PSessionRequest_t`, `SocketStatusCallback_t`) and explicit session/channel teardown.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamnetworkingmessages.h`
- **Purpose:** UDP-style message API built on SteamNetworkingSockets, with implicit session management.
- **Important symbols/config:** `ISteamNetworkingMessages`; `SendMessageToUser`, `ReceiveMessagesOnChannel`, `GetSessionConnectionInfo`; callback types `SteamNetworkingMessagesSessionRequest_t` / `...Failed_t`; version `SteamNetworkingMessages002`.
- **Dependencies:** `steamnetworkingtypes.h`; build-mode switches (`STEAMNETWORKINGSOCKETS_PARTNER`, `_OPENSOURCE`).
- **Integration role:** Migration target from legacy P2P packet API when code wants endpoint-based messaging without explicit connect/listen lifecycle.
- **Risks/study notes:** Reliability/order guarantees are scoped to same peer+channel only. Must `Release()` received `SteamNetworkingMessage_t`. Session failure handling is async and easy to under-handle.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamnetworkingsockets.h`
- **Purpose:** Core modern connection-oriented networking API (message-based, reliable/unreliable, P2P+SDR+IP).
- **Important symbols/config:** `ISteamNetworkingSockets`; handles (`HSteamNetConnection`, `HSteamListenSocket`, `HSteamNetPollGroup`); callbacks `SteamNetConnectionStatusChangedCallback_t`, `SteamNetAuthenticationStatus_t`; version `SteamNetworkingSockets009`.
- **Dependencies:** `steamnetworkingtypes.h`; optional SDR block via `STEAMNETWORKINGSOCKETS_ENABLE_SDR`.
- **Integration role:** Primary low-level transport contract used by modern Steam networking integrations and wrappers.
- **Risks/study notes:** State-machine discipline is critical (`AcceptConnection`, then `CloseConnection` even after remote close/problem callbacks). Poll groups and callback thread-safety are common failure points. Custom signaling objects must be thread-safe and lifetime-correct.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamnetworkingutils.h`
- **Purpose:** Networking utility/config API: message allocation, relay status/ping estimation, config values, debug hooks.
- **Important symbols/config:** `ISteamNetworkingUtils`; `AllocateMessage`; config setters/getters; relay status callback `SteamRelayNetworkStatus_t`; version `SteamNetworkingUtils003`.
- **Dependencies:** `<stdint.h>`, `steamnetworkingtypes.h`; optional SDR methods under `STEAMNETWORKINGSOCKETS_ENABLE_SDR`.
- **Integration role:** Shared support layer for sockets/messages setup, diagnostics, callback registration, and route/ping-aware matchmaking.
- **Risks/study notes:** Debug callback runs from internal threads and must be fast/non-reentrant. Config typing/scope must match exactly. Some inline helper implementations are hidden in this snapshot (`#if 0` block), so linkage depends on external implementation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamparentalsettings.h`
- **Purpose:** Family View/parental restriction query API.
- **Important symbols/config:** `EParentalFeature`; `ISteamParentalSettings`; callback `SteamParentalSettingsChanged_t`; interface version `...001`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Runtime gating for app features and app IDs based on parental lock state.
- **Risks/study notes:** API is query-only; caller must re-check on `SteamParentalSettingsChanged_t`. Comment text mentions UGC (copy/paste artifact), not functional.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input bridge between game engine and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB component macros.
- **Dependencies:** `cell/pad.h` (PS3 SDK types).
- **Integration role:** Platform-specific host callback contract for texture upload/draw and pad input capture.
- **Risks/study notes:** Strong lifetime and ownership requirements for texture IDs/data; input consumption contract (`BHandleCellPadData`) must be honored to avoid double-processing.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamremoteplay.h`
- **Purpose:** Query and control Steam Remote Play session metadata/invites.
- **Important symbols/config:** `ISteamRemotePlay`; `RemotePlaySessionID_t`; `ESteamDeviceFormFactor`; callbacks for session connect/disconnect.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Feature detection and UX adaptation for remote clients (resolution/form factor), plus “Remote Play Together” invites.
- **Risks/study notes:** Session IDs are transient; validate before dereference. Some getters return null/0 when unavailable and must be treated defensively.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamremotestorage.h`
- **Purpose:** Steam Cloud + legacy Workshop/UGC storage API surface.
- **Important symbols/config:** `ISteamRemoteStorage`; file/chunk limits (`k_unMaxCloudFileChunkSize`), many platform/visibility/workshop enums, async call-result callbacks, interface version `STEAMREMOTESTORAGE_INTERFACE_VERSION014`.
- **Dependencies:** `steam_api_common.h`; callback packing macros.
- **Integration role:** Save-file sync, file sharing handles (`UGCHandle_t`), and older Workshop publish/subscribe workflows.
- **Risks/study notes:** Filename normalization is case-insensitive/lowercased; chunked read/write required for large content. API combines modern and legacy paths, so mixups between RemoteStorage vs ISteamUGC flows are common.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamscreenshots.h`
- **Purpose:** Manage screenshot capture/import/tagging and screenshot hook behavior.
- **Important symbols/config:** `ISteamScreenshots`; `ScreenshotHandle`; `EVRScreenshotType`; limits for tags and thumbnail width; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Lets game either delegate capture to overlay or intercept and submit screenshots with metadata/UGC tags.
- **Risks/study notes:** Hooked mode requires app to fulfill capture on request. Handle lifetime is process-bound; tagging must happen after successful `ScreenshotReady_t`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamugc.h`
- **Purpose:** Main Steam Workshop UGC query, publish/update, subscription, install, and dependency API.
- **Important symbols/config:** `ISteamUGC`; handles `UGCQueryHandle_t`, `UGCUpdateHandle_t`; query enums (`EUGCQuery`, `EUserUGCList*`), item lifecycle enums (`EItemState`, `EItemUpdateStatus`), callbacks for query/update/install.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h`.
- **Integration role:** Canonical modern Workshop integration layer; supersedes many legacy RemoteStorage Workshop calls.
- **Risks/study notes:** Must release query handles; metadata/tag limits apply. Async-heavy flow requires robust callback orchestration. Distinguish subscription state from install/update state flags.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamuser.h`
- **Purpose:** Core per-user Steam identity/session/auth/voice/ticket/account capability API.
- **Important symbols/config:** `ISteamUser`; auth ticket/session methods, voice capture/decompress, encrypted app tickets, market/duration-control calls; interface `SteamUser021`; numerous connection/auth callbacks.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Foundational identity/auth plumbing used by networking, entitlement checks, commerce flows, and voice transport.
- **Risks/study notes:** Auth/session ticket lifecycle misuse is a major security/logic risk (`GetAuthSessionTicket`/`BeginAuthSession`/`End`/`Cancel`). Voice API requires frequent polling and careful buffer sizing.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamuserstats.h`
- **Purpose:** Stats, achievements, and leaderboard API.
- **Important symbols/config:** `ISteamUserStats`; stat/achievement accessors, leaderboard CRUD/download/upload, global stats/achievement percentages; `LeaderboardEntry_t`; interface `...012`.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h` (for `UGCHandle_t` attachment).
- **Integration role:** Telemetry/progression layer plus ranked systems and related async callbacks.
- **Risks/study notes:** Requires initial `RequestCurrentStats` and periodic `StoreStats`. Leaderboard entry handles are temporary after download callback consumption. Callback ID `+12` is reused by both `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` in this header snapshot; verify platform/ABI expectations.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamutils.h`
- **Purpose:** Misc utility API: timing, app/env state, overlay control, async call polling, text filtering, VR/Big Picture helpers.
- **Important symbols/config:** `ISteamUtils`; `ESteamAPICallFailure`, text input/filter enums, overlay and file signature APIs; interface `SteamUtils010`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Cross-cutting support used by many subsystems for environment queries and callback/result plumbing.
- **Risks/study notes:** Prefer callback dispatch over deprecated `RunFrame`. Text filtering must allocate sufficient UTF-8 output space. Overlay present hints are relevant for event-driven render loops.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/isteamvideo.h`
- **Purpose:** Steam Video integration points (video URL retrieval, broadcasting status, OPF settings).
- **Important symbols/config:** `ISteamVideo`; callbacks `GetVideoURLResult_t`, `GetOPFSettingsResult_t`; interface `STEAMVIDEO_INTERFACE_V002`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Narrow API for video playback metadata and live-broadcast awareness.
- **Risks/study notes:** Mostly async/callback-driven; limited surface but requires callback registration consistency.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_150/matchmakingtypes.h`
- **Purpose:** Shared data types/constants for server browser/matchmaking queries.
- **Important symbols/config:** size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, `EMatchMakingServerResponse`.
- **Dependencies:** `<stdio.h>`, `<string.h>`, optional `NETADR_H`; POSIX `_snprintf` compatibility macro.
- **Integration role:** ABI-stable structs used across matchmaking APIs and query/filter plumbing.
- **Risks/study notes:** Fixed-size C string buffers demand truncation-aware handling. `servernetadr_t::ToString` uses rotating static buffers, which is not thread-safe and can be overwritten by subsequent calls.

