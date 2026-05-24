## `sources/gaming/proton/lsteamclient/unix_private_generated.h` (chunk `00001/00006`)

### Purpose
Auto-generated ABI header defining Unix-side Steam interface vtables for Proton `lsteamclient`.  
It maps many Steamworks interface/version strings to concrete C++ virtual method layouts so the bridge can return the correct interface implementation for each requested version.

### Important symbols / configuration
- File banner: `/* This file is auto-generated, do not edit. */`
- `extern "C"` wrapper plus `#ifdef __cplusplus` around methods.
- Pattern: `struct u_<Interface>_<Version> { virtual ... = 0; }`
  - Examples: `u_ISteamClient_SteamClient006..017`, `u_ISteamUser_SteamUser004..019`, `u_ISteamFriends_SteamFriends001..015`, `u_ISteamUtils_*`, `u_ISteamMatchmaking_*`, `u_ISteamRemoteStorage_*`, `u_ISteamUGC_*`, etc.
- `ISteamClient` versions are central: each adds/removes `GetISteam*` accessors and lifecycle hooks (`CreateSteamPipe`, `RunFrame`, `GetIPCCallCount`, callback hook setters).
- Heavy version evolution is encoded by strict method order changes, added methods, deprecated entries, and signature shifts (e.g., handle types, extra params, async return handles).
- Chunk ends mid-definition at `u_ISteamController_SteamController004` (partial/truncated in this chunk).

### Dependencies
Relies on many external Steam types declared elsewhere:
- IDs/handles: `CSteamID`, `CGameID`, various `uint64_t` call handles.
- Data structs: `FriendGameInfo_t`, `P2PSessionState_t`, `SteamItemDetails_t`, `u_SteamUGCDetails_t_*`, leaderboard entry structs, callback response interfaces, etc.
- Calling convention macro/function pointer types: `U_CDECL`, callback hook signatures.

### Integration role
This header is a generated contract layer for interface-version dispatch in Proton’s Steam client shim:
- Game requests interface by version string.
- Shim returns object implementing the matching `u_ISteam*_*` vtable layout.
- Preserves backward compatibility across many historical Steamworks versions without forcing a single latest ABI.

### Risks
- ABI fragility: wrong method order/signature breaks binary compatibility immediately.
- Version drift: regenerated headers must stay synchronized with generator + runtime dispatch logic.
- Mixed “deprecated + current” entries increase maintenance complexity.
- Bool-like `int8_t` and varied integer widths can cause subtle cross-platform ABI issues.
- Manual edits are unsafe (overwritten on regen, potential divergence).
- This chunk is incomplete; conclusions about later interfaces are limited until chunks `00002..00006` are reviewed.

### Study notes
- Track interface evolution by diffing successive versions of the same family (`SteamClient`, `SteamUser`, `SteamFriends`, `RemoteStorage`, `UGC`).
- Pay special attention to:
  - `ISteamClient::GetISteam*` expansion (integration surface growth).
  - `RemoteStorage` and `UGC` growth (workshop/cloud complexity).
  - Auth/session and networking signature changes (`ISteamUser`, `ISteamNetworking`).
- For implementation work, always validate exact vtable shape against this generated header, not assumptions from newer Steamworks SDK docs.
