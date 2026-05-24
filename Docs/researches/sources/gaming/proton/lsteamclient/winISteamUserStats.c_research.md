# Research: sources/gaming/proton/lsteamclient/winISteamUserStats.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/lsteamclient/winISteamUserStats.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/lsteamclient/winISteamUserStats.c/chunk-3ab42cca618a-00001-of-00002_research.md` |
| 2 | 262144-311984 | `Docs/researches/chunks/sources/gaming/proton/lsteamclient/winISteamUserStats.c/chunk-3ab42cca618a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3ab42cca618a-00001-of-00002`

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

### Chunk 2: `chunk-3ab42cca618a-00002-of-00002`

## CHUNK Notes: `sources/gaming/proton/lsteamclient/winISteamUserStats.c` (bytes `262144-311984`)

### Purpose
This chunk implements the Windows-facing `ISteamUserStats` bridge for `STEAMUSERSTATS_INTERFACE_VERSION012` tail methods and a near-complete `VERSION013` implementation, forwarding calls into Unix-side Steam client entry points via `STEAMCLIENT_CALL`.

### Important symbols and configuration
- `winISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION012_*` and `_VERSION013_*` functions:
  - Pattern: build `..._params` struct, set `.u_iface`, copy args, `TRACE`, optional `IsBadStringPtrA`, `STEAMCLIENT_CALL`, return `params._ret`.
- `DEFINE_THISCALL_WRAPPER(...)`:
  - Declares x86 `thiscall` wrappers with explicit stack sizes (ABI glue).
- `__ASM_VTABLE(...)` blocks:
  - Explicit vtable slot ordering for each interface version.
  - `VERSION012` vtable has 45 entries; `VERSION013` has 44.
- `create_winISteamUserStats_STEAMUSERSTATS_INTERFACE_VERSION012/013(...)`:
  - Allocates `w_iface`, allocates versioned vtable, stores `u_iface`.
- `DEFINE_RTTI_DATA0(...)` and `init_winISteamUserStats_rtti(...)`:
  - RTTI setup for interface versions 001–013, gated to `__x86_64__`/`__aarch64__`.

### Dependencies
- Macro/framework dependencies: `STEAMCLIENT_CALL`, `TRACE`, `DEFINE_THISCALL_WRAPPER`, `__ASM_VTABLE`, RTTI init macros.
- Runtime/helper dependencies: `alloc_mem_for_iface`, `alloc_vtable`, `get_unix_buffer`, `IsBadStringPtrA`.
- Type dependencies: `struct w_iface`, `struct u_iface`, `CSteamID`, `w_LeaderboardEntry_t_123`, and many generated `..._params` structs.

### Integration role
- Acts as ABI shim between Windows game binaries expecting Steam `ISteamUserStats` COM-like vtables and Proton/Wine Unix-side Steam client implementation.
- Preserves per-version API surface and method order so binary calls resolve correctly.
- Handles Windows pointer/string expectations (`IsBadStringPtrA`) and Unix string return adaptation (`get_unix_buffer`).

### Risks
- High ABI fragility: any vtable order/count mismatch or wrong wrapper stack size can cause hard crashes/corruption.
- `VERSION012` vs `VERSION013` method layout differs; accidental cross-version reuse is dangerous.
- String checks are only present on some methods; inconsistent validation may leave null/invalid pointer behavior to downstream code.
- `get_unix_buffer` lifetime/ownership assumptions are implicit; misuse could cause stale pointer bugs if caller expects persistent storage.

### Study notes
- Compare `VERSION012` and `VERSION013` method lists carefully; `VERSION013` starts directly at `GetStat_2` and has one fewer slot.
- The code is highly templated; correctness depends more on generated signatures/order than business logic.
- For debugging call failures, inspect:
  - Correct `..._params` struct selection,
  - `STEAMCLIENT_CALL` target symbol name,
  - vtable slot index alignment with expected Steam SDK interface version.
