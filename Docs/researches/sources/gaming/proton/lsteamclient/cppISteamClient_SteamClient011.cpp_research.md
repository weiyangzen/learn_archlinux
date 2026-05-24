# Research: sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient011.cpp

Source group: `group-017945-882b9bbc01a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient007.cpp`
- **Purpose:** Auto-generated thunk layer for `ISteamClient` ABI version `SteamClient007`; unwraps marshaled `params` and forwards calls to `u_ISteamClient_SteamClient007`.
- **Important symbols/config:** `NTSTATUS ISteamClient_SteamClient007_*`, paired `wow64_*` variants behind `#if defined(__x86_64__) || defined(__aarch64__)`, `manual_convert_SetWarningMessageHook_pFunction`, `U_CDECL`.
- **Dependencies:** `unix_private.h` for param structs, interface types, callback converters, and ABI glue.
- **Integration role:** Early-version bridge exposing user/game-server/friends/utils/matchmaking/content-server/userstats/apps/networking/remotestorage interfaces plus lifecycle (`CreateSteamPipe`, `ReleaseUser`, `RunFrame`).
- **Risks:** No argument/null validation in wrapper; every wrapper returns `0` NTSTATUS (transport-level success only); callback conversion correctness is critical.
- **Study notes:** Baseline for later diffs; includes `GetISteamContentServer`, which disappears in later versions.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient008.cpp`
- **Purpose:** Same forwarding/thunk pattern for `SteamClient008`.
- **Important symbols/config:** Same naming/template as 007; `CreateLocalUser` now forwards `eAccountType` (signature expansion vs 007).
- **Dependencies:** Same `unix_private.h` ABI scaffolding and optional wow64 entrypoints.
- **Integration role:** Provides core Steam service getters and runtime hooks (`RunFrame`, IPC count, warning hook, remote storage).
- **Risks:** Versioned method signatures must match generated param structs exactly; stale generators can silently break ABI.
- **Study notes:** Compare with 007 for first clear API-shape change (`CreateLocalUser` parameterization).

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient009.cpp`
- **Purpose:** Auto-generated thunk set for `SteamClient009`.
- **Important symbols/config:** Adds forwarding for `GetISteamGameServerStats` while retaining prior core methods.
- **Dependencies:** Same wrapper plumbing (`NTSTATUS`, param structs, interface cast, wow64 duplicates).
- **Integration role:** Expands integration surface to game-server stats retrieval.
- **Risks:** Handle-type naming inconsistency (`hSteamuser` vs `hSteamUser` fields across methods/versions) increases maintenance/grep hazard.
- **Study notes:** Treat 009 as “007/008 + game server stats” checkpoint.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient010.cpp`
- **Purpose:** Versioned forwarding layer for `SteamClient010`.
- **Important symbols/config:** New methods forwarded: `BShutdownIfAllPipesClosed`, `GetISteamHTTP`.
- **Dependencies:** Same generated ABI infrastructure and callback conversion helpers.
- **Integration role:** Adds client shutdown coordination and HTTP interface access to the bridge.
- **Risks:** Shutdown behavior depends entirely on underlying iface semantics; wrapper offers no guardrails.
- **Study notes:** First version here to expose explicit shutdown helper and HTTP API getter.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient011.cpp`
- **Purpose:** Thunk wrappers for `SteamClient011`.
- **Important symbols/config:** Adds `GetISteamScreenshots`; keeps `BShutdownIfAllPipesClosed` and `GetISteamHTTP`.
- **Dependencies:** `unix_private.h` and the same dual native/wow64 generation pattern.
- **Integration role:** Extends API exposure into screenshot subsystem.
- **Risks:** Interface-growth increases ABI compatibility burden across all thunk structs/functions.
- **Study notes:** 011 is an incremental extension over 010 with screenshots support.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient012.cpp`
- **Purpose:** Generated bridge for `SteamClient012`.
- **Important symbols/config:** New forwards include `GetISteamUnifiedMessages`, `GetISteamController`, `GetISteamUGC`; still has screenshots/HTTP/shutdown.
- **Dependencies:** Same core glue plus callback converter for warning hook.
- **Integration role:** Broadens into messaging, controller, and UGC APIs.
- **Risks:** More subsystem getters mean more version-specific `pchVersion` negotiation paths that can fail downstream.
- **Study notes:** Major surface-area jump relative to 011.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient013.cpp`
- **Purpose:** `SteamClient013` forwarding wrappers.
- **Important symbols/config:** Adds `GetISteamInventory`, `GetISteamVideo`, `GetISteamAppList` on top of 012-style set.
- **Dependencies:** Same generated thunk machinery and wow64 replicas.
- **Integration role:** Introduces inventory/video/app-list access points for newer Steamworks consumers.
- **Risks:** Rapid method accretion increases chance of generator drift between header declarations and emitted wrappers.
- **Study notes:** Good file for tracing API expansion trends across SteamClient generations.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient014.cpp`
- **Purpose:** Version-014 thunk layer.
- **Important symbols/config:** Includes `GetISteamMusic`; still exposes unified messages/controller/UGC/app-list/HTTP/shutdown.
- **Dependencies:** Same `unix_private.h` structs/interfaces/macros and callback conversion for warning hook.
- **Integration role:** Adds music subsystem integration to the client bridge.
- **Risks:** Cross-version feature presence is non-monotonic in these wrappers; consumers must bind by exact interface version, not assumptions.
- **Study notes:** Compare 013 vs 014 method lists carefully; don’t assume all prior optional getters persist identically.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient015.cpp`
- **Purpose:** Auto-generated wrappers for `SteamClient015`.
- **Important symbols/config:** Adds `GetISteamMusicRemote` while retaining 014-era APIs.
- **Dependencies:** Same ABI thunk framework and wow64 conditional generation.
- **Integration role:** Extends music integration from local music API to remote-control API.
- **Risks:** Callback/calling-convention mismatches remain a latent crash vector whenever function pointers are forwarded.
- **Study notes:** Incremental extension over 014; useful for pinpointing when music-remote became available.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient016.cpp`
- **Purpose:** Wrapper set for `SteamClient016`, still auto-generated and no-hand-edit.
- **Important symbols/config:** Adds `GetISteamHTMLSurface` plus in-process callback registration APIs:
  - `Set_SteamAPI_CPostAPIResultInProcess`
  - `Remove_SteamAPI_CPostAPIResultInProcess`
  - `Set_SteamAPI_CCheckCallbackRegisteredInProcess`
  using `manual_convert_*` function-pointer adapters.
- **Dependencies:** Heavy reliance on `unix_private.h` conversion helpers for function-pointer ABI correctness.
- **Integration role:** Expands from pure interface-getter thunks into callback wiring between Steam API internals and process-local handlers.
- **Risks:** Highest callback ABI sensitivity in this set; wrong calling convention/signature mapping can cause hard-to-debug memory corruption.
- **Study notes:** 016 is the most integration-critical of this group due to bidirectional callback plumbing, not just getter forwarding.

