## CHUNK Notes — `sources/gaming/proton/lsteamclient/unixlib_generated.h` (chunk-fa7d6aa9a877-00010-of-00012)

### Purpose
This chunk is auto-generated ABI glue for Proton’s Steam client bridge. It defines per-method parameter structs (native + `wow64_` variants) and a large `enum unix_funcs` dispatch table that assigns stable call IDs for many Steam interface/version methods.

### Important symbols and configuration
- `struct u_iface u_iface` appears in every params struct: common call envelope for dispatch/routing.
- Return value convention: `_ret` field is embedded in each params struct (`int8_t`, `uint32_t`, `uint64_t`, pointers, `u_buffer`, etc.).
- `wow64_*` structs mirror native structs but wrap pointer fields with `W32_PTR(...)` for 32-bit pointer marshalling on 64-bit host.
- Steam API types used directly: `CSteamID`, `CGameID`, `SteamNetworkingIdentity_144`, callback handle-like `uint64_t`.
- Packing boundary marker: `#include <poppack.h>` indicates prior packed-layout region must match ABI exactly.
- `enum unix_funcs` is a monolithic ordinal list of exported bridge operations, spanning many interface versions (`ISteamUser`, `ISteamUtils`, `ISteamApps`, `ISteamHTMLSurface`, `ISteamHTTP`, `ISteamInventory`, `ISteamRemoteStorage`, `ISteamUGC`, etc.).

### Dependencies
- Internal bridge types/macros: `u_iface`, `u_buffer`, `W32_PTR`, `W_CDECL`.
- Steamworks type definitions from headers included earlier in file.
- Code generators/templates that emit both native and WOW64 forms plus enum entries.

### Integration role
- These structs are the ABI contract between caller stubs and Unix-side implementation.
- `enum unix_funcs` likely indexes jump/dispatch tables in runtime glue code; ordinal stability is critical.
- Multi-version interface support is explicit: same conceptual API repeated across `...VERSION00N`, preserving old client compatibility.

### Risks
- ABI drift risk: changing field order/type/alignment breaks cross-boundary calls.
- Enum reorder/insert mistakes would remap call IDs and silently route to wrong handlers.
- WOW64 pointer marshalling errors (`W32_PTR`) can cause truncation, invalid dereference, or memory corruption.
- Deprecated method variants remain present; misuse can happen if selection logic is wrong.
- Large generated surface increases regression blast radius; manual edits are high risk.

### Study notes
- Treat this file as generated artifact; source-of-truth is generator inputs/scripts.
- When debugging call failures, map failing ordinal in `unix_funcs` back to exact interface+version method.
- Validate both native and `wow64_` struct layouts during compatibility testing.
- This chunk is partial: enum list is truncated mid-`ISteamUGC...`, so full dispatch coverage must be checked in adjacent chunks.
