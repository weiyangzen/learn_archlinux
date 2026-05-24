# Research: sources/gaming/wine/dlls/ntdll/tests/error.c

Source group: `group-019247-06344517510b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/tests/error.c`

### Purpose
This is a Wine conformance test for `RtlNtStatusToDosError` in `ntdll.dll`. It validates that NTSTATUS values map to expected Win32/RPC/SEC/other error codes, with compatibility allowances for older Windows behaviors.

### Important Symbols / Configuration
- `pRtlNtStatusToDosError`: function pointer loaded dynamically from `ntdll.dll`.
- `strict` (global int): enabled when argv contains `strict`; disables fallback acceptance paths.
- `prepare_test()`:
  - Loads `ntdll.dll`, resolves `RtlNtStatusToDosError`.
  - Parses test args via `winetest_get_mainargs`.
  - Skips test if API is unavailable.
- Assertion helpers:
  - `cmp_call`: exact expected mapping.
  - `cmp_call2`: expected or (`!strict` and `ERROR_MR_MID_NOT_FOUND`).
  - `cmp_call3`: one of two expected values (second allowed only if not strict).
  - `cmp_call4`: two expected values, plus optional `ERROR_MR_MID_NOT_FOUND` in non-strict mode.
- Macros `cmp/cmp2/cmp3/cmp4` reduce call verbosity and include status name in failures.
- `run_error_tests()`: massive mapping table covering filesystem, memory, security, RPC, cluster, volume manager, smartcard, SxS, etc.
- `START_TEST(error)`: standard Wine test entry; runs only if setup succeeds.

### Dependencies
- Headers: `ntstatus.h`, `wine/test.h`, `windef.h`, `winbase.h`, `rpcnterr.h`, `winreg.h`, `winternl.h`.
- Runtime: Windows/Wine `ntdll` export availability.
- Test harness: Wine test framework (`ok`, `win_skip`, `winetest_get_mainargs`).

### Integration Role
- Acts as a regression/conformance guard for Wine’s status-to-error translation behavior.
- Encodes Windows-observed mapping nuances so Wine compatibility can be compared against real platform behavior.
- Supports both strict modern-target validation and non-strict legacy-tolerant validation.

### Risks
- Mapping drift: new NTSTATUS/Win32 codes can make this table stale.
- Very large manual table is high-maintenance and prone to copy/paste errors.
- Non-strict fallback (`ERROR_MR_MID_NOT_FOUND`) can mask regressions if used as default.
- Platform variance (legacy Windows differences) complicates deterministic expectations.

### Study Notes
- This file is effectively a canonical mapping corpus for many subsystems; useful for auditing translator behavior.
- The comments at top explicitly acknowledge incomplete/legacy-dependent coverage and the rationale for strict mode.
- If investigating failures, first check whether run mode was strict and whether failure is one of the tolerated legacy alternatives.

