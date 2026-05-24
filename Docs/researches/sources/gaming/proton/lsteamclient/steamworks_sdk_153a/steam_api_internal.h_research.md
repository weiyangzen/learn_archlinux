# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_153a/steam_api_internal.h

Source group: `group-018148-ff2debee8b53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `isteamuser.h`
- **Purpose:** Declares `ISteamUser` (interface version `SteamUser021`) for per-user identity/session state, auth tickets, voice capture, entitlement checks, and account security/market/duration-control queries.
- **Important symbols/config:** `GetAuthSessionTicket`/`BeginAuthSession`/`EndAuthSession`; deprecated `InitiateGameConnection_DEPRECATED`; voice pipeline (`StartVoiceRecording`, `GetVoice`, `DecompressVoice`); async call-results via `STEAM_CALL_RESULT`; callback structs keyed from `k_iSteamUserCallbacks + N`.
- **Dependencies:** `steam_api_common.h` types/macros (`CSteamID`, `SteamAPICall_t`, packing macros, callback base IDs, accessor macros).
- **Integration role:** Core client-auth and user-state API surface used by game/runtime code; `SteamUser()` accessor binds to active user pipe/session.
- **Risks:** Deprecated auth APIs still present; voice “uncompressed” path is explicitly legacy and easy to misuse; several flows are async and require callback handling correctness; duration-control behavior is region/policy-sensitive.
- **Study notes:** Focus first on modern auth-ticket lifecycle + `ValidateAuthTicketResponse_t`; then map callback IDs to handlers; treat deprecated methods as compatibility only.

## `isteamuserstats.h`
- **Purpose:** Declares `ISteamUserStats` (version `STEAMUSERSTATS_INTERFACE_VERSION012`) for stats, achievements, leaderboards, global stats, and related async callbacks.
- **Important symbols/config:** Stat name limits (`k_cchStatNameMax`, leaderboard limits); leaderboard enums (`ELeaderboard*`); `RequestCurrentStats` + `StoreStats` lifecycle; leaderboard find/download/upload handles and result structs.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h` (UGC handles for leaderboard attachments).
- **Integration role:** Game telemetry/progression surface; ties gameplay events to persisted stats/achievements and community leaderboard data.
- **Risks:** Heavy async usage with many result types; stale remote-user stats unless explicitly refreshed; one-shot leaderboard entry handle lifetime after iteration; callback ID collision in this header (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`) is a notable compatibility hazard.
- **Study notes:** Build a strict call/callback state machine for stats and leaderboard flows; verify callback ID expectations against actual runtime/sdk branch.

## `isteamutils.h`
- **Purpose:** Declares `ISteamUtils` (version `SteamUtils010`) for process/runtime utilities: time/country/image helpers, async call polling, overlay, input dialogs, VR/Deck/China flags, text filtering, connectivity.
- **Important symbols/config:** `ESteamAPICallFailure`, gamepad input enums, `ETextFilteringContext`; `IsAPICallCompleted`/`GetAPICallResult`; overlay controls and callbacks (`GamepadTextInputDismissed_t`, `FloatingGamepadTextInputDismissed_t`).
- **Dependencies:** `steam_api_common.h`; callback pack macros.
- **Integration role:** Shared utility plane for both user and gameserver clients (`SteamUtils()` and `SteamGameServerUtils()` accessors).
- **Risks:** Manual async polling can mismatch callback types; overlay present requirements can break event-driven render loops; text filter requires init and may be passthrough by locale availability.
- **Study notes:** Distinguish callback-driven vs direct poll usage; document which calls are client-only vs game-server usable.

## `isteamvideo.h`
- **Purpose:** Declares `ISteamVideo` (version `STEAMVIDEO_INTERFACE_V002`) for Steam video URL retrieval, broadcast status, and OPF settings for 360 playback.
- **Important symbols/config:** `GetVideoURL`, `IsBroadcasting`, `GetOPFSettings`/`GetOPFStringForApp`; callbacks `GetVideoURLResult_t` and `GetOPFSettingsResult_t`.
- **Dependencies:** `steam_api_common.h`, callback macros (`STEAM_CALLBACK_BEGIN/END`).
- **Integration role:** Narrow feature interface for video playback/broadcast-related integration.
- **Risks:** URL/settings retrieval is asynchronous and callback-dependent; fixed-size callback URL buffer (`256`) implies truncation awareness.
- **Study notes:** Treat as optional subsystem; verify whether consumer code actually subscribes to the two callback IDs.

## `matchmakingtypes.h`
- **Purpose:** Defines shared matchmaking/server-browser data types and constants (filters, server address object, server item payload).
- **Important symbols/config:** Size constants for server metadata fields; `MatchMakingKeyValuePair_t`; `EMatchMakingServerResponse`; `servernetadr_t`; `gameserveritem_t`.
- **Dependencies:** C stdlib headers, platform guards (`_snprintf` mapping on POSIX), optional `NETADR_H`.
- **Integration role:** ABI-stable struct/class payloads passed through matchmaking/server-list APIs and flat wrappers.
- **Risks:** `servernetadr_t::ToString` uses rotating static buffers (not thread-safe/reentrant); extensive fixed-size C strings risk truncation; endian-conditional formatting can be fragile.
- **Study notes:** Pay attention to lifetime/threading of returned address strings and to UTF-8 byte-size limits (bytes, not chars).

## `steam_api.h`
- **Purpose:** Umbrella include for all Steam interfaces plus high-level lifecycle APIs (`Init`, `Shutdown`, callbacks, manual dispatch, crash handling).
- **Important symbols/config:** `SteamAPI_Init`, `SteamAPI_RestartAppIfNecessary`, `SteamAPI_RunCallbacks`; manual dispatch family (`SteamAPI_ManualDispatch_*`); optional breakpad hooks.
- **Dependencies:** Pulls nearly all interface headers; relies on `steam_api_common.h` macros/types.
- **Integration role:** Primary integration entrypoint for games; establishes initialization and callback-dispatch contract.
- **Risks:** Mixing manual dispatch with `SteamAPI_RunCallbacks`/`CCallback` patterns is explicitly unsupported; broad include increases compile coupling.
- **Study notes:** For architecture docs, separate “init/shutdown contract” from “event dispatch mode choice” as a first-class design decision.

## `steam_api_common.h`
- **Purpose:** Minimal shared Steamworks include defining linkage macros, callback/call-result helper classes/macros, and callback dispatch APIs.
- **Important symbols/config:** `S_API` export/import logic; `STEAM_PRIVATE_API`; `CCallbackBase`, `CCallback`, `CCallResult`, `STEAM_CALLBACK` macros; `SteamAPI_RunCallbacks` and gameserver variant.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, plus `steam_api_internal.h` for implementation details/macros.
- **Integration role:** Core ABI and callback framework used by every interface header.
- **Risks:** Cross-DLL ABI sensitivity (non-virtual destructors by design); callback registration lifetime bugs can cause dangling handlers; compile-time macro conditions (`STEAM_API_EXPORTS`, platform defines) alter visibility/layout behavior.
- **Study notes:** Understand this file before interface-specific work; most runtime behavior confusion originates in callback registration/dispatch semantics here.

## `steam_api_flat.h`
- **Purpose:** Auto-generated C-style “flat” API exposing Steam interfaces/functions for non-C++ bindings; includes versioned accessors and per-method wrappers.
- **Important symbols/config:** `uint64_steamid`/`uint64_gameid` aliases; exported `SteamAPI_ISteam*_*` wrappers; versioned accessor functions (`SteamAPI_SteamUser_v021`, etc.); wrappers for helper types (`servernetadr_t`, `gameserveritem_t`, networking structs).
- **Dependencies:** `steam/steam_api.h`, `steam/isteamgameserver.h`, `steam/isteamgameserverstats.h`.
- **Integration role:** Interop layer for FFI (Rust/C#/Go/etc.) and ABI-stable dynamic linking without C++ name mangling/templates.
- **Risks:** Large generated surface can drift from interface versions; consumers must match header and runtime DLL versions; pointer ownership/lifetime remains API-specific and easy to misuse across language boundaries.
- **Study notes:** Treat as generated artifact; when auditing behavior, trace wrapper back to canonical C++ interface declaration.

## `steam_api_internal.h`
- **Purpose:** Internal SDK plumbing for interface lookup/accessor macros, callback registration internals, callback ID namespaces, and context classes.
- **Important symbols/config:** `SteamInternal_FindOrCreate*Interface`; `STEAM_DEFINE_INTERFACE_ACCESSOR` macro family; `_STEAM_CALLBACK_*` macro machinery; `CallbackMsg_t` for manual dispatch; callback base ID ranges (`k_iSteam*Callbacks`).
- **Dependencies:** Included only through `steam_api_common.h`; uses `string.h` and platform/compiler guards.
- **Integration role:** Hidden infrastructure enabling global accessors and callback dispatch abstractions used by public headers.
- **Risks:** Macro-heavy implementation is brittle to misuse and hard to debug; callback ID collisions across interfaces would be catastrophic; manual dispatch consumers must obey `FreeLastCallback` contract.
- **Study notes:** Useful for understanding how accessor version-safety and callback auto-registration actually work; avoid direct dependency in application code.

