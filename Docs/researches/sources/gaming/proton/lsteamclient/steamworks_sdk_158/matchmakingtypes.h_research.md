# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_158/matchmakingtypes.h

Source group: `group-018168-04c2e860120c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamuser.h`
- **Purpose:** Declares `ISteamUser` client-user interface: login state, identity, auth tickets/sessions, voice capture, phone/2FA/market eligibility, duration-control, and related callbacks.
- **Important symbols/config:** `STEAMUSER_INTERFACE_VERSION "SteamUser023"`, auth APIs (`GetAuthSessionTicket`, `BeginAuthSession`, `GetTicketForWebApi`), deprecated auth path (`InitiateGameConnection_DEPRECATED`), voice APIs (`GetAvailableVoice`, `GetVoice`, `DecompressVoice`), duration control (`GetDurationControl`, `BSetDurationControlOnlineState`), callback structs (`ValidateAuthTicketResponse_t`, `DurationControl_t`, etc.).
- **Dependencies:** `steam_api_common.h` types/macros (`CSteamID`, `SteamAPICall_t`, `STEAM_CALL_RESULT`, callback packing macros, enums like `EResult`).
- **Integration role:** Core user/auth surface used by game client and wrappers; interacts with server-side auth validation and drives async callback handling via Steam callback pump.
- **Risks:** Heavy async/stateful flows (ticket lifecycle, session begin/end/cancel) can leak/invalid sessions if misordered; deprecated methods still present can cause compatibility debt; voice API has subtle buffer/timing behavior.
- **Study notes:** Focus on ticket lifecycles, callback IDs, and migration from deprecated game-connection auth to `BeginAuthSession` model.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamuserstats.h`
- **Purpose:** Defines stats/achievements/leaderboards/global-stats interface for current user and friends.
- **Important symbols/config:** Name limits (`k_cchStatNameMax`, `k_cchLeaderboardNameMax`), leaderboard handles/types (`SteamLeaderboard_t`, `LeaderboardEntry_t`), async methods (`FindOrCreateLeaderboard`, `DownloadLeaderboardEntries`, `UploadLeaderboardScore`), callback structs (`UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, etc.), interface version `STEAMUSERSTATS_INTERFACE_VERSION012`.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h` (UGC handles attached to leaderboard entries), callback packing macros and Steam ID/game ID types.
- **Integration role:** Primary progression/telemetry contract between game and Steam backend; often used together with overlay/UI and remote storage/UGC.
- **Risks:** Async ordering and stale cache concerns (`RequestCurrentStats`/`StoreStats` contract); leaderboard entry handles become invalid after consumption; possible callback-ID collision in snippet (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`), which is a compatibility hazard if not version-gated.
- **Study notes:** Map each async call to expected callback/result type and validate lifecycle assumptions around stat sync and leaderboard entry consumption.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamutils.h`
- **Purpose:** Utility interface independent of specific user content: timing, overlay, API-call polling, platform/device mode, text input/filtering, VR/Deck/China checks.
- **Important symbols/config:** `ESteamAPICallFailure`, text input enums (`EGamepadTextInputMode`, `EFloatingGamepadTextInputMode`), text filtering context (`ETextFilteringContext`), `STEAMUTILS_INTERFACE_VERSION "SteamUtils010"`, callbacks like `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`.
- **Dependencies:** `steam_api_common.h` for callbacks, types, accessors; shared enums/types from Steam client public headers.
- **Integration role:** Cross-cutting runtime service used by most subsystems for async call plumbing, overlay behavior, locale/timing, and platform-specific UX.
- **Risks:** Overlay/event-loop coupling (`BOverlayNeedsPresent`) can break UI if ignored in event-driven renderers; text filtering depends on initialization/language availability; wrong callback type in `GetAPICallResult` causes explicit mismatch failures.
- **Study notes:** Treat this as runtime glue; verify how the host loop drives callback dispatch and overlay presents.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_158/isteamvideo.h`
- **Purpose:** Minimal Steam Video interface for stream URLs, broadcasting status, and OPF settings for 360 video playback.
- **Important symbols/config:** `ISteamVideo` methods (`GetVideoURL`, `IsBroadcasting`, `GetOPFSettings`, `GetOPFStringForApp`), callbacks `GetVideoURLResult_t`, `GetOPFSettingsResult_t`, interface version `STEAMVIDEO_INTERFACE_V002`.
- **Dependencies:** `steam_api_common.h`, callback macros/packing.
- **Integration role:** Niche media/broadcast subsystem; consumed by clients needing Steam-hosted video metadata or broadcast state.
- **Risks:** Mostly async fire-and-callback patterns; small callback payload buffers (URL buffer lengths fixed in struct definitions) require careful consumption.
- **Study notes:** Compare with flat API (`steam_api_flat.h`) where extra timeline methods appear, indicating version drift/extensions beyond this C++ header.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_158/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser data types and limits.
- **Important symbols/config:** String-size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, response enum `EMatchMakingServerResponse`, network address wrapper `servernetadr_t`, server descriptor `gameserveritem_t`.
- **Dependencies:** C runtime headers (`stdio.h`, `string.h`), Steam scalar types (`uint16`, `uint32`, `CSteamID`) from included Steam type chain.
- **Integration role:** Common ABI structs used across matchmaking server list, ping, rules, and flat API wrapper functions.
- **Risks:** Uses fixed-size C buffers and `strncpy`; truncation is intentional but easy to mishandle upstream; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe/reentrant).
- **Study notes:** This file is ABI-sensitive; constants and field order are compatibility-critical.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_158/steam_api.h`
- **Purpose:** Aggregator header for all Steam C++ interfaces plus init/shutdown/callback-dispatch APIs.
- **Important symbols/config:** Init APIs (`SteamAPI_InitEx`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`), restart/shutdown/memory helpers, manual dispatch API (`SteamAPI_ManualDispatch_*`), `ESteamAPIInitResult`, version-string bundle used to validate interface compatibility.
- **Dependencies:** Includes nearly all `isteam*.h` interfaces; relies on `steam_api_common.h` and exported C symbols from Steam runtime.
- **Integration role:** Entry point used by applications and wrappers to bootstrap Steam runtime and access global interface accessors.
- **Risks:** Mixing manual dispatch with regular callback helpers is explicitly unsupported; interface-version mismatch can break init; conditional platform blocks can hide interfaces on iOS/Android.
- **Study notes:** Important for understanding startup contract and interface version negotiation across SDK/runtime combinations.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_158/steam_api_common.h`
- **Purpose:** Minimal shared foundation for any Steam interface/callback use.
- **Important symbols/config:** linkage macro `S_API`, `STEAM_PRIVATE_API`, base handles (`HSteamPipe`, `HSteamUser`), error buffer (`SteamErrMsg`), callback registration/dispatch macros (`STEAM_CALLBACK`, `STEAM_GAMESERVER_CALLBACK`), helper classes (`CCallbackBase`, `CCallResult`, `CCallback`, `CCallbackManual`), dispatch functions (`SteamAPI_RunCallbacks`, `SteamGameServer_RunCallbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, and `steam_api_internal.h` for template implementations.
- **Integration role:** ABI and callback infrastructure layer underpinning all higher-level Steam headers.
- **Risks:** Cross-DLL virtual-interface constraints (no virtual destructor in base) require strict lifetime discipline; callback threading behavior can surprise callers if callbacks are pumped from multiple threads.
- **Study notes:** Central file for understanding callback mechanics, registration flags, and C/C++ ABI boundaries.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_158/steam_api_flat.h`
- **Purpose:** Auto-generated C-style “flat” API exposing Steam interfaces for non-C++ bindings and ABI-stable interop.
- **Important symbols/config:** Versioned accessors (`SteamAPI_SteamUser_v023`, etc.), one-function-per-method wrappers (`SteamAPI_ISteamUser_*`, `SteamAPI_ISteamUtils_*`, ...), typedef bridges (`uint64_steamid`, `uint64_gameid`), flat helpers for structs (`SteamAPI_servernetadr_t_*`, `SteamAPI_gameserveritem_t_*`).
- **Dependencies:** Includes `steam/steam_api.h`, `steam/isteamgameserver.h`, `steam/isteamgameserverstats.h`; mirrors many types/enums from C++ SDK.
- **Integration role:** Key bridge for language bindings and shims (like Proton/lsteamclient scenarios) that avoid direct C++ vtable coupling.
- **Risks:** Large generated surface can drift from C++ headers (e.g., extra ISteamVideo timeline methods present here); strict version/accessor matching is required to avoid ABI mismatches.
- **Study notes:** Treat as generated contract, not hand-edited source of truth; verify wrapper completeness/consistency against corresponding interface version macros.

