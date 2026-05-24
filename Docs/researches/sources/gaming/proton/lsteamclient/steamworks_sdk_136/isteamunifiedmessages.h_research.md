# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamunifiedmessages.h

Source group: `group-018078-81c206214439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [isteamugc.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamugc.h)
- **Purpose:** Defines `ISteamUGC` for Steam Workshop-style UGC query, creation, update, subscription, download, and moderation-related access.
- **Important symbols/config:** `UGCQueryHandle_t`, `UGCUpdateHandle_t`, `SteamUGCDetails_t`, enums like `EUGCMatchingUGCType`, `EUGCQuery`, `EItemState`, `EItemUpdateStatus`; interface version `STEAMUGC_INTERFACE_VERSION007`; callback structs `SteamUGCQueryCompleted_t`, `CreateItemResult_t`, `SubmitItemUpdateResult_t`, etc.
- **Dependencies:** `isteamclient.h` for core Steam typedefs/macros (`SteamAPICall_t`, `CALL_RESULT`, packing config, `PublishedFileId_t`, `EResult`, constants).
- **Integration role:** Core client-side UGC surface used by games/tools to discover workshop items, mutate item metadata/content, and manage install lifecycle on disk.
- **Risks:** Manual handle lifecycle (`ReleaseQueryUGCRequest`) is easy to leak; async-heavy API can be misused without callback wiring; bitmask-like `EItemState` can be misinterpreted as enum scalar; deprecated `RequestUGCDetails` still exposed.
- **Study notes:** Track query flow (`Create*Query` -> options -> `SendQueryUGCRequest` -> `GetQuery*` -> release) and update flow (`StartItemUpdate` -> setters -> `SubmitItemUpdate` -> progress polling).

### [isteamunifiedmessages.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamunifiedmessages.h)
- **Purpose:** Thin binary RPC interface (`ISteamUnifiedMessages`) for service-method calls and notifications through Steam client transport.
- **Important symbols/config:** `ClientUnifiedMessageHandle`, `k_InvalidUnifiedMessageHandle`, `SendMethod`, `GetMethodResponseInfo/Data`, `ReleaseMethod`; callback `SteamUnifiedMessagesSendMethodResult_t`; version `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`.
- **Dependencies:** Relies on Steam core types (`EResult`, callback constants, packing rules from `isteamclient.h` include chain).
- **Integration role:** Mostly low-level bridge for non-C++ or generated bindings that need direct serialized message exchange.
- **Risks:** Buffer-size and serialization contract correctness is fully caller-managed; forgetting `ReleaseMethod` leaks response resources; async completion required before reading response.
- **Study notes:** Treat this as transport primitive, not domain API; map service method names and payload schemas externally.

### [isteamuser.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamuser.h)
- **Purpose:** User identity/session/auth/voice/account-level APIs for client context.
- **Important symbols/config:** `ISteamUser`, `CallbackMsg_t`, `HSteamCall`; auth APIs (`GetAuthSessionTicket`, `BeginAuthSession`, `ValidateAuthTicketResponse_t`), voice APIs (`GetVoice`, `DecompressVoice`), purchase/browser auth (`RequestStoreAuthURL`); interface `SteamUser018`.
- **Dependencies:** `isteamclient.h` provides base types (`CSteamID`, `AppId_t`, `SteamAPICall_t`, auth enums/results, callback ids/macros).
- **Integration role:** Foundational identity and trust plane used by multiplayer handshake, entitlement checks, and user state in most Steam-enabled titles.
- **Risks:** Auth tickets have lifecycle edge cases (cancel/end session ordering); voice buffers and sample-rate expectations are easy to misuse; many methods are async and callback-dependent.
- **Study notes:** Separate mentally into domains: connection state, game-server auth handshake, voice capture/codec, licenses, commerce URL auth.

### [isteamuserstats.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamuserstats.h)
- **Purpose:** Stats, achievements, leaderboards, and global stat aggregation interface.
- **Important symbols/config:** `ISteamUserStats`, `SteamLeaderboard_t`, `LeaderboardEntry_t`, enums for sort/display/upload methods; constants `k_cchStatNameMax`, `k_cLeaderboardDetailsMax`; version `STEAMUSERSTATS_INTERFACE_VERSION011`.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (UGC attachment to leaderboards).
- **Integration role:** Gameplay telemetry persistence layer plus community ranking/achievement exposure; heavily async via call results and callbacks.
- **Risks:** Requires strict call order (`RequestCurrentStats` before get/set/store); leaderboard entry handles are transient; notable header inconsistency: `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both use callback id `+12` (potential collision concern in this SDK snapshot).
- **Study notes:** Distinguish local user stats, friend stats (`RequestUserStats`), leaderboard flows, and global aggregates (`RequestGlobalStats`/history APIs).

### [isteamutils.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamutils.h)
- **Purpose:** Misc process-level utility APIs (time, region, images, overlay, async call polling, diagnostics).
- **Important symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, gamepad text input enums, warning hook type, `CheckFileSignature`; version `SteamUtils007`.
- **Dependencies:** `isteamclient.h` base types and callback constants.
- **Integration role:** Shared utility dependency across many higher-level Steam systems for callback handling and runtime environment data.
- **Risks:** Mixing polling (`IsAPICallCompleted`) and callback dispatch can create race/confusion; overlay-present requirements can be missed in event-driven render loops; country/time values are Steam-side semantics (e.g., server real time in PST comment context).
- **Study notes:** Pair this with `steam_api.h` callback pump mechanics (`SteamAPI_RunCallbacks`) when tracing async behavior.

### [isteamvideo.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamvideo.h)
- **Purpose:** Minimal Steam Video/Broadcast interface.
- **Important symbols/config:** `ISteamVideo::GetVideoURL`, `IsBroadcasting`; callbacks `BroadcastUploadStart_t`, `BroadcastUploadStop_t`, `GetVideoURLResult_t`; version `STEAMVIDEO_INTERFACE_V001`.
- **Dependencies:** `isteamclient.h` for callback macro system/types.
- **Integration role:** Optional feature surface for live broadcast status and app-video URL retrieval.
- **Risks:** Very callback-driven with little immediate return data; low abstraction means caller must synchronize UI/state on callbacks.
- **Study notes:** Small surface area; easiest to understand by tracing callback IDs in the global callback dispatch system.

### [matchmakingtypes.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/matchmakingtypes.h)
- **Purpose:** Shared matchmaking/server-browser data types and utility classes.
- **Important symbols/config:** server string size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, `EMatchMakingServerResponse`.
- **Dependencies:** C std headers (`stdio.h`, `string.h`), Steam base numeric/ID types from broader include context, optional `NETADR_H`.
- **Integration role:** Value-object layer used by server query APIs and flat wrappers; encapsulates IP/port formatting and server metadata payload.
- **Risks:** Uses static rotating buffers in `servernetadr_t::ToString` (not thread-safe/reentrant); fixed-size char arrays risk truncation; comments warn changing field sizes breaks compatibility.
- **Study notes:** Important for ABI compatibility and language bindings because these structs/classes are passed through many matchmaking interfaces.

### [steam_api.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/steam_api.h)
- **Purpose:** Main C/C++ Steam client entrypoint header: init/shutdown, interface getters, callback/call-result framework.
- **Important symbols/config:** `SteamAPI_Init`, `SteamAPI_RunCallbacks`, interface accessors (`SteamUser`, `SteamUGC`, etc.), callback helpers (`STEAM_CALLBACK`, `CCallback`, `CCallResult`), optional `VERSION_SAFE_STEAM_API_INTERFACES`.
- **Dependencies:** Aggregates most interface headers (`isteamuser.h`, `isteamugc.h`, etc.); macro ABI controls for exports/imports.
- **Integration role:** Central glue that all Steam-enabled modules compile against; governs callback delivery model and interface version binding.
- **Risks:** Callback threading expectations can be misunderstood (`RunCallbacks` multithread-safe call-in but handlers may run on any thread); version-safe vs non-version-safe modes can diverge across modules; destructor/unregister behavior requires careful object lifetime management.
- **Study notes:** This file is the best starting point to map how higher-level interfaces are obtained and how async completion is delivered.

### [steam_api_flat.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/steam_api_flat.h)
- **Purpose:** Auto-generated flat C ABI for non-C++ bindings and FFI usage.
- **Important symbols/config:** Massive list of `SteamAPI_ISteam*_*` functions, primitive typedefs, exported callback constants, mirrored handle types.
- **Dependencies:** Generated against many C++ interface headers; assumes external definitions for enums/classes referenced in signatures.
- **Integration role:** Interop bridge layer used by languages/runtime bindings where vtable-based C++ interfaces are inconvenient.
- **Risks:** Header quality quirks in snapshot (duplicate typedefs like `uint8`, duplicated `compile_time_assert_type`) may trigger compiler warnings/errors depending on build flags; some signatures expose C++ class types (`class CSteamID`) reducing pure-C portability.
- **Study notes:** Use as ABI map, but verify generated consistency against the target Steam SDK/toolchain before binding generation.

### [steam_gameserver.h](/home/sansha/Github/learn_archlinux/sources/gaming/proton/lsteamclient/steamworks_sdk_136/steam_gameserver.h)
- **Purpose:** Dedicated game-server bootstrap and server-side interface access wrapper.
- **Important symbols/config:** `EServerMode`, `SteamGameServer_Init*`, server interface getters (`SteamGameServer`, `SteamGameServerStats`, `SteamGameServerUGC`), `SteamGameServer_RunCallbacks`, gameserver callback macros.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`; relies on same callback infrastructure.
- **Integration role:** Parallel entrypoint to client API for authoritative server processes (auth, listing, VAC mode, callbacks).
- **Risks:** Incorrect init mode/ports can break listing/auth behavior; callback registration has separate game-server path and flags; version-safe context requires correct `g_pSteamClientGameServer` lifecycle.
- **Study notes:** Compare with `steam_api.h` to understand client vs server runtime separation and shared callback mechanics.

