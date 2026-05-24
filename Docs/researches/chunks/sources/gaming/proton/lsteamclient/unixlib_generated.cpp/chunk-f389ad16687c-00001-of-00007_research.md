## `sources/gaming/proton/lsteamclient/unixlib_generated.cpp` (CHUNK `f389ad16687c`, bytes 0-262144)

### Purpose
- Auto-generated unixlib export table for Proton/Wine `lsteamclient`.
- Defines a single ordered array, `__wine_unix_call_funcs`, mapping unix-call entry indices to concrete bridge functions.
- This chunk is the start of the file and contains the beginning of a very large function-pointer list.

### Important symbols / configuration
- `extern "C" const unixlib_entry_t __wine_unix_call_funcs[]`
- `#include "unix_private.h"`: likely provides `unixlib_entry_t` and declarations for listed bridge functions.
- `#if 0 / #pragma makedep unix`: build-system metadata marker.
- Naming pattern: `<Interface>_<Version>_<Method>` (e.g., `ISteamUGC_STEAMUGC_INTERFACE_VERSION021_*`), showing versioned Steam ABI coverage.
- Early non-interface control entries are present first (`steamclient_init`, callback handling, interface creation, buffer access), then large versioned interface blocks.

### Dependencies
- Compile-time dependency on `unix_private.h`.
- Link-time dependency on all listed bridge symbols (implemented elsewhere, likely generated wrappers or hand-written shims).
- Implicit dependency on Steamworks interface versioning and Wine unixlib call ABI conventions.

### Integration role
- Central dispatch registry between Wine/Windows-side call IDs and Unix-side Steam shim implementations.
- Encodes backward/forward compatibility by carrying many historical interface versions simultaneously (`ISteamApps`, `ISteamRemoteStorage`, `ISteamUGC`, `ISteamUserStats`, `ISteamClient`, etc.).
- Acts as generated “source of truth” for callable entry ordering in this module.

### Risks
- ABI fragility: order changes in `__wine_unix_call_funcs` can break call-index compatibility.
- Regeneration drift: manual edits are forbidden; stale generation inputs can silently desync wrappers and table.
- Symbol churn complexity: huge surface area increases risk of missing/incorrect stubs for specific interface versions.
- Deprecated entries remain present; accidental removal may break older titles relying on legacy Steam interface versions.
- Large static table size can impact compile/link time and makes review difficult.

### Study notes
- Treat this file as generated artifact; inspect generator scripts and templates for real logic.
- Verify where call indices are consumed (unixlib dispatcher) to confirm ABI assumptions.
- In later chunks, check for table terminator/auxiliary metadata and whether multiple arrays exist.
- For behavior debugging, jump from a specific entry name here to its implementation file rather than analyzing this table itself.
