## `sources/gaming/proton/lsteamclient/winISteamUserStats.c` (chunk `3ab42cca618a-00001-of-00002`)

### Purpose
Auto-generated Windows-side shim for `ISteamUserStats` in Proton/Wine.  
It exposes multiple historical `STEAMUSERSTATS_INTERFACE_VERSION###` COM-like vtables and forwards each method to Unix-side Steam client implementations via `STEAMCLIENT_CALL`.

### Important symbols and configuration
- `DEFINE_THISCALL_WRAPPER(...)`: emits calling-convention wrappers for each method entry.
- Per-method forwarding pattern:
  - Fill `..._params` struct with `u_iface` + args.
  - `TRACE("%p\n", _this)`.
  - Optional `IsBadStringPtrA` checks on string inputs.
  - `STEAMCLIENT_CALL(...)`.
  - Return `_ret` (or `get_unix_buffer(params._ret)` for returned strings).
- RTTI + vtable emission:
  - `DEFINE_RTTI_DATA0(...)`
  - `__ASM_VTABLE(...)` + `VTABLE_ADD_FUNC(...)`
- Object construction:
  - `create_winISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION###`
  - allocates `w_iface`, assigns version-specific vtable size, stores `u_iface`.

### Interface evolution visible in this chunk
- `v001`: older API with `CGameID`, stat/achievement enumeration, plus group achievement methods.
- `v002`: adds `IndicateAchievementProgress`.
- `v003`: drops `CGameID` from core stat/achievement calls.
- `v004`: adds user-targeted stats (`RequestUserStats`, `GetUserStat`, `GetUserAchievement`).
- `v005`: adds `ResetAllStats` + leaderboard APIs.
- `v006`: extends leaderboard upload signature and adds `GetNumberOfCurrentPlayers`.
- `v007`: adds unlock-time methods (`GetAchievementAndUnlockTime`, user variant).
- `v008`: adds `AttachLeaderboardUGC`; leaderboard entry type changes (`w_LeaderboardEntry_t_111x`).
- `v009`: adds `DownloadLeaderboardEntriesForUsers`.
- `v010`: adds global achievement/stat APIs (`RequestGlobalAchievementPercentages`, `RequestGlobalStats`, `GetGlobalStatHistory`, etc.).
- `v011`: adds `GetNumAchievements` / `GetAchievementName` in this interface line.
- `v012` (partial in chunk): begins adding `GetAchievementProgressLimits` variants and continues prior surface.

### Dependencies
- `steamclient_private.h` (core): defines `w_iface/u_iface`, parameter structs, type aliases (`CSteamID`, `CGameID`, leaderboard entry structs), memory/vtable helpers, tracing and call macros.
- Wine/Proton runtime conventions:
  - `__thiscall` ABI handling.
  - debug channel (`WINE_DEFAULT_DEBUG_CHANNEL(steamclient)`).
  - pointer/string validation helpers (`IsBadStringPtrA`).
  - cross-boundary string buffer translation (`get_unix_buffer`).

### Integration role
This file is an ABI compatibility matrix: it lets Windows binaries using many legacy/new `ISteamUserStats` interface versions call into a unified Unix backend without knowing backend ABI details.  
Vtable ordering is the compatibility contract and is explicitly encoded per version.

### Risks and gotchas
- **ABI fragility:** vtable order/signature mismatches would cause silent misdispatch.
- **Generated-code drift:** generator/schema bugs could break many versions at once.
- **Partial validation:** string pointers are checked; non-string output pointers are generally passed through unvalidated.
- **String lifetime/threading assumptions:** returned `const char *` comes through `get_unix_buffer`, so caller assumptions about ownership/lifetime matter.
- **Version-specific struct coupling:** leaderboard entry structs differ by version (`_104`, `_111x`, `_123`), making cross-version reuse unsafe.
- **Chunk is truncated:** ends mid-`v012` method body, so completeness and any later interfaces must be verified in chunk 2.

### Study notes
- Read this as a template repeated per interface version: wrapper declarations, forwarded method bodies, vtable layout, factory.
- For bug triage, check:
  1. method signature vs corresponding params struct,
  2. vtable order vs expected Steam interface contract,
  3. version-specific struct type selection for leaderboard entry functions.
- If modifying behavior, change generator/source-of-truth, not this file directly (“auto-generated, do not edit”).
