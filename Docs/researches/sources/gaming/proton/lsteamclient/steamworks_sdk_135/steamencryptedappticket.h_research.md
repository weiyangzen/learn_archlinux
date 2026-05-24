# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_135/steamencryptedappticket.h

Source group: `group-018072-6cd6b6a78125`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamugc.h`
- Purpose: Steam Workshop/UGC client interface for querying, publishing, updating, subscribing, and downloading user-generated content.
- Important symbols/configuration: `UGCQueryHandle_t`, `UGCUpdateHandle_t`, invalid handle constants, rich filter/sort enums (`EUGCQuery`, `EUGCMatchingUGCType`, `EUserUGCList*`), item state/progress enums, `SteamUGCDetails_t`, `STEAMUGC_INTERFACE_VERSION007`.
- Dependencies: `isteamclient.h` for core typedefs/enums/callback packing and referenced constants like title/tag buffer limits.
- Integration role: Primary contract for Workshop integration in clients and game servers (query flows + creator/consumer APIs + callback result handling).
- Risks: Handle lifecycle is manual (`ReleaseQueryUGCRequest` required), heavy async surface (`SteamAPICall_t` + callbacks), strict app-id requirements in query builders, buffer-size correctness for string outputs, and deprecated `RequestUGCDetails` still present.
- Study notes: Typical flow is create query -> optional filters -> send -> read per-result fields/statistics/tags/previews -> release handle; update flow is start update -> set fields/content -> submit -> poll `GetItemUpdateProgress`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamunifiedmessages.h`
- Purpose: Low-level binary RPC interface to Steam “unified messages” services.
- Important symbols/configuration: `ClientUnifiedMessageHandle`, `k_InvalidUnifiedMessageHandle`, `SendMethod`/`GetMethodResponseInfo`/`GetMethodResponseData`/`ReleaseMethod`, `SendNotification`, `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`.
- Dependencies: shared Steam types (`EResult`, callback IDs, packing macros) expected from base client headers.
- Integration role: Bridge for non-C++ or service-level integrations that need raw method/notification transport instead of higher-level APIs.
- Risks: Easy to leak handles if `ReleaseMethod` is skipped; response data is polling-based and size-sensitive; method names/payload schemas are opaque and externally defined.
- Study notes: `m_unContext` in callback is the caller correlation token; interface comments explicitly say most products should not need this.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamuser.h`
- Purpose: User/session-facing API for login state, identity, auth tickets, voice, licensing checks, microtxn/store auth URL, and legacy telemetry.
- Important symbols/configuration: `ISteamUser`, `HSteamCall` (legacy), `CallbackMsg_t`, auth flow methods (`GetAuthSessionTicket`/`BeginAuthSession`/`EndAuthSession`), voice methods, `STEAMUSER_INTERFACE_VERSION "SteamUser018"`, many user callbacks.
- Dependencies: `isteamclient.h` types (`CSteamID`, `HSteamUser`, `EResult`, auth enums, app ids).
- Integration role: Core gameplay identity/auth boundary used by networking, anti-cheat/licensing checks, and voice capture/decode.
- Risks: Auth-ticket lifecycle must be paired correctly (`CancelAuthTicket`, `EndAuthSession`), voice data is lossy if not drained regularly, multiple async callbacks must be pumped, and some APIs are platform-conditional (`_PS3`).
- Study notes: `InitiateGameConnection`/`TerminateGameConnection` is a paired handshake; `RequestStoreAuthURL` has explicitly short-lived URL/cookie behavior in comments.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamuserstats.h`
- Purpose: Stats, achievements, leaderboards, current-player count, and global achievement/stat aggregation API.
- Important symbols/configuration: name limits (`k_cchStatNameMax`, leaderboard limits), leaderboard handle types, `LeaderboardEntry_t`, `ISteamUserStats`, callback structs, `STEAMUSERSTATS_INTERFACE_VERSION011`.
- Dependencies: `isteamclient.h` and `isteamremotestorage.h` (UGC attachment types).
- Integration role: Persistent progression and ranking subsystem tied to Steam backend async calls.
- Risks: Must call `RequestCurrentStats` before local stat/achievement reads/writes; `StoreStats` can reject out-of-date/invalid values; leaderboard entry handle lifetime is one-shot after reads; several APIs are async and easy to misuse without callback plumbing.
- Study notes: Header has notable inconsistencies to watch in wrappers: `GlobalStatsReceived_t` and `PS3TrophiesInstalled_t` both use callback `+12`, and final comment says `#endif // ISTEAMUSER_H` although file is `ISTEAMUSERSTATS_H`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamutils.h`
- Purpose: User-independent utility services: timing, locale, image decoding, overlay control, async call status, warning hooks, and platform helpers.
- Important symbols/configuration: `ESteamAPICallFailure`, gamepad text input enums, `SteamAPIWarningMessageHook_t`, `ISteamUtils`, `STEAMUTILS_INTERFACE_VERSION "SteamUtils007"`, utility callbacks.
- Dependencies: `isteamclient.h` for shared enums/types/callback ids.
- Integration role: Cross-cutting support layer used by many interfaces for async result handling and runtime environment signals.
- Risks: `GetAPICallResult` callback-type mismatch returns specific failure mode; overlay-dependent games may need `BOverlayNeedsPresent`; image buffer sizing must match RGBA expectations; callback pumping still required.
- Study notes: `GetServerRealTime` is Unix seconds in PST per comment; `SetWarningMessageHook` provides immediate post-call diagnostics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/isteamvideo.h`
- Purpose: Minimal Steam Video interface for resolving stream URLs and detecting live broadcast upload state.
- Important symbols/configuration: `ISteamVideo`, `GetVideoURL`, `IsBroadcasting`, `STEAMVIDEO_INTERFACE_VERSION_V001`, callbacks `BroadcastUploadStart_t`, `BroadcastUploadStop_t`, `GetVideoURLResult_t`.
- Dependencies: base client header macros/types (`DEFINE_CALLBACK`, `EResult`, `EBroadcastUploadResult`, callback IDs).
- Integration role: Optional media/broadcast integration point separate from gameplay APIs.
- Risks: `GetVideoURL` is callback-driven (no direct return); URL buffer in callback is fixed-size (256); very small API surface means most behavior is implicit in callback/result enums.
- Study notes: Best treated as event-driven state (`upload start/stop`) plus async URL lookup.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/matchmakingtypes.h`
- Purpose: Shared matchmaking/server-browser value types, limits, and lightweight utility classes.
- Important symbols/configuration: server string-size constants, `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- Dependencies: C stdlib headers plus Steam primitive types (`uint*`, `CSteamID`), optional `NETADR_H` integration.
- Integration role: Data model for server list/ping/rules/player query APIs in matchmaking-server interfaces and flat bindings.
- Risks: `servernetadr_t::ToString` uses rotating static buffers (not thread-safe); pervasive fixed-size buffers/`strncpy` truncation semantics; byte-order handling is conditional and easy to misuse.
- Study notes: Distinguishes query vs connection ports; `gameserveritem_t::GetName` falls back to connection address if name unset.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/steam_api.h`
- Purpose: Primary C/C++ Steamworks entrypoint header for init/shutdown, interface getters, callback/call-result infrastructure, and optional version-safe context wiring.
- Important symbols/configuration: `S_API` export macro, `SteamAPI_Init/Shutdown/RunCallbacks`, `SteamXXXX()` accessors, `STEAM_CALLBACK` macros, `CCallback`/`CCallResult` templates, `CSteamAPIContext` under `VERSION_SAFE_STEAM_API_INTERFACES`.
- Dependencies: Aggregates most Steam interface headers; compile flags control exported ABI (`STEAM_API_EXPORTS`, platform macros, version-safe mode).
- Integration role: Central glue layer consumed by game/client modules and wrapper shims.
- Risks: Incorrect callback pumping stalls async system; lifetime bugs if callback helper objects die early; interface version mismatches fail `CSteamAPIContext::Init`; mixed safe/unsafe API modes can fragment integration.
- Study notes: This header defines both ergonomic user API and low-level registration APIs (`SteamAPI_RegisterCallback`, `SteamAPI_RegisterCallResult`) used internally by helper templates.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/steam_api_flat.h`
- Purpose: Auto-generated flat C ABI over Steam interfaces for non-C++ language bindings.
- Important symbols/configuration: Thousands of `SteamAPI_ISteam*_*` exported wrappers, `intptr_t instancePtr` pattern, overload disambiguation via suffixes (e.g., `GetStat`/`GetStat0`), comment explicitly says “do not edit”.
- Dependencies: Relies on all Steam typedefs/enums/class forward declarations being available via include order/build system.
- Integration role: Likely key surface for Proton/lsteamclient thunking and FFI-based consumers.
- Risks: Signature drift vs underlying interface versions can break ABI silently; generated naming conventions are easy to misbind in foreign language layers; extremely large surface increases maintenance/error exposure.
- Study notes: Good reference for “what is actually exported” and for mapping virtual C++ methods to stable C symbols.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/steam_gameserver.h`
- Purpose: Game-server-side bootstrap and accessor layer for Steam GameServer APIs.
- Important symbols/configuration: `EServerMode`, `SteamGameServer_Init*`, server-side `SteamGameServer*()` getters, `SteamGameServer_RunCallbacks`, game-server callback macros, optional `CSteamGameServerAPIContext`.
- Dependencies: `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`, plus version-safe compile mode.
- Integration role: Dedicated-server mirror of client bootstrap, including auth/security mode selection and backend connectivity setup.
- Risks: Misconfigured ports/server mode can break listing/auth/VAC behavior; must perform post-init login (`LogOn`/`LogOnAnonymous`); callback pumping remains mandatory.
- Study notes: In version-safe mode, context init fetches each server interface by explicit version string via `g_pSteamClientGameServer`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/steamclientpublic.h`
- Purpose: Foundational shared public types/enums for Steam client protocol-facing APIs.
- Important symbols/configuration: large `EResult` catalog, auth/voice/chat/account enums, `CSteamID` and `CGameID` packed bitfield implementations, notification/broadcast enums, constants/masks/instance flags.
- Dependencies: `steamtypes.h`, `steamuniverse.h`; optional behavior via compile defines (`VALVE_BIG_ENDIAN`, legacy steam2 structs, crc helpers).
- Integration role: Type/ABI backbone used by nearly all Steam headers in this SDK slice.
- Risks: Bitfield layout + packing + endianness create portability hazards; permissive string parsing APIs (`SetFromString`) may accept ambiguous input; many sentinel IDs/states can be confused with valid values.
- Study notes: `CSteamID::IsValid`/account-type predicates are key for validating IDs before API use; `CGameID` encodes app/mod/shortcut/P2P in a 64-bit tagged layout.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_135/steamencryptedappticket.h`
- Purpose: Utility functions to decrypt and inspect encrypted app tickets from `ISteamUser` ticket APIs.
- Important symbols/configuration: symmetric key length constant `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`; decrypt/validate/read helpers (`BDecryptTicket`, `BIsTicketForApp`, ownership/VAC checks, issue time, steamid extraction).
- Dependencies: includes `steam_api.h` for core types (`AppId_t`, `CSteamID`, `RTime32`).
- Integration role: Post-processing/authentication helper layer for apps validating secure ticket payloads locally.
- Risks: Requires exact key length and correct buffer sizing (`pcubTicketDecrypted` contract); callers must validate app ownership/target app explicitly after decrypt; no include guard in this file fragment increases accidental multi-include fragility.
- Study notes: Recommended sequence is decrypt -> app check -> identity/time/ownership checks -> consume optional user variable data.

