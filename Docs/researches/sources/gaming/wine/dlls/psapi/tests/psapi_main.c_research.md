# Research: sources/gaming/wine/dlls/psapi/tests/psapi_main.c

Source group: `group-019337-44c856c109a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/psapi/tests/Makefile.in`
**Purpose**
- Defines the Wine test DLL build unit for PSAPI tests.

**Important symbols/config**
- `TESTDLL = psapi.dll`: test target is bound to PSAPI test module.
- `IMPORTS = psapi user32`: links against `psapi` APIs and `user32`.
- `SOURCES = psapi_main.c`: single test source file.

**Dependencies**
- Wine test build system conventions (`Makefile.in` variables consumed by Wine’s build scripts).
- Runtime dependency on PSAPI and user32 exports.

**Integration role**
- Entry point for compiling this test suite into Wine’s test harness; controls which source file is included and which DLL imports are required.

**Risks**
- Minimal; misconfigured imports or source list would fail compile/link or mask API coverage.

**Study notes**
- This file is declarative; all behavioral value is in `psapi_main.c`.

---

### `sources/gaming/wine/dlls/psapi/tests/psapi_main.c`
**Purpose**
- Comprehensive conformance tests for PSAPI behavior and error semantics, with heavy focus on module/process enumeration, memory stats, mapped file names, and working-set APIs across native/WoW64/cross-bitness scenarios.

**Important symbols/config**
- `#define PSAPI_VERSION 1`: pins API surface variant expected by tests.
- Dynamic function pointers:
  - `pNtQuerySystemInformation`, `pNtQueryVirtualMemory` (native NT introspection baselines).
  - `pIsWow64Process`, `pWow64DisableWow64FsRedirection`, `pWow64RevertWow64FsRedirection`.
  - `pQueryWorkingSetEx` (optional PSAPI export).
- Global process handles with different rights:
  - `hpSR`, `hpQI`, `hpVR`, `hpQV` used to verify permission-dependent failures/success.
- `wow64` flag controls many branch expectations.
- `START_TEST(psapi_main)` orchestrates all test cases and lifecycle.

**Dependencies**
- Windows/Wine headers: `winbase`, `winnt`, `winternl`, `psapi`, `wine/test.h`, etc.
- External process paths hardcoded for coverage:
  - `C:\windows\system32\msinfo32.exe`
  - `C:\windows\syswow64\msinfo32.exe`
- Wine test macros/features: `ok`, `skip`, `todo_wine`, `todo_wine_if`, `winetest_push_context`.

**Integration role**
- Acts as a regression and compatibility contract for Wine’s `psapi.dll` implementation.
- Cross-validates PSAPI results against NT-native sources (`NtQuerySystemInformation`, `NtQueryVirtualMemory`) to catch translation/mapping errors.
- Encodes historical Windows-version quirks and old/new Wine WoW64 behavior differences.

**Key coverage areas**
- `EnumProcesses`, `EnumProcessModules`, `EnumProcessModulesEx`:
  - Null/bad handle behavior, access-right checks, buffer/size handling.
  - Module list semantics for `LIST_MODULES_*` flags.
  - Cross-bitness expectations (32->64 and 64->32) and subset/disjoint rules via snapshot helpers.
- `GetModuleInformation`, `GetModuleFileNameEx`, `GetModuleBaseName`, `GetProcessImageFileName`:
  - Error-code precision and consistency with module identity/path.
  - Suspended-process case before loader/PEB initialization.
- `GetPerformanceInfo`, `GetProcessMemoryInfo`:
  - Bounds-checking and approximate equivalence against NT system info structures.
- `GetMappedFileName` (+ NT helper `nt_get_mapped_file_name`):
  - Device-path behavior, edge offsets, invalid views/handles, paging-file mappings.
- Working set APIs:
  - `InitializeProcessForWsWatch`, `GetWsChanges`, `EmptyWorkingSet`.
  - `QueryWorkingSetEx` validity/protection/shared-bit transitions across `VirtualProtect`, touch, and free cycles.

**Risks / fragility points**
- Environment-sensitive behavior:
  - Module load race conditions acknowledged (subset checks instead of strict equality).
  - WoW64 and legacy Windows differences create non-deterministic expectations.
- Hardcoded executable paths may fail on non-standard installations; some guards exist (`ERROR_FILE_NOT_FOUND` -> `skip`).
- Error-code expectations are strict; small platform divergences can fail tests.
- Uses `TerminateProcess` cleanup; if creation partially fails, leak risk is controlled but still sensitive to branch flow.

**Study notes**
- Helper snapshot functions (`snapshot_is_subset`, `snapshot_are_disjoint`, etc.) are central to understanding why assertions are set-based, not order/length strict.
- `todo_wine` markers identify known Wine gaps versus Windows behavior; useful map for implementation priorities.
- Rights matrix (`hpSR/hpQI/hpVR/hpQV`) is a recurring test design pattern in Wine API suites.

