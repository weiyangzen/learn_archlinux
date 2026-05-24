# Research: sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION009.cpp

Source group: `group-017968-11fd08ee80ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION002.cpp`
- **Purpose:** Auto-generated syscall-style bridge from Proton/Wine thunk layer into `u_ISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION002` methods.
- **Important symbols/config:** `NTSTATUS` wrappers, `*_params` structs, `u_iface` cast, `_ret` writeback, `#if defined(__x86_64__) || defined(__aarch64__)` for `wow64_*` entrypoints.
- **API shape in this version:** Older API still passes `nGameID` broadly and includes catalog-style methods (`GetNumStats`, `GetStatName`, `GetStatType`, `GetNumAchievements`, `GetAchievementName`) plus stat/achievement read-write/store.
- **Dependencies:** `unix_private.h` for interface/param struct declarations and ABI types.
- **Integration role:** Dispatch layer between Windows-facing call marshalling and Unix Steam client implementation.
- **Risks:** Generated code (manual edits lost), strict dependence on param struct layout, duplicated overload thunks (`GetStat`/`GetStat_2`, `SetStat`/`SetStat_2`) can hide type-mismatch bugs.
- **Study notes:** This file is a good baseline for API evolution: later versions remove explicit `nGameID` and add richer social/leaderboard APIs.

## `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION003.cpp`
- **Purpose:** Same bridge pattern for interface v003.
- **Important symbols/config:** Same thunk signature and wow64 dual-entry generation; no custom conversion logic.
- **API shape in this version:** Drops `nGameID` from calls; contains core local-user stat/achievement operations and progress indication, but no user-to-user stats or leaderboard APIs yet.
- **Dependencies:** `unix_private.h`-defined v003 interface and parameter structs.
- **Integration role:** Maintains backward compatibility for games bound to `STEAMUSERSTATS_INTERFACE_VERSION003`.
- **Risks:** ABI drift between generated params and interface vtable signatures would silently break return values/data pointers.
- **Study notes:** Compare directly with v002 to see the transition from app-id-scoped calls to implicit current-app context.

## `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION004.cpp`
- **Purpose:** v004 thunk layer with same generated forwarding model.
- **Important symbols/config:** Standard `NTSTATUS` wrappers; wow64 mirrors for each exported thunk.
- **API shape in this version:** Adds remote-user operations: `RequestUserStats`, `GetUserStat` (int/float overload thunks), `GetUserAchievement`.
- **Dependencies:** Same header-driven ABI contract; relies on SteamID-compatible type fields in params.
- **Integration role:** Enables multiplayer/social stat lookup paths while preserving local stat/achievement flows.
- **Risks:** Pointer/handle marshalling for `steamIDUser` and `pData` is correctness-critical; overload pairs increase maintenance complexity in generators.
- **Study notes:** First version in this set where user-targeted stats appear; useful breakpoint for feature gating by interface version.

## `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION005.cpp`
- **Purpose:** v005 forwarders, still auto-generated no business logic.
- **Important symbols/config:** Same wrapper template; notable wow64 custom copy for `GetDownloadedLeaderboardEntry` using `u_LeaderboardEntry_t_104`.
- **API shape in this version:** Major expansion: `ResetAllStats`, full leaderboard discovery/query/download/upload (older upload signature without upload-method enum).
- **Dependencies:** `unix_private.h` for leaderboard handle/types/enums and struct version `u_LeaderboardEntry_t_104`.
- **Integration role:** Introduces leaderboard transport into Proton’s SteamUserStats compatibility layer.
- **Risks:** Struct-version coupling (`_104`) is fragile across ABI revisions; incorrect copy-in/copy-out in wow64 path can corrupt leaderboard entries.
- **Study notes:** First file where non-trivial thunk conversion appears (temporary local leaderboard struct in wow64).

## `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION006.cpp`
- **Purpose:** v006 thunk generation with the same dispatch architecture.
- **Important symbols/config:** Same dual native/wow64 wrappers; custom leaderboard entry copy for wow64 remains.
- **API shape in this version:** Evolves `UploadLeaderboardScore` to include `eLeaderboardUploadScoreMethod`; adds `GetNumberOfCurrentPlayers`.
- **Dependencies:** Requires updated enum/type definitions in `unix_private.h` matching v006 signatures.
- **Integration role:** Supports newer leaderboard semantics and current-player telemetry while keeping earlier methods.
- **Risks:** Signature change vs v005 means wrong interface selection can misalign arguments; enum width/layout mismatches are high-impact ABI faults.
- **Study notes:** Good diff target against v005 to isolate protocol-level leaderboard upload changes.

## `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION007.cpp`
- **Purpose:** v007 generated bridge.
- **Important symbols/config:** Same wrapper scaffolding; wow64 parity for each method.
- **API shape in this version:** Adds unlock-time retrieval APIs: `GetAchievementAndUnlockTime` and `GetUserAchievementAndUnlockTime`.
- **Dependencies:** Unlock-time pointer fields (`punUnlockTime`) and bool pointers rely on exact ABI definitions.
- **Integration role:** Enables timestamp-aware achievement queries for local and remote users.
- **Risks:** Out-parameter pointer safety is entirely delegated to caller correctness; thunk does no validation.
- **Study notes:** Functionality is cumulative over v006; main delta is achievement timestamp support.

## `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION008.cpp`
- **Purpose:** v008 bridge layer with additional leaderboard/media integration.
- **Important symbols/config:** `GetDownloadedLeaderboardEntry` uses `u_LeaderboardEntry_t_111x` in both native and wow64 thunks; new `AttachLeaderboardUGC`.
- **API shape in this version:** Retains prior feature set, adds UGC attachment to leaderboard entries and updated leaderboard entry struct versioning.
- **Dependencies:** Strong dependence on `u_LeaderboardEntry_t_111x` layout and UGC handle types from `unix_private.h`.
- **Integration role:** Connects user stats/leaderboards with workshop/UGC-linked leaderboard content.
- **Risks:** Struct-version transition (`_104` -> `_111x`) is a common compatibility hazard; wrong struct choice yields subtle data corruption.
- **Study notes:** This version is an ABI pivot point for leaderboard entry data layout.

## `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION009.cpp`
- **Purpose:** v009 thunk forwarders, same generated pattern.
- **Important symbols/config:** Adds `DownloadLeaderboardEntriesForUsers`; retains `u_LeaderboardEntry_t_111x` conversion and wow64 mirrors.
- **API shape in this version:** Extends leaderboard APIs with targeted per-user entry download while preserving v008 capabilities.
- **Dependencies:** `prgUsers` array pointer and `cUsers` count semantics depend on caller correctness and matching type definitions.
- **Integration role:** Supports friend/subset leaderboard views needed by newer game flows.
- **Risks:** Array pointer/count marshalling (`DownloadLeaderboardEntriesForUsers`) is a new memory-safety/ABI boundary; no guardrails in thunk layer.
- **Study notes:** Incremental evolution from v008; key feature delta is user-list-specific leaderboard retrieval.

