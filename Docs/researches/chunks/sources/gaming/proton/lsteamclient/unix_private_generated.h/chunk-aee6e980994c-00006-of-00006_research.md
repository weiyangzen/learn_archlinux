## CHUNK Notes — `sources/gaming/proton/lsteamclient/unix_private_generated.h` (chunk `aee6e980994c-00006-of-00006`)

### Purpose
This chunk is a generated declaration block for Steam client bridge entrypoints, covering many interface versions and methods. It appears to define thunk/proxy function prototypes (not implementations) used by Proton/Wine-side Steam API forwarding.

### Important Symbols / Configuration
- Core signature pattern:
  - `NTSTATUS ISteam<Interface>_<Version>_<Method>( void * );`
  - `NTSTATUS wow64_ISteam<Interface>_<Version>_<Method>( void * );`
- `wow64_` variants indicate separate 32-bit-on-64-bit marshaling paths.
- Large versioned coverage includes:
  - `ISteamMatchmaking` (`003`–`009`)
  - `ISteamMatchmakingServers` (`001`–`002`)
  - `ISteamNetworking` (`001`–`006`)
  - `ISteamNetworkingSockets` (`002`, `004`, `006`, `008`, `009`, `012`)
  - `ISteamNetworkingUtils` (`001`–`004`)
  - `ISteamUser` (`004`–`023`)
  - `ISteamUtils` (`002`–`010`)
  - plus `ISteamParties`, `ISteamNetworkingMessages`, `ISteamNetworkingFakeUDPPort`, `ISteamNetworkingSocketsSerialized`.
- Ends with C++ guard close:
  - `#ifdef __cplusplus ... extern "C" ... #endif`

### Dependencies
- Requires `NTSTATUS` definition (implies Windows/Wine-compatible status type).
- Depends on upstream generated glue code that actually implements these symbols.
- Depends on Steamworks interface/version naming contract staying aligned with dispatcher tables.

### Integration Role
- Acts as ABI surface contract between generated Unix-side dispatch code and callers.
- Enables runtime selection of exact Steam interface version methods.
- `wow64_` dual-path suggests integration with architecture-specific call marshalling.

### Risks
- ABI drift risk: missing/renamed methods across Steamworks updates can break symbol resolution.
- Marshaling risk: `void *` opaque parameter packs are error-prone, especially for `wow64_`.
- Version skew risk: large multi-version surface increases maintenance burden and mismatch probability.
- Partial-chunk artifact: starts mid-token (`ng003_...`), so this is not a clean standalone boundary.

### Study Notes
- Treat this file as generated metadata, not logic.
- For behavior/debugging, pair these declarations with:
  - generated implementation source defining these symbols,
  - version/interface dispatch registration tables,
  - wow64 packing/unpacking helpers.
- Useful audit strategy: diff exported symbol sets per interface version and verify parity between normal and `wow64_` variants.
