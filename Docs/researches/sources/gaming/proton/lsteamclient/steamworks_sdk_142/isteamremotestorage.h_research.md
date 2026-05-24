# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamremotestorage.h

Source group: `group-018099-4205d49dcce6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamremotestorage.h`
- **Purpose:** Defines `ISteamRemoteStorage` for Steam Cloud files, legacy Workshop publishing, UGC download/read, and related callbacks.
- **Important symbols/configuration:** Size limits (`k_unMaxCloudFileChunkSize`), handle typedefs/invalid sentinels (`UGCHandle_t`, `PublishedFileId_t`, `UGCFileWriteStreamHandle_t`), platform and Workshop enums, `EUGCReadAction`, interface version `STEAMREMOTESTORAGE_INTERFACE_VERSION014`.
- **Dependencies:** Requires `isteamclient.h` macros/types (`CALL_RESULT`, packing macros, `EResult`, `AppId_t`, `CSteamID`).
- **Integration role:** Core persistence surface for saves/cloud sync and an older Workshop pipeline; many other APIs reuse its UGC/workshop types.
- **Risks:** Filename normalization to lowercase can surprise callers; strict chunking/large-file behavior in `UGCRead`; heavy async/callback reliance; ABI sensitivity from explicit packing and callback IDs; PS3-only codepaths complicate portability.
- **Study notes:** Group methods by lifecycle: local file ops, streaming writes, cloud state, UGC download/read, workshop publish/update, then callback structs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamscreenshots.h`
- **Purpose:** Defines `ISteamScreenshots` for writing/adding screenshots and tagging users/workshop items.
- **Important symbols/configuration:** Tag limits (`k_nScreenshotMaxTaggedUsers`, `k_nScreenshotMaxTaggedPublishedFiles`), thumbnail width requirement (`k_ScreenshotThumbWidth`), `EVRScreenshotType`, `ScreenshotHandle`, interface `STEAMSCREENSHOTS_INTERFACE_VERSION003`.
- **Dependencies:** Uses shared Steam SDK base types/macros from `isteamclient.h` and workshop ID type usage in tagging calls.
- **Integration role:** Bridges in-game capture flow with Steam overlay/library and optional VR screenshot variants.
- **Risks:** Hooking mode changes ownership of screenshot capture flow (`HookScreenshots`); thumbnail dimension constraint can cause add failures; handle lifetime is process-bound.
- **Study notes:** Treat `ScreenshotRequested_t` as input trigger and `ScreenshotReady_t` as completion signal for tagging.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamugc.h`
- **Purpose:** Main Workshop/UGC interface (`ISteamUGC`) for querying, publishing/updating items, subscriptions, downloads, playtime tracking, and dependencies.
- **Important symbols/configuration:** Query/update handles (`UGCQueryHandle_t`, `UGCUpdateHandle_t`), rich enums for query/sort/type/state/stats/preview, `SteamUGCDetails_t`, interface version `STEAMUGC_INTERFACE_VERSION010`.
- **Dependencies:** Includes `isteamclient.h` but also uses many workshop/cloud symbols shared with remote-storage-era types.
- **Integration role:** Newer, broader replacement path for much legacy Workshop functionality; consumer and creator flows coexist in one interface.
- **Risks:** Query handle lifecycle must end with `ReleaseQueryUGCRequest`; async call-result heavy API; item update pipeline has many failure points (content paths, preview limits, visibility/tags); include-order/type coupling is easy to break in custom wrappers.
- **Study notes:** Read in layers: query builder/options, query result extraction, creator update pipeline, then consumer/subscription/download lifecycle.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamuser.h`
- **Purpose:** User identity/session/auth/voice/account capability interface (`ISteamUser`).
- **Important symbols/configuration:** `CallbackMsg_t`, auth/session ticket APIs, game connection handshake APIs, voice capture/decompress APIs, phone/2FA checks, interface `SteamUser019`.
- **Dependencies:** `isteamclient.h` for core types/enums (`CSteamID`, `HAuthTicket`, `EResult`, callback IDs/macros).
- **Integration role:** Foundational identity/auth layer consumed by networking, ownership checks, secure multiplayer validation, and account-gated UX.
- **Risks:** Auth ticket lifecycle misuse (`GetAuthSessionTicket`/`BeginAuthSession`/`Cancel`/`End`) can cause invalid sessions; voice API deprecated/uncompressed caveats are easy to misuse; many flows rely on callbacks for correctness.
- **Study notes:** Separate mental models: client↔server game auth, peer auth sessions, and app-ticket/store-auth flows.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamuserstats.h`
- **Purpose:** Stats, achievements, leaderboards, and global stats interface (`ISteamUserStats`).
- **Important symbols/configuration:** Stat name/leaderboard limits, `LeaderboardEntry_t`, leaderboard query/upload methods, global stat/history calls, interface `STEAMUSERSTATS_INTERFACE_VERSION011`.
- **Dependencies:** `isteamclient.h` plus `isteamremotestorage.h` (for `UGCHandle_t` attachment in leaderboard entries).
- **Integration role:** Primary progression/telemetry API for per-user and social competitive features.
- **Risks:** Async sequencing (request before read) is strict; `StoreStats` rejection behavior requires re-sync logic; leaderboard handles/entries are transient; callback ID collision risk exists in this header (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both use `+12`).
- **Study notes:** Track three domains separately: local stats/achievements, leaderboard async workflows, global aggregated stats/history.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamutils.h`
- **Purpose:** Cross-cutting utility interface (`ISteamUtils`) for timing, locale, overlay, async-call status, platform/UI helpers, and signature checks.
- **Important symbols/configuration:** `ESteamAPICallFailure`, Big Picture text input enums, warning hook typedef, interface `SteamUtils009`, utility callbacks (`SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, etc.).
- **Dependencies:** `isteamclient.h` for shared API types and callback plumbing.
- **Integration role:** Used by nearly all higher-level systems for runtime environment checks and async call polling/debugging support.
- **Risks:** `RunFrame` is deprecated; callback thread behavior depends on callback pump usage; overlay present requirements can break event-driven render loops; API-call result type mismatches produce hard-to-debug failures.
- **Study notes:** Pair each async call with `IsAPICallCompleted`/`GetAPICallResult` semantics and expected callback ID/type.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamvideo.h`
- **Purpose:** Minimal Steam Video interface (`ISteamVideo`) for video URL retrieval, broadcast state, and OPF settings.
- **Important symbols/configuration:** Methods `GetVideoURL`, `IsBroadcasting`, OPF methods; callbacks via `DEFINE_CALLBACK` macros; interface `STEAMVIDEO_INTERFACE_V002`.
- **Dependencies:** `isteamclient.h` callback/type system and packing macros.
- **Integration role:** Optional media/broadcast integration surface; much smaller API than other Steam modules.
- **Risks:** Callback-macro-defined structs can be opaque to nonstandard tooling; async behavior is callback-driven without rich result handles.
- **Study notes:** Follow callback IDs (`k_iClientVideoCallbacks + ...`) to map request/response behavior.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/matchmakingtypes.h`
- **Purpose:** Shared data model/types for server browser and matchmaking server query APIs.
- **Important symbols/configuration:** Fixed-size server field constants, `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, response enum `EMatchMakingServerResponse`.
- **Dependencies:** C headers (`stdio.h`, `string.h`) and Steam scalar/id types expected from broader SDK include context.
- **Integration role:** DTO layer passed through matchmaking server-query interfaces; reused by wrappers/bindings.
- **Risks:** Legacy C-string handling (`strncpy`, fixed buffers) risks truncation/silent clipping; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe/reentrant); endian-sensitive IP formatting.
- **Study notes:** Understand distinction between query port vs connection port and how default server naming falls back to address string.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/steam_api.h`
- **Purpose:** Public top-level Steamworks entry header: init/shutdown, global accessors, callback/call-result helper templates, and API registration plumbing.
- **Important symbols/configuration:** Export macro `S_API`, process lifecycle funcs (`SteamAPI_Init`, `Shutdown`, `RunCallbacks`), accessor set (`SteamUser()`, `SteamUGC()`, etc.), `CSteamAPIContext` (deprecated), callback macros/classes (`STEAM_CALLBACK`, `CCallResult`, `CCallback`).
- **Dependencies:** Aggregates almost all `isteam*.h` interfaces; includes `steam_api_internal.h` for inline/template internals.
- **Integration role:** Central include and bootstrap surface for game-side Steam integration.
- **Risks:** Docs explicitly warn not to cache interface pointers across modules/versions; callback dispatch thread model can introduce racey behavior if run from many threads; template/macro ABI assumptions are sensitive.
- **Study notes:** Start from startup path (`SteamAPI_Init` + accessors + callback pump) before reading helper templates.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/steam_api_flat.h`
- **Purpose:** Auto-generated flattened API for bindings/interop, exposing per-method exported entry points (`SteamAPI_ISteamX_Method`).
- **Important symbols/configuration:** Massive typedef block, callback ID constants, and one flat function per interface method; marked “auto-generated, do not edit.”
- **Dependencies:** Declares signatures referencing many Steam enums/structs/classes from the broader SDK type universe.
- **Integration role:** Primary FFI surface for non-C++ language bridges and generated bindings.
- **Risks:** Huge drift surface across SDK versions; generated naming overload patterns (`GetStat`/`GetStat0`) require careful mapper logic; contains quirks (e.g., duplicate typedef lines) that can affect strict toolchains.
- **Study notes:** Map flat names mechanically: `SteamAPI_ISteam<Interface>_<Method>` and keep version-locked with matching binary headers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_142/steam_api_internal.h`
- **Purpose:** Internal glue/inline implementation for module context initialization, global accessor forwarding, callback macro internals, and template method bodies.
- **Important symbols/configuration:** `SteamInternal_ContextInit`, `SteamInternal_CreateInterface`, `SteamInternal_ModuleContext`, inline `CSteamAPIContext::Clear/Init`, `_STEAM_CALLBACK_*` macro machinery, template bodies for `CCallResult`/`CCallback`.
- **Dependencies:** Relies on declarations/types from `steam_api.h` and all interface version macros.
- **Integration role:** Implements the behind-the-scenes behavior that makes the public accessor/callback patterns in `steam_api.h` work.
- **Risks:** Static context buffer layout is intentionally fragile and documented as such; partial initialization failure leaves only subset pointers valid; small implementation oddities (e.g., repeated `m_pSteamMusic` clear assignment) merit caution when diffing forks.
- **Study notes:** Best read together with `steam_api.h` to resolve macro expansion and callback registration lifecycle end-to-end.

