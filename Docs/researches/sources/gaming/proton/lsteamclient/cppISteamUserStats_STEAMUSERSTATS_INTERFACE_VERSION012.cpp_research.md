# Research: sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION012.cpp

Source group: `group-017969-3bbb19420e59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION010.cpp`
- **Purpose:** Auto-generated syscall bridge for `ISteamUserStats` interface v010; unmarshals `args`, casts `u_iface`, forwards to C++ vtable, stores return/out params, returns `NTSTATUS` 0.
- **Important symbols/configuration:** `ISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION010_*`; conditional `wow64_*` wrappers under `#if defined(__x86_64__) || defined(__aarch64__)`; overload-style pairs like `GetStat`/`GetStat_2`, `SetStat`/`SetStat_2`, `GetGlobalStat`/`_2`.
- **Data-layout-sensitive point:** `GetDownloadedLeaderboardEntry` copies through `u_LeaderboardEntry_t_111x`, indicating explicit ABI struct version handling for this interface.
- **Dependencies:** `unix_private.h` for param structs, iface typedefs, and NTSTATUS/types; generated dispatch plumbing elsewhere must map these stubs.
- **Integration role:** Part of Proton `lsteamclient` thunk layer translating Wine/Unix call frames into Steam client interface calls, including WoW64 cross-arch path.
- **Risks:** No validation of pointers/lengths in wrapper; ABI drift between generated params and actual Steam SDK signatures can silently corrupt memory/out params.
- **Study notes:** Baseline version for stats/achievements/leaderboards/global stats in this set; compare with v011+ for API and struct-layout evolution.

### FILE: `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION011.cpp`
- **Purpose:** Same bridge pattern for `ISteamUserStats` v011.
- **Important symbols/configuration:** Adds wrappers for `GetNumAchievements` and `GetAchievementName` (not present in v010); keeps wow64 dual-path generation.
- **Data-layout-sensitive point:** `GetDownloadedLeaderboardEntry` now uses `u_LeaderboardEntry_t_123` (changed from `111x`), showing interface-specific leaderboard entry ABI transition.
- **Dependencies:** Same generated type system from `unix_private.h`; relies on matching v011 iface struct and params structs.
- **Integration role:** Supports apps binding to Steam user-stats interface version 011 while maintaining same thunking contract.
- **Risks:** Version mix-ups are high impact here because the leaderboard entry struct token changed; wrong dispatch target would mis-handle out structs.
- **Study notes:** Treat v011 as v010 + achievement enumeration + updated leaderboard entry layout.

### FILE: `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION012.cpp`
- **Purpose:** Auto-generated thunk file for `ISteamUserStats` v012.
- **Important symbols/configuration:** Retains v011 surface and adds `GetAchievementProgressLimits` plus `_2` variant (int vs float progress bounds via different param struct fields).
- **Data-layout-sensitive point:** Continues `u_LeaderboardEntry_t_123` for downloaded leaderboard entry handling.
- **Dependencies:** `unix_private.h` for v012 iface type and new params structs for progress-limits calls.
- **Integration role:** Enables newer Steamworks achievement-progress APIs without breaking prior thunk calling convention.
- **Risks:** Overload-like dual wrappers (`*_2`) depend entirely on correct generated struct definitions; subtle type mismatches can produce incorrect min/max outputs.
- **Study notes:** v012 is the first in this group with explicit achievement progress limit query support.

### FILE: `sources/gaming/proton/lsteamclient/cppISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION013.cpp`
- **Purpose:** Bridge for `ISteamUserStats` v013 with same generated forwarding architecture.
- **Important symbols/configuration:** Includes progress-limit APIs and `GetNumAchievements`/`GetAchievementName`; notably starts at `GetStat` and does **not** include `RequestCurrentStats` wrapper in this file.
- **Data-layout-sensitive point:** Uses `u_LeaderboardEntry_t_123` for leaderboard entry marshalling.
- **Dependencies:** Same `unix_private.h`-driven generated ABI contract; version-specific iface struct `u_ISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION013`.
- **Integration role:** Provides compatibility thunk for clients expecting v013 symbol set and calling signatures.
- **Risks:** Missing/removed methods across versions (e.g., `RequestCurrentStats`) mean dispatch table correctness is critical; wrong version binding can fail at runtime despite similar method names.
- **Study notes:** Compare v012 vs v013 to identify intentional API removals/deprecations versus generator input differences.

### FILE: `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser004.cpp`
- **Purpose:** Auto-generated thunk layer for legacy `ISteamUser` version `SteamUser004`.
- **Important symbols/configuration:** Wrappers cover auth/session (`GetHSteamUser`, `LogOn/LogOff`, `BLoggedOn`, `GetSteamID`), VAC flows, client game tracking, registry R/W, game connection tickets, chat destination, and legacy CD-key request.
- **Marshalling details:** Mostly direct pass-through; `GetSteamID` writes by dereference into `*params->_ret`; void-return methods only forward calls.
- **Dependencies:** `unix_private.h` for `u_ISteamUser_SteamUser004` and all `*_params` structs; wow64 wrapper generation gated on `__x86_64__`/`__aarch64__`.
- **Integration role:** Preserves compatibility for older SteamUser ABI expected by legacy titles/components inside Proton’s lsteamclient bridge.
- **Risks:** Legacy surface includes sensitive auth/registry/ticket operations with no wrapper-side validation; correctness relies on upstream iface behavior and exact generated ABI matching.
- **Study notes:** Useful reference for older SteamUser capabilities that were later removed/reshaped; compare with newer SteamUser interface wrappers to track deprecation path.

