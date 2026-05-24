## `sources/gaming/proton/lsteamclient/unix_private_generated.h` (chunk `aee6e980994c-00002-of-00006`)

### Purpose
This chunk is generated ABI glue for `lsteamclient`: it declares many versioned Steam interface vtables (`u_ISteam*_*`) plus low-level exported thunk prototypes (`NTSTATUS ...`, including `wow64_...`) that marshal calls across Unix/Windows and 32/64-bit boundaries.

### Important symbols/configuration
- Versioned interface structs encode Steam API contract by name, e.g. `u_ISteamUGC_STEAMUGC_INTERFACE_VERSION009` through `021`, `u_ISteamClient_SteamClient018` through `023`.
- Method order in each struct is the ABI; signature/order changes represent interface evolution.
- Version-suffixed data types (`u_SteamUGCDetails_t_128x`, `_160`, `SteamNetworkingIdentity_144`, `u_SteamNetworkingMessage_t_147/_153a`) indicate packed-layout revisions.
- `wow64_` function pairs mirror non-`wow64_` entry points for 32-bit caller compatibility.
- Newer APIs appear beside deprecated ones (e.g. `*_DEPRECATED` methods), preserving backward compatibility.

### Dependencies
- Steamworks core types: `CSteamID`, `CGameID`, `SteamIPAddress_t`, networking structs, inventory/UGC structs.
- Platform glue types/calling convention: `NTSTATUS`, `U_CDECL`, pointer-sized handles and buffer-passing APIs.
- Generated code expects matching implementation thunks elsewhere in `lsteamclient` and strict type/layout parity with Steam headers.

### Integration role
- Acts as the central contract surface between Proton/Wine-side thunking and Steam client interfaces.
- Enables runtime interface-version negotiation by exposing many historical versions simultaneously.
- Supports both legacy `ISteamController` and newer `ISteamInput`, plus expanding systems (UGC, RemotePlay, NetworkingSockets, Timeline).

### Risks
- High ABI fragility: wrong method order or struct layout causes silent corruption/crashes.
- Signature drift across versions (extra params, changed pointer types, return-type changes) is easy to mishandle in dispatch code.
- `int8_t` booleans and mixed integer widths are error-prone across compilers/architectures.
- `wow64` thunk mismatch can break only 32-bit titles, making regressions hard to catch.
- Overloaded/duplicated method names in C++ structs (e.g. multiple `SetProperty`, `CreateQueryAllUGCRequest`) require exact binding logic.

### Study notes
- UGC evolution in this chunk is significant: v009→v021 adds tag groups, descriptors, admin query mode, date-range filters, workshop EULA, subscription ordering/local-disable controls.
- NetworkingSockets evolution: basic sockets → auth/poll groups → cert/fake IP/lanes/realtime status/custom signaling.
- Input stack evolution: `ISteamController` generations transition toward richer `ISteamInput` (event callbacks, manifest path, DualSense trigger effect).
- Tail section shifts from C++ vtables to massive per-method thunk declarations (not implementations), indicating this header is generated interface metadata plus call surface declarations.
