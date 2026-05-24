## `sources/gaming/proton/lsteamclient/unixlib_generated.h` (chunk `00007/00012`)

### Purpose
This chunk is generated ABI glue: per-method parameter structs for Steam client/server interfaces, used to marshal calls across the `unixlib` boundary (including WoW64 translation paths).

### Important symbols and configuration
- `struct u_iface`: common call envelope header for dispatch.
- `_ret` fields: explicit return-value slots (e.g., `int8_t`, `int32_t`, `uint64_t`, pointers).
- `struct u_buffer _ret`: return of string/buffer-like data without raw `char *` ownership ambiguity.
- `wow64_*` struct variants: 32-bit guest / 64-bit host bridging definitions.
- `W32_PTR(...)`: pointer-width conversion wrapper for WoW64-safe pointer marshalling.
- Core Steam types used repeatedly: `CSteamID`, `FriendGameInfo_t`, `SteamIPAddress_t`, `SteamNetworkingIdentity_144`.

### Interfaces covered in this chunk
- `ISteamFriends` versions `011` through `018` (persona, friends/clan/chat, rich presence, overlay, groups, profile items).
- `ISteamGameCoordinator001` (message send/poll/retrieve).
- `ISteamGameServer` versions `002` through `015` (server init/logon, auth tickets/sessions, metadata, heartbeat/network packet handling, user/group/license checks).
- `ISteamGameServerStats001` (request/get/set user stats and achievements).

### Dependency and integration role
- Depends on shared type/macro definitions from surrounding Proton/Wine Steam bridge headers (`u_iface`, `u_buffer`, `W32_PTR`, Steamworks structs).
- Integrates with dispatch code that interprets these structs and calls real Steam API implementations.
- Versioned struct sets allow one binary to support many Steam interface revisions with ABI-stable call layouts.

### Risks and edge cases
- ABI fragility: any field order/type drift breaks cross-boundary calls.
- Pointer-size hazards in WoW64 paths (`W32_PTR` coverage must be complete and correct).
- API-version drift: same method name differs across versions (extra params, renamed/deprecated methods).
- Generated placeholder names (`_e`, `_f`) reduce readability and raise misuse risk in manual code touching.
- Large generated surface increases silent break risk if regeneration and runtime dispatch tables diverge.

### Study notes
- This is machine-generated; manual edits are likely wrong. Track generator source and regeneration workflow.
- Compare per-version deltas to understand Steam API evolution:
  - Example: overlay/store/webpage methods gain extra mode/flag params in newer versions.
  - GameServer APIs move from older connect flows to auth-ticket/session-centric flows, while keeping deprecated entries.
- Next useful cross-check: matching dispatcher/switch tables to ensure every struct here has a handler and consistent method ordinal mapping.
