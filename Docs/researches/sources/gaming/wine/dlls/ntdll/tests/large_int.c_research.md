# Research: sources/gaming/wine/dlls/ntdll/tests/large_int.c

Source group: `group-019248-e700924c7142`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/tests/info.c`

**Purpose**
- Large Wine conformance suite for `ntdll` system/process/thread information APIs, primarily `NtQuerySystemInformation`, `NtQueryInformationProcess`, `NtQueryInformationThread`, and related setters/debug/power/memory calls.
- Encodes Windows-compatible status codes, structure sizes, alignment behavior, and cross-version quirks (XP→Win11, WOW64, ARM64).

**Important symbols / configuration**
- Dynamic API binding via `InitFunctionPtrs()` + `NTDLL_GET_PROC`; test behavior depends on export availability.
- Global environment flags: `is_wow64`, `old_wow64`, and `one_before_last_pid` (used across process-times/handle-count tests).
- Child-process routing in `START_TEST(info)`: `argv[2] == "debuggee:dbgport"` triggers debug-port subtest path.
- Extensive `todo_wine`, `broken(...)`, and `win_skip(...)` markers define known divergence windows and expected platform instability.

**Dependencies**
- Headers: `winternl.h`, `ntddk.h`, `psapi.h`, Win32 APIs, and Wine test framework (`wine/test.h`).
- Uses kernel/user APIs spanning process/thread, VM, debug objects, firmware, CPU topology, affinity, power, token handling, and system debug control.

**Integration role**
- Acts as behavioral spec coverage for many `ntdll` info classes and process/thread info classes.
- Protects compatibility-sensitive edge cases: invalid handles, length mismatch semantics, return-length side effects, structure alignment, and WOW64/native-view differences.
- Cross-validates NT APIs against higher-level APIs in places (e.g., logical processor info, priority mappings).

**Risks / fragility**
- Highly timing-sensitive areas (process/thread enumeration, debug event loops, handle snapshots) can be flaky under load.
- Many checks intentionally accept version-dependent outputs; tightening behavior can regress legacy compatibility.
- Some tests rely on privileged features or policy-dependent system states (DEP, debug, instrumentation callback, token assignment).
- Architecture- and environment-conditional assumptions (x86/x64/ARM64, WOW64 old/new behavior) are easy to break.

**Study notes**
- Read by test family, not linearly: system info, process info, thread info, debug, VM/memory.
- Track status-code contracts first; value-level checks are often secondary and version-gated.
- Pay attention to places where return buffer size/length semantics are part of the contract; these are frequent Wine mismatch points.


## FILE: `sources/gaming/wine/dlls/ntdll/tests/large_int.c`

**Purpose**
- Conformance tests for `ntdll` large-integer helpers and integer conversion APIs:
  `RtlExtendedMagicDivide`, `RtlInt64ToUnicodeString`, `RtlLargeIntegerToChar`, plus i386 helper builtins (`_alldiv`, `_allrem`, etc.).

**Important symbols / configuration**
- `InitFunctionPtrs()` dynamically resolves exports from `ntdll.dll`.
- Data-driven tables:
  - `magic_divide[]` verifies signed/unsigned multiplier+shift division semantics.
  - `largeint2str[]` verifies base conversion outputs, lengths, max-length handling, and error statuses.
- Conversion helpers:
  - `one_RtlInt64ToUnicodeString_test()`
  - `one_RtlLargeIntegerToChar_test()`
- `#ifdef __i386__` block validates compiler-runtime-style arithmetic/shift entrypoints, including runtime-generated call shim (`call_shift_code`).

**Dependencies**
- `winternl.h`, Win32 base types, Wine test macros.
- Runtime dependence on exact `ntdll` export presence and architecture (`__i386__` for builtin arithmetic tests).

**Integration role**
- Serves as numeric correctness baseline for Wine’s RTL integer math and formatting behavior.
- Captures real Windows oddities (buffer-overflow behaviors, base handling, length bookkeeping).

**Risks / fragility**
- Contains known platform-specific instability:
  - Explicit skips for crash-prone 64-bit Vista cases.
  - Commented-out expectations where native behavior is inconsistent/garbage for some large values in bases 2/8/16.
- Length semantics can differ by OS version (`broken_len` handling for newer Windows).

**Study notes**
- Treat the tables as authoritative behavior vectors.
- Prioritize understanding status-code + buffer/length side effects, not just textual conversion result.
- For i386 builtins, the shift tests verify edge behavior for counts beyond word size and sign-extension differences (`_allshr` vs `_aullshr`).

