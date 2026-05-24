# Research: sources/gaming/wine/dlls/kernelbase/tests/test.manifest

Source group: `group-018968-aba6662416bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernelbase/tests/Makefile.in`
- **Purpose**: Defines the Wine test DLL target (`kernelbase.dll`) and the test source set compiled into this test module.
- **Important symbols/config**:
  - `TESTDLL = kernelbase.dll`
  - `SOURCES = file.c memory.c path.c process.c rsrc.rc security.c sync.c`
- **Dependencies**: Wine build system (`Makefile.in` conventions), resource compile for `rsrc.rc`.
- **Integration role**: Entry point for building/running the kernelbase test suite as part of Wine’s conformance tests.
- **Risks**: Missing file in `SOURCES` silently excludes test coverage; ordering can matter for resource/test harness linkage.
- **Study notes**: Use this file to confirm test membership before tracing failures.

## `sources/gaming/wine/dlls/kernelbase/tests/file.c`
- **Purpose**: Minimal conformance check for `QueryIoRingCapabilities`.
- **Important symbols/config**:
  - `pQueryIoRingCapabilities` loaded via `GetProcAddress`.
  - `test_ioring_caps()` verifies call returns `S_OK` (`todo_wine`-guarded).
- **Dependencies**: `kernelbase.dll`, `ioringapi.h`, Wine test macros (`ok`, `todo_wine`, `win_skip`).
- **Integration role**: Tracks Wine parity for newer I/O ring API exposure and basic behavior.
- **Risks**: Only checks success code, not capability fields; may miss structural/semantic mismatches.
- **Study notes**: `todo_wine` indicates known divergence from Windows or incomplete implementation.

## `sources/gaming/wine/dlls/kernelbase/tests/memory.c`
- **Purpose**: Validates `EnumSystemFirmwareTables` error behavior for invalid provider IDs.
- **Important symbols/config**:
  - `pEnumSystemFirmwareTables` dynamic import.
  - Test asserts `res == 0` and `GetLastError() == ERROR_INVALID_FUNCTION` for `provider = ~0u`.
- **Dependencies**: `kernelbase.dll`, Win32 error contracts.
- **Integration role**: Ensures API compatibility even for unsupported firmware providers.
- **Risks**: Narrow negative-case coverage only; no valid-provider path verification.
- **Study notes**: Good template for “unsupported feature must still return Windows-accurate errors”.

## `sources/gaming/wine/dlls/kernelbase/tests/path.c`
- **Purpose**: Large, high-value conformance suite for path APIs in `kernelbase` (`PathAlloc*`, `PathCch*`, `PathIs*`, strip/remove/append/canonicalize behavior).
- **Important symbols/config**:
  - Dynamic function pointers for ~30 APIs (`PathAllocCanonicalize`, `PathCchCanonicalizeEx`, `PathCchStripToRoot`, `PathIsUNCEx`, ANSI/Wide legacy functions, etc.).
  - Major case tables: `alloccanonicalize_tests`, `combine_tests`, `append_tests`, `removefilespec_tests`, `striptoroot_tests`, etc.
  - Tests for modern flags (`PATHCCH_FORCE_*`, `PATHCCH_DO_NOT_NORMALIZE_SEGMENTS`, `PATHCCH_ENSURE_*`) with runtime skip probing for post-Win10-1709 support.
  - `test_actctx()` validates manifest-driven DLL redirection behavior.
- **Dependencies**: `kernelbase.dll`, path constants/flags from `pathcch.h`, NLS conversion APIs, embedded manifest (`test.manifest`) via `rsrc.rc`.
- **Integration role**: Core behavioral spec for Wine path normalization semantics across malformed paths, UNC/device paths, buffer limits, and A/W parity.
- **Risks**:
  - Extremely dense edge-case matrix; easy for future implementation changes to regress subtle cases.
  - Some tests document crash-on-Windows or undocumented behavior (`if (0)` blocks), which can confuse expected contract boundaries.
  - Conditional skipping of newer flags may hide regressions on older environments.
- **Study notes**: Treat this file as executable documentation of Windows path corner cases; table-driven sections are the fastest way to map expected outputs.

## `sources/gaming/wine/dlls/kernelbase/tests/process.c`
- **Purpose**: Conformance tests for process/memory-mapping and app-container flavored APIs (`VirtualAlloc2*`, `MapViewOfFile3`, `*FromApp`, handle comparison, machine attributes).
- **Important symbols/config**:
  - Dynamic imports from `kernelbase.dll` and `ntdll.dll` (`NtQueryObject`).
  - Placeholder memory workflows: `MEM_RESERVE_PLACEHOLDER`, `MEM_REPLACE_PLACEHOLDER`, `MEM_PRESERVE_PLACEHOLDER`.
  - Alignment/error checks for `MapViewOfFile3` (`ERROR_MAPPED_ALIGNMENT` expectations).
  - `test_GetMachineTypeAttributes()` cross-checks expected flags using `IsWow64Process2`.
- **Dependencies**: `kernelbase`, `ntdll`, memory manager semantics, file mapping APIs.
- **Integration role**: Validates low-level VM and object-handle semantics critical for loaders/runtimes and UWP-compatible APIs.
- **Risks**:
  - Timing/system-specific behavior (alignment granularity, machine type environment) can expose flaky assumptions.
  - Some `todo_wine`/`broken()` expectations reflect known version-specific divergence.
- **Study notes**: Especially useful for debugging PE loader issues and placeholder-backed mapping behavior in Wine.

## `sources/gaming/wine/dlls/kernelbase/tests/rsrc.rc`
- **Purpose**: Embeds test manifest as resource ID `1` of type `RT_MANIFEST`.
- **Important symbols/config**:
  - `/* @makedep: test.manifest */`
  - `1 RT_MANIFEST test.manifest`
- **Dependencies**: Resource compiler and `test.manifest`.
- **Integration role**: Enables activation context tests (`test_actctx` in `path.c`) to validate manifest-based redirection.
- **Risks**: Resource omission/bad ID breaks actctx coverage silently at runtime.
- **Study notes**: Small but essential glue between XML manifest content and runtime actctx tests.

## `sources/gaming/wine/dlls/kernelbase/tests/security.c`
- **Purpose**: Tests `DeriveCapabilitySidsFromName` and verifies SID derivation against `RtlDeriveCapabilitySidsFromName`.
- **Important symbols/config**:
  - `pDeriveCapabilitySidsFromName` (`kernelbase`) and `pRtlDeriveCapabilitySidsFromName` (`ntdll`).
  - Confirms returned counts (`group_sid_count`, `sid_count`) and byte-level SID equality (`memcmp`).
- **Dependencies**: Security SID routines (`RtlSubAuthorityCountSid`, `RtlLengthRequiredSid`), `LocalFree` ownership behavior.
- **Integration role**: Guards correctness of capability SID derivation used by app-container/capability security checks.
- **Risks**: Uses fixed input (`"test"`); broader namespace/case/localization variations not covered.
- **Study notes**: Good example of validating high-level API output against lower-level authoritative routine.

## `sources/gaming/wine/dlls/kernelbase/tests/sync.c`
- **Purpose**: Tests synchronization primitives (`WaitOnAddress`, `WakeByAddress*`) and `Sleep` timing behavior.
- **Important symbols/config**:
  - Thread helper `test_WaitOnAddress_func` decrements shared `address` via `InterlockedCompareExchange`.
  - Validates invalid-arg behavior, waiter wake semantics (`WakeByAddressAll` vs `WakeByAddressSingle`), timeout/error codes.
  - `test_Sleep()` uses `QueryPerformanceCounter/Frequency` and `NtQueryTimerResolution` before/after 50×`Sleep(1)`.
- **Dependencies**: `kernelbase.dll` exports, `ntdll` timer resolution API, scheduler timing.
- **Integration role**: Ensures user-mode wait/wake and timing semantics match Windows enough for lock-free/threaded apps.
- **Risks**:
  - Timing test can be sensitive to host load/resolution changes (mitigated with broad bounds and extra slack).
  - Multi-thread wake tests assume bounded scheduling delays.
- **Study notes**: Contains explicit check that `WaitOnAddress` should not be in `kernel32.dll` for this target layout.

## `sources/gaming/wine/dlls/kernelbase/tests/test.manifest`
- **Purpose**: Manifest declaring test assembly and referenced file `testdll.dll`.
- **Important symbols/config**:
  - `<assemblyIdentity name="Firefly" version="16.0.0.0" ... />`
  - `<file name="testdll.dll" />`
- **Dependencies**: Embedded by `rsrc.rc`; consumed by activation context APIs.
- **Integration role**: Provides data for `FindActCtxSectionStringW`/`QueryActCtxW` assertions in `test_actctx()`.
- **Risks**: Any filename/identity mismatch invalidates expected redirection/assembly lookup behavior.
- **Study notes**: Keep manifest and resource embedding in sync when adjusting actctx-related tests.

