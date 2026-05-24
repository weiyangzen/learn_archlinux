## `sources/gaming/proton/lsteamclient/unixlib_generated.cpp` (chunk `f389ad16687c-00002-of-00007`)

### Purpose
This chunk is a generated symbol-registration block: a long ordered list of Unix-call entrypoints for Steam interfaces across many historical API versions, plus the start of a `wow64`-specific entry table.

### Important symbols and configuration
- `ISteam*_*_*` function symbols dominate the first part, covering many interface families and versions (`ISteamFriends`, `ISteamGameServer`, `ISteamInput`, `ISteamNetworking*`, `ISteamUser`, `ISteamUtils`, etc.).
- Naming pattern encodes ABI contract: `Interface + InterfaceVersion + Method`.
- Deprecated/legacy compatibility is explicit in symbol names like `_DEPRECATED`, `_Legacy_`, and old interface version suffixes.
- Architecture guard:
  - `#if defined(__x86_64__) || defined(__aarch64__)`
  - Inside it: `extern "C" const unixlib_entry_t __wine_unix_call_wow64_funcs[] = { ... }`
- `wow64_`-prefixed symbols are 32/64-bit thunk-compatible wrapper entries for the same Steam API surface.

### Dependencies
- Depends on `unixlib_entry_t` definition and dispatch ABI (elsewhere in project).
- Requires every listed function symbol to be implemented/generated in companion sources.
- Coupled to Wine/Proton Unix-call plumbing and Steam client interface versioning.
- Likely produced by a generator; manual consistency depends on upstream generation inputs.

### Integration role
- Acts as a dispatch/lookup table feeding Proton’s Unix-side Steam bridge.
- Preserves backward compatibility by exposing many interface versions simultaneously.
- Enables mixed-arch (`wow64`) call routing on x86_64/aarch64 builds.

### Risks
- Order sensitivity: if indices are consumed positionally, reordering can break ABI/runtime dispatch.
- Large compatibility surface increases chance of omissions during updates (missing symbol => build/link/runtime failures).
- Conditional `wow64` table means arch-specific drift is possible if generation is not uniform.
- Deprecated entries must remain stable; accidental cleanup can regress older games.

### Study notes
- Treat as generated artifact first; find and review the generator before editing this file directly.
- Validate how table indices are bound (enum/order/count) in adjacent chunks/files.
- For comprehension, group by interface family and compare version deltas (e.g., `SteamFriends008`→`018`, `SteamUser004`→`023`).
- This chunk ends mid-list (`ISteamUGC...`), so full table boundaries and terminators are outside this partial view.
