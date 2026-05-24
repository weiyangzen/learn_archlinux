## `sources/gaming/proton/lsteamclient/unixlib_generated.h` (chunk `00009/00012`)

### Purpose
This chunk is generated ABI glue: per-method parameter structs for Steam interfaces, plus `wow64_` variants for 32-bit callers on 64-bit Unix hosts. It defines call payload layouts (inputs, outputs, pointer fields) rather than business logic.

### Important symbols and configuration
- Core call envelope: `struct u_iface` appears first in every params struct.
- 32/64-bit bridge macro: `W32_PTR(...)` wraps pointer-bearing fields in `wow64_*` structs.
- Mixed return carriers:
  - Scalar `_ret` fields (`int8_t`, `uint32_t`, `uint64_t`, etc.).
  - Pointer/object returns (`CSteamID *_ret`, `w_SteamNetworkingMessage_t_* *_ret`).
  - String/buffer helpers (`struct u_buffer _str` / `_ret` in some utils methods).
- Interface/version families visible in this chunk:
  - `ISteamNetworkingSockets` versions `004`, `006`, `008`, `009`, `012`
  - `ISteamNetworkingSocketsSerialized` versions `002`, `003`
  - `ISteamNetworkingUtils` versions `001`..`004`
  - `ISteamParties` version `002`
  - `ISteamUser` versions `004`..`021` (chunk ends mid-definition)

### Dependencies
- Steamworks data types: `CSteamID`, `CGameID`, `SteamNetworkingIPAddr`, `SteamNetworkingIdentity_144`, `SteamNetConnectionInfo_t_*`, `SteamDatagramRelayAuthTicket`, etc.
- Generated wrapper types with version suffixes: e.g. `w_SteamNetworkingMessage_t_147`, `w_SteamNetworkingMessage_t_153a`.
- Calling-convention-sensitive callback pointers (e.g. `W_CDECL` in networking utils debug output callbacks).

### Integration role
These structs are the contract between Proton/Wine-side call stubs and the unixlib/steamclient bridge dispatcher. The duplicated versioned structs allow runtime selection of legacy/new Steam API variants while preserving binary compatibility for old games.

### Risks
- ABI drift across versions (field additions/renames like `nVirtualPort` vs `nLocalVirtualPort`/`nRemoteVirtualPort`).
- Pointer-size/calling-convention bugs in `wow64_` paths.
- Buffer misuse risk (`char*` + size pairs, ticket blobs, voice buffers).
- Type-version mismatch risk (`*_144` vs `*_153a` message/info structs).
- Deprecated method signatures still present (e.g. `_DEPRECATED` and deprecated voice params) increase maintenance complexity.

### Study notes
- Read this file as schema, not logic.
- Track evolution by diffing same method across `...Sockets004/006/008/009/012` and `SteamUser` versions.
- When debugging bridge issues, first verify exact interface version + matching `wow64_` struct layout and versioned payload types.
- Chunk is partial; final visible symbol is truncated at `ISteamUser_SteamUser021_GetDuration...`, so downstream methods are not shown here.
