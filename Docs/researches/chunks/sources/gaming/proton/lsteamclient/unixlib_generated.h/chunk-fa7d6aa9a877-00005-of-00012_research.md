### `sources/gaming/proton/lsteamclient/unixlib_generated.h` (chunk `fa7d6aa9a877-00005-of-00012`)

**Purpose**
- Auto-generated ABI bridge declarations for Steam interfaces, defining per-method parameter/return structs.
- Pairs native structs with `wow64_...` variants to marshal 32-bit guest pointers in a 64-bit host process.

**Important symbols / configuration**
- Core wrapper fields: `struct u_iface` (call context / interface handle carrier), `struct u_buffer` (string/buffer returns), `_ret` fields for return values.
- Pointer translation macro pattern: `W32_PTR(...)` in every `wow64_` struct.
- Interface/version families covered heavily in this chunk:
  - `ISteamUserStats` versions `005` through `013`
  - `ISteamVideo` (`V001`, `V002`, `V007`)
  - `ISteamBilling` (`SteamBilling002`)
  - `ISteamClient` versions `006` through start of `017`
- Visible API evolution markers:
  - User stats adds newer calls over versions (`GetAchievementAndUnlockTime`, global stats/achievement percentages, `GetAchievementProgressLimits*`, leaderboard-for-users download).
  - Leaderboard entry ABI types shift: `w_LeaderboardEntry_t_104` → `111x` → `123`.
  - `ISteamClient` gains more interface getters over versions (`HTTP`, `UnifiedMessages`, `Controller`, `UGC`, `Inventory`, `Video`, `AppList`, `Music`, `MusicRemote`, `HTMLSurface`) and callback-hook setters.

**Dependencies**
- Type dependencies in this chunk: `CSteamID`, `w_LeaderboardEntry_t_*` and `w32_...` variants, callback function pointer typedef shapes (`W_CDECL`), plus `u_iface`/`u_buffer`/`W32_PTR` infrastructure from elsewhere in the same codegen system.
- Relies on strict struct layout and fixed-width integer types for cross-arch ABI compatibility.

**Integration role**
- Acts as the contract between Steam API call dispatchers and the Unix-side bridge implementation.
- Enables method invocation by packing arguments into versioned structs, including architecture-aware pointer conversion for WoW64-style paths.

**Risks**
- ABI fragility: any field order/type mismatch breaks marshalling silently.
- Pointer-width hazards: incorrect `W32_PTR` use can corrupt guest/host memory boundaries.
- Version skew risk: wrong interface version struct with a runtime version string (`pchVersion`) can produce undefined behavior.
- Sensitive data exposure risk in `SteamBilling002` structs (card/billing/shipping buffers) if logging or dumps are not tightly controlled.
- Callback function pointer registration/removal APIs are high-risk for calling convention/lifetime mistakes.

**Study notes**
- Treat each `*_params` + `wow64_*_params` pair as one ABI unit; compare them side-by-side when debugging.
- Track per-version deltas rather than reading method-by-method in isolation; this chunk is mostly repetitive with incremental additions.
- For leaderboard and callback issues, prioritize type/version checks (`w_LeaderboardEntry_t_*`, `W_CDECL` signatures, `pchVersion` routing).
- Chunk ends mid-`ISteamClient_SteamClient017` definitions, so final `017` coverage is incomplete here.
