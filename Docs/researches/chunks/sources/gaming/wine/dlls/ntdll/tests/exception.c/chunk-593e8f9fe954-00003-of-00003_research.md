## `sources/gaming/wine/dlls/ntdll/tests/exception.c` (chunk `524288-572011`)

### Purpose (in this chunk)
This tail section focuses on validating Windows-compatible `ntdll` exception/context behavior in Wine, especially:
- extended CPU context copy semantics (`RtlCopyContext`, `RtlCopyExtendedContext`)
- xstate/AVX mask + compaction handling
- live thread IP mutation via `SetThreadContext`
- stack backtrace APIs
- `CONTEXT_EXCEPTION_REQUEST` flag behavior across thread states and WoW64 transitions
- vectored exception handler list/layout behavior

### Important symbols and configuration
- `check_changes_in_range_()` + `struct modified_range`:
  - core byte-level validator using sentinels (`0xcc` source, `0xdd` destination).
  - verifies exactly which `CONTEXT` bytes are expected to change per flag set.
- `test_copy_context()`:
  - tables: `ranges_amd64`, `ranges_x86`, `tests[]`, `arch_flags[]`.
  - exercises combinations of `CONTEXT_*` flags, xstate availability, and buffer size edge cases.
  - validates `Mask`/`CompactionMask` rules and partial-copy behavior.
- `IP_REG(ctx)` macro + `test_set_live_context()`:
  - arch-dependent instruction pointer field (`Eip`/`Rip`).
  - checks repeated live IP rewrites on a running thread.
- `test_backtrace()`:
  - validates `RtlCaptureStackBackTrace` count/hash and module resolution via `RtlPcToFileHeader`.
- `test_context_exception_request()` and helpers:
  - validates `CONTEXT_EXCEPTION_REQUEST`, `CONTEXT_EXCEPTION_REPORTING`, `CONTEXT_SERVICE_ACTIVE`, `CONTEXT_EXCEPTION_ACTIVE` combinations.
  - includes WoW64-specific x86→x64 transition bridge (`call_func64_code`, `call_func64()`).
- `test_RtlAddVectoredExceptionHandler()`:
  - inspects internal vectored handler node (`VECTORED_HANDLER`) including encoded function pointer and link ordering.
- `START_TEST(exception)`:
  - dynamic API loading (`GetProcAddress`) and architecture-specific test dispatch.
  - child-process mode branches for debugger-mediated scenarios and stage-driven tests.

### Dependencies and external interfaces
- Heavy Win32/NT API usage: `GetThreadContext`, `SetThreadContext`, `CreateThread`, `SuspendThread`, `ResumeThread`, `VirtualAlloc`, `VirtualProtect`, `RaiseException`, `Rtl*` and `Nt*` routines.
- Depends on runtime-loaded function pointers (`pRtl*`, `pNt*`, `pInitializeContext`, etc.).
- Architecture gates: `__i386__`, `__x86_64__`, `__aarch64__`, WoW64 detection, `CONTEXT_NATIVE` compatibility, `todo_wine`/`broken()` expected divergences.

### Integration role
This chunk is effectively the orchestration and conformance core for `exception.c`: it wires API discovery + platform detection to a broad matrix of exception/context regression tests, including parent/child debug flows and per-architecture coverage.

### Risks / fragility
- Offset-based byte expectation tables are brittle against structure/layout drift.
- Timing/synchronization sensitivity (`Sleep(30)`, busy-spin on shared flags) can cause flaky behavior.
- Uses internal handler layout assumptions (`VECTORED_HANDLER`) that may vary across OS generations.
- WoW64 mixed-mode code stubs and manual machine code paths are high-risk for subtle platform differences.

### Study notes
- Read alongside earlier chunks for:
  - declarations of globals (`code_mem`, `test_stage`, `hntdll`, function pointer typedefs).
  - stage constants and helper test routines invoked from `START_TEST`.
- For behavior debugging, start with `test_copy_context()` + `check_changes_in_range_()`; they define most of the concrete memory contract checks.
