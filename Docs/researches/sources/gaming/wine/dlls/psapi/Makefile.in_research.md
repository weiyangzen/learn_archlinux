# Research: sources/gaming/wine/dlls/psapi/Makefile.in

Source group: `group-019336-9ac2a9e28104`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/psapi/Makefile.in`

**Purpose**
- Declares Wine’s `psapi.dll` build target and metadata.
- Establishes this DLL as the Process Status API compatibility layer module.

**Important symbols/configuration**
- `MODULE = psapi.dll`: output DLL name.
- `IMPORTLIB = psapi`: import library name used by linkers/consumers.
- `VER_FILEDESCRIPTION_STR = "Wine Process Status Helper"`: file description resource string.
- `VER_PRODUCTVERSION = 5,1,2600,3264`: Windows-style product version tuple (XP-era compatibility signaling).

**Dependencies**
- No direct source list here; this file depends on Wine build system conventions plus exports defined in `psapi.spec`.

**Integration role**
- Build-system anchor for generating the DLL and import lib that Windows apps load when calling PSAPI functions.

**Risks**
- Version/resource values may influence app compatibility checks; mismatches can trigger app-specific behavior.
- Minimal config means behavior is almost entirely in export forwarding; failures there break runtime API usage.

**Study notes**
- Pair this file with `psapi.spec` to understand actual callable surface.
- If behavior issues appear, inspect version-resource handling and loader expectations for `psapi.dll`.

---

## `sources/gaming/wine/dlls/psapi/psapi.spec`

**Purpose**
- Defines exported PSAPI entry points and forwards all of them to `K32*` implementations.
- Implements PSAPI as a thin forwarding DLL rather than standalone logic.

**Important symbols/configuration**
- Repeated pattern: `@ stdcall -import <PsapiName>(...) <K32Name>`.
- Export set includes process/module/memory/working-set APIs, e.g.:
  - `EnumProcesses -> K32EnumProcesses`
  - `EnumProcessModules(Ex) -> K32EnumProcessModules(Ex)`
  - `GetProcessMemoryInfo -> K32GetProcessMemoryInfo`
  - `QueryWorkingSet(Ex) -> K32QueryWorkingSet(Ex)`
- ANSI/Wide pairs (`...A`/`...W`) are both exported and forwarded explicitly.

**Dependencies**
- Hard dependency on provider exports named `K32*` (typically from the Kernel32/K32 API surface in Wine).
- Calling convention is `stdcall`; signature accuracy is critical for stack/call integrity.

**Integration role**
- Provides legacy/expected `psapi.dll` symbols to applications while centralizing implementation in `K32*` backend APIs.
- Reduces duplication: one implementation path serves both `psapi.dll` consumers and modern K32 callers.

**Risks**
- Any signature mismatch in `.spec` (arg count/types/order) can cause hard-to-debug crashes.
- If any `K32*` target is missing/incomplete, exported PSAPI call succeeds at link/load but fails functionally.
- Behavior parity risk: apps relying on Windows edge cases may expose backend differences.

**Study notes**
- Validate each forwarded export against the corresponding `K32*` implementation location and tests.
- Prioritize tests around module enumeration, process image naming, and working-set/watch APIs (common compatibility hotspots).

