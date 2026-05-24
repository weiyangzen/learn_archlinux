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
