# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_161/steam_api_common.h

Source group: `group-018181-3b6ebcbae0e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamugc.h`
- **Purpose:** Full Steam Workshop/UGC client interface: querying, publishing/updating items, subscriptions/downloads, voting/favorites, dependencies, playtime tracking, EULA/content descriptor APIs.
- **Important symbols/config:**
  - Handles: `UGCQueryHandle_t`, `UGCUpdateHandle_t`, invalid constants.
  - Core data model: `SteamUGCDetails_t`.
  - High-impact enums: `EUGCQuery`, `EUGCMatchingUGCType`, `EItemState`, `EItemUpdateStatus`, `EItemStatistic`, `EItemPreviewType`, `EUGCContentDescriptorID`.
  - Interface/version: `ISteamUGC`, `STEAMUGC_INTERFACE_VERSION020`.
  - Async callbacks/call-results: `SteamUGCQueryCompleted_t`, `CreateItemResult_t`, `SubmitItemUpdateResult_t`, `DownloadItemResult_t`, etc.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h`, many shared Steam typedefs/enums (`PublishedFileId_t`, `EResult`, `AppId_t`, `SteamAPICall_t`).
- **Integration role:** Central workshop surface for both creator and consumer flows; ties into callback dispatch (`STEAM_CALL_RESULT`) and global accessors (`SteamUGC`, `SteamGameServerUGC`).
- **Risks/quirks:**
  - Handle lifecycle: query handles must be released via `ReleaseQueryUGCRequest`.
  - Async-heavy API: easy to misuse ordering/callback handling.
  - Mixed legacy/deprecated paths still present (`RequestUGCDetails`).
  - Signature oddity: `SetAdminQuery( UGCUpdateHandle_t handle, ... )` looks query-related but typed as update handle; verify against upstream SDK usage.
- **Study notes:** Map end-to-end flows separately: (1) query pipeline, (2) item update pipeline, (3) subscribe/download/install state machine.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamuser.h`
- **Purpose:** Per-user identity/session/auth, voice capture/decompression, ticketing, market/account checks, duration-control, and selected legacy connection APIs.
- **Important symbols/config:**
  - Interface/version: `ISteamUser`, `SteamUser023`.
  - Auth primitives: `GetAuthSessionTicket`, `BeginAuthSession`, `EndAuthSession`, `CancelAuthTicket`, `GetAuthTicketForWebApi`.
  - Voice APIs: `StartVoiceRecording`, `GetVoice`, `DecompressVoice`, `GetVoiceOptimalSampleRate`.
  - Key callbacks: `ValidateAuthTicketResponse_t`, `GetAuthSessionTicketResponse_t`, `GetTicketForWebApiResponse_t`, `DurationControl_t`.
- **Dependencies:** `steam_api_common.h` and common Steam types (`CSteamID`, `HAuthTicket`, `EResult`, etc.).
- **Integration role:** Entry point for account/session state and multiplayer auth trust boundaries; couples strongly with server-side validation and callback loop.
- **Risks/quirks:**
  - Multiple deprecated auth connection methods remain; avoid new usage.
  - Ticket scopes differ (`GetAuthSessionTicket` vs Web API ticket); wrong path causes auth failure.
  - Voice API has deprecated “uncompressed” behavior with buffer pitfalls.
- **Study notes:** Keep a strict matrix for ticket type → intended validator; document callback IDs used by your runtime.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamuserstats.h`
- **Purpose:** Stats, achievements, leaderboards, and global aggregated stats.
- **Important symbols/config:**
  - Limits: `k_cchStatNameMax`, `k_cchLeaderboardNameMax`, `k_cLeaderboardDetailsMax`.
  - Handles: `SteamLeaderboard_t`, `SteamLeaderboardEntries_t`.
  - Interface/version: `ISteamUserStats`, `STEAMUSERSTATS_INTERFACE_VERSION013`.
  - Core async results: `LeaderboardFindResult_t`, `LeaderboardScoresDownloaded_t`, `LeaderboardScoreUploaded_t`, `GlobalStatsReceived_t`.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h` (for `UGCHandle_t` in leaderboard entries).
- **Integration role:** Progression/telemetry surface and social competition layer; interacts with friends/users and UGC attachment.
- **Risks/quirks:**
  - Async sequencing required (`RequestUserStats` before user stat reads; leaderboard calls before entry fetch).
  - `GetDownloadedLeaderboardEntry` data lifetime is bounded by downloaded handle usage.
  - Callback ID collision visible: `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both use `+12` in this header; treat as compatibility artifact and verify consumer expectations.
  - End comment typo: `#endif // ISTEAMUSER_H`.
- **Study notes:** Build a small state diagram for leaderboard lifecycle (find → download → iterate → upload/attach UGC).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamutils.h`
- **Purpose:** User-independent runtime utilities (time, locale, images, overlay, async call inspection, text input/filtering, VR/Deck/big picture state, signature checks).
- **Important symbols/config:**
  - Failure enum: `ESteamAPICallFailure`.
  - Text input/filtering enums: `EGamepadTextInputMode`, `EFloatingGamepadTextInputMode`, `ETextFilteringContext`.
  - Interface/version: `ISteamUtils`, `SteamUtils010`.
  - Key callbacks: `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, `FilterTextDictionaryChanged_t`.
- **Dependencies:** `steam_api_common.h`; callback packing macros.
- **Integration role:** Cross-cutting support interface used by many higher-level subsystems (callback plumbing, UI overlays, platform capability checks).
- **Risks/quirks:**
  - Manual polling APIs (`IsAPICallCompleted` etc.) can race with callback-dispatch misuse.
  - Overlay/event-driven render loops need `BOverlayNeedsPresent()` handling.
  - Text filtering requires explicit `InitFilterText`.
- **Study notes:** Separate “pure utility” calls from “callback-driven” calls in wrappers to reduce misuse.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamvideo.h`
- **Purpose:** Steam Video integration (video URL fetch, broadcast state, OPF settings for 360 playback).
- **Important symbols/config:**
  - Interface/version: `ISteamVideo`, `STEAMVIDEO_INTERFACE_V007`.
  - Callbacks: `GetVideoURLResult_t`, `GetOPFSettingsResult_t`, broadcast start/stop callback structs.
- **Dependencies:** `steam_api_common.h`, callback packing and callback macros.
- **Integration role:** Narrow feature interface; likely optional module relative to core game/UGC/user APIs.
- **Risks/quirks:**
  - Mostly async callback-based; callers must register/dispatch correctly.
  - Small fixed buffer in callback URL struct (`m_rgchURL[256]`) implies truncation sensitivity downstream.
- **Study notes:** Verify whether all callback macros used here (`STEAM_CALLBACK_BEGIN`, `STEAM_CALL_BACK`) are consistently defined in this SDK variant.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_161/matchmakingtypes.h`
- **Purpose:** Shared data structures/constants for matchmaking and server browser records.
- **Important symbols/config:**
  - Fixed-size limits for server fields (`k_cbMaxGameServer*`).
  - `MatchMakingKeyValuePair_t` for query filters.
  - `servernetadr_t` (IP/query/connection ports with formatting helpers).
  - `gameserveritem_t` (server metadata snapshot).
- **Dependencies:** C headers `<stdio.h>`, `<string.h>` and Steam typedefs (`CSteamID`, `uint32`, `uint16`).
- **Integration role:** Foundational DTO layer used by matchmaking/server query APIs.
- **Risks/quirks:**
  - `servernetadr_t::ToString` uses static rotating buffers; not thread-safe and pointer becomes stale quickly.
  - `strncpy` truncation behavior in `MatchMakingKeyValuePair_t` and `SetName`.
  - Endianness-conditional IP formatting path can be a portability footgun if assumptions drift.
- **Study notes:** Treat returned address strings as ephemeral; copy immediately if needed.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_161/steam_api.h`
- **Purpose:** Umbrella Steamworks header: aggregates interfaces and provides init/shutdown, restart check, callback dispatch alternatives, and crash-handler hooks.
- **Important symbols/config:**
  - Init result enum: `ESteamAPIInitResult`.
  - Primary lifecycle APIs: `SteamAPI_InitEx`, `SteamAPI_Init`, `SteamAPI_InitFlat`, `SteamAPI_Shutdown`.
  - Manual dispatch APIs: `SteamAPI_ManualDispatch_*`.
  - Inline `SteamAPI_InitEx` builds required interface-version string list.
- **Dependencies:** Includes `steam_api_common.h` plus nearly all `isteam*.h` interface headers.
- **Integration role:** Top-level integration point for application startup and callback model choice.
- **Risks/quirks:**
  - Must choose one callback model: standard callbacks vs manual dispatch; mixing is explicitly disallowed.
  - Interface-version list in `SteamAPI_InitEx` is strict; missing/undefined version macros in build can break init/compile.
- **Study notes:** Decide callback architecture early and enforce via wrapper boundaries.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_161/steam_api_common.h`
- **Purpose:** Minimal common Steamworks foundation: type includes, export macros, callback/call-result infrastructure, and callback runner declarations.
- **Important symbols/config:**
  - Linkage macro `S_API`; private API gating via `STEAM_PRIVATE_API`.
  - Handles/types: `HSteamPipe`, `HSteamUser`, `SteamErrMsg`.
  - Callback framework: `CCallbackBase`, `CCallbackImpl`, `CCallResult`, `CCallback`, `CCallbackManual`.
  - Macros: `STEAM_CALLBACK`, `STEAM_GAMESERVER_CALLBACK`, plus `SteamAPI_RunCallbacks`/`SteamGameServer_RunCallbacks`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, and internal implementation include `steam_api_internal.h`.
- **Integration role:** Core ABI and callback binding contract used by every Steam interface header.
- **Risks/quirks:**
  - Intentional non-virtual destructor in `CCallbackBase` (ABI concern across DLL boundaries); lifecycle discipline matters.
  - Threading note: `SteamAPI_RunCallbacks` can run on multiple threads, so callback handlers must be thread-safe if used that way.
  - `__cdecl` redefinition on non-Windows is compatibility-sensitive.
- **Study notes:** Read this together with `steam_api_internal.h` to understand registration/unregistration behavior and callback ownership.

