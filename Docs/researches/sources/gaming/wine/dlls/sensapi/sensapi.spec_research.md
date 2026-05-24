# Research: sources/gaming/wine/dlls/sensapi/sensapi.spec

Source group: `group-019419-2fde46e213d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/sensapi/Makefile.in`
- **Purpose**: Declares how Wine builds the `sensapi` DLL module.
- **Important symbols/config**:
  - `MODULE = sensapi.dll`: output PE module name.
  - `IMPORTLIB = sensapi`: import library name for link-time consumers.
  - `SOURCES = sensapi.c`: single translation unit; no auxiliary files.
- **Dependencies**: Build-system level dependency on Wine’s DLL build infrastructure; source dependency is only `sensapi.c`.
- **Integration role**: Registers `sensapi` as a minimal DLL in Wine’s `dlls` tree so Windows apps can resolve SENS API imports.
- **Risks**:
  - Very small footprint means behavior is almost entirely in one C file; any API growth requires explicit source/spec updates.
- **Study notes**:
  - Cross-check with `sensapi.spec` to ensure exported functions match implemented entry points.

### FILE: `sources/gaming/wine/dlls/sensapi/sensapi.c`
- **Purpose**: Minimal Wine implementation of `sensapi.dll` (System Event Notification Service API), intentionally reporting network availability unconditionally.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(sensapi)`: enables per-module logging.
  - `IsDestinationReachableA/W(...)`: logs `FIXME`, returns `TRUE` regardless of destination.
  - `IsNetworkAlive(LPDWORD lpdwFlags)`: logs `TRACE`, sets `*lpdwFlags = NETWORK_ALIVE_LAN` if non-null, returns `TRUE`.
  - Uses `NETWORK_ALIVE_LAN` from `sensapi.h`.
- **Dependencies**:
  - Wine/Win32 headers: `windef.h`, `sensevts.h`, `sensapi.h`.
  - Wine debug infra: `wine/debug.h`, `debugstr_w`.
- **Integration role**:
  - Acts as a compatibility shim so apps expecting SENS/network-status checks proceed as if connected.
  - Avoids implementing real network probing/event semantics.
- **Risks**:
  - **Behavioral inaccuracy**: always-true reachability may mask offline/network-failure paths.
  - **Debug noise**: `FIXME` on each reachability call can spam logs in network-heavy apps.
  - **Feature gap**: no quality-of-connection (`LPQOCINFO`) population, no destination-specific logic.
- **Study notes**:
  - This is a deliberate stub strategy; useful to compare with other Wine “always available” network APIs for consistency.
  - If extending, first define expected Windows semantics for `lpQOCInfo` and flag behavior under partial connectivity.

### FILE: `sources/gaming/wine/dlls/sensapi/sensapi.spec`
- **Purpose**: Declares exported stdcall ABI for `sensapi.dll`.
- **Important symbols/config**:
  - Exports:
    - `IsDestinationReachableA(str ptr)`
    - `IsDestinationReachableW(wstr ptr)`
    - `IsNetworkAlive(ptr)`
- **Dependencies**:
  - Must stay synchronized with implemented function names/signatures in `sensapi.c`.
  - Consumed by Wine build tools generating export tables/thunks.
- **Integration role**:
  - Defines externally visible contract for Windows binaries linking against `sensapi`.
- **Risks**:
  - Signature drift between `.spec` and C prototypes would cause runtime/link ABI issues.
- **Study notes**:
  - Current exports are a small subset; confirms module scope is intentionally narrow/minimal.

