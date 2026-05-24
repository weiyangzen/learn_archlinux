# Research: sources/gaming/wine/dlls/ntdll/tests/exception.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/ntdll/tests/exception.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/ntdll/tests/exception.c/chunk-593e8f9fe954-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/ntdll/tests/exception.c/chunk-593e8f9fe954-00002-of-00003_research.md` |
| 3 | 524288-572011 | `Docs/researches/chunks/sources/gaming/wine/dlls/ntdll/tests/exception.c/chunk-593e8f9fe954-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-593e8f9fe954-00001-of-00003`

## `sources/gaming/wine/dlls/ntdll/tests/exception.c` (CHUNK `593e8f9fe954-00001-of-00003`)

### Purpose
This chunk is the core of Wine’s `ntdll` exception-behavior conformance tests. It validates how exceptions, context capture/set, unwind, debugger interaction, APC/callback dispatch, and CPU-state handling behave versus Windows across architectures (`i386`, `x86_64`, partial `arm64ec` handling).

### Important symbols and configuration
- Global runtime-resolved `ntdll` entry points:
  - `pNtGetContextThread`, `pNtSetContextThread`, `pRtlRaiseException`, `pRtlUnwind`, `pRtlUnwindEx`, `pNtContinueEx`, vectored handler APIs, WOW64 APIs, xstate APIs.
- Test control/state globals:
  - `code_mem` (runtime-generated executable test code buffer),
  - `test_stage` (`enum debugger_stages`) for debugger protocol sequencing,
  - `is_wow64`, `old_wow64`, `is_arm64ec`, `apc_flags`, `apc_count`, `got_exception`.
- Architecture-specific test matrices:
  - `exceptions[]` tables (i386 and x86_64 variants) define opcode bytes, expected fault offset/length/status/params/alternates.
- Direct dispatcher hook targets:
  - `pKiUserApcDispatcher`, `pKiUserCallbackDispatcher`, `pKiUserExceptionDispatcher` are patched at runtime to validate stack/layout/context contracts.
- Heavy use of `ok()/skip()/todo_wine()/broken()` indicates intentional version/CPU variance handling.

### Dependencies
- Windows/NT internals headers and APIs (`winternl.h`, `rtlsupportapi.h`, `ddk/wdm.h`, low-level `Nt*`/`Rtl*` calls).
- Wine test framework (`wine/test.h`) for assertions and expected-breakage annotations.
- Inline machine code execution + `VirtualProtect`/`FlushInstructionCache`.
- Debugger API loop (`CreateProcess(DEBUG_PROCESS)`, `WaitForDebugEvent[Ex]`, `ContinueDebugEvent`).

### Integration role
- Acts as a regression/specification anchor for Wine’s exception subsystem.
- Cross-checks user-mode dispatch paths (`KiUser*Dispatcher`), debugger-visible context flags, and unwind semantics.
- Verifies compatibility-sensitive behaviors (breakpoint EIP/RIP fixups, exception parameters, segment register semantics, xstate/AVX state propagation, WOW64 context mapping).

### Key risk areas exposed by tests
- OS-version and CPU variability:
  - Many code paths tolerate alternate statuses/flags/addresses; behavior differs on Win7/2008/older builds and across CPUs.
- Extremely brittle low-level assumptions:
  - Runtime patching of `KiUser*` stubs and stack layout inspection can break with ABI/layout changes.
- Cross-arch complexity:
  - Separate i386/x64 logic plus arm64ec branches increase parity risk.
- Context/unwind correctness hazards:
  - Subtle rules around breakpoint RIP/EIP adjustment, nested/collided unwind, and handler ordering.
- Security-policy interactions:
  - DEP execution tests and `ProcessExecuteFlags` behavior vary by platform policy/permanence.

### Study notes
- Read this file as “behavioral spec by executable probes,” not as reusable library code.
- Start from helpers:
  - `run_exception_test*()`, `prot_fault_handler`, `test_debugger()`, `test_thread_context()`.
- Then map by domain:
  - fault taxonomy (`exceptions[]`), debugger state machine (`enum debugger_stages`), dispatcher hook tests, context/unwind/WOW64/xstate suites.
- This chunk ends mid-function (`test_syscall_clobbered_regs`), so final setup/teardown and remaining scenarios are in later chunks.

### Chunk 2: `chunk-593e8f9fe954-00002-of-00003`

### `sources/gaming/wine/dlls/ntdll/tests/exception.c` (chunk `593e8f9fe954-00002-of-00003`)

**Purpose**
- Exercises deep Windows exception/context semantics in Wine’s `ntdll` test suite, especially around register capture/restore, unwinding, debug events, APC/callback dispatch, and XSTATE handling.
- Uses architecture-specific paths (`x86_64`, `arm`, `aarch64`, plus x86/x64 shared blocks) to validate ABI-accurate behavior.

**Important symbols and configuration**
- Exception/register tests: `test_raiseexception_regs*`, `test_set_context_mxcsr`, `test_restore_context`, `test_rtlraiseexception`.
- Instrumentation callback flow: `test_instrumentation_callback`, `PROCESS_INSTRUMENTATION_CALLBACK_INFORMATION`, inline callback stub in `code_mem`.
- Syscall/debug flow: `find_syscall_nr`, `test_direct_syscalls`, `test_debugger`, `test_debug_service`, `test_fastfail`, `test_breakpoint`, `test_ripevent`, `test_outputdebugstring*`.
- Dispatcher hook tests: `test_KiUserExceptionDispatcher`, `test_KiUserApcDispatcher`, `test_KiUserCallbackDispatcher` (patching dispatcher entry code at runtime).
- Unwind/collision tests: `run_exception_test`, `test_nested_exception`, `test_collided_unwind`.
- Extended context/XSTATE: `test_extended_context`, `test_extended_context_handler`, `pInitializeContext*`, `pRtlGetExtendedContextLength*`, `pSetXStateFeaturesMask`, `pLocateXStateFeature`.
- Feature/compat gates: `is_arm64ec`, `broken(...)`, `todo_wine`, runtime checks for function availability and CPU/XSTATE support.

**Dependencies**
- Native APIs: extensive `Nt*` and `Rtl*` calls (`NtSetContextThread`, `NtContinue`, `NtRaiseException`, `RtlCaptureContext`, `RtlUnwindEx`, etc.).
- Win32 APIs: process/thread/debug/window/event primitives (`CreateProcessA`, `WaitForDebugEvent`, `CreateThread`, `CreateWindowA`, `DestroyWindow`, etc.).
- Runtime code generation: writes raw machine code into executable buffer `code_mem`, then executes and inspects side effects.
- CPU feature probing / XSTATE behavior assumptions (AVX, compaction, XSAVEOPT).

**Integration role**
- Acts as behavioral conformance coverage for Wine’s exception and context machinery.
- Validates parity with Windows across versions/architectures, including known-version deviations (captured via `broken`/`todo_wine` expectations).
- Provides regression protection for low-level dispatcher, unwind, debugger, and context-manipulation logic.

**Risks / fragility**
- Highly offset- and opcode-sensitive (many assertions depend on exact instruction addresses like `code_mem + 0x...`).
- Environment-sensitive: CPU features, OS version differences, privilege requirements (e.g., instrumentation callback setup), WOW64/ARM64EC differences.
- Runtime patching of critical dispatchers (`KiUser*Dispatcher`) is intrusive and must remain tightly scoped to avoid destabilizing tests.
- Chunk ends mid-`test_extended_context`; complete behavior requires next chunk.

**Study notes**
- Read this file as a matrix: feature area × architecture branch.
- Track `test_stage`-driven debugger scenarios; many assertions depend on stage transitions.
- For XSTATE, focus on mask/compaction invariants (`Mask`, `CompactionMask`, feature-specific locate/set APIs).
- For unwind tests, follow frame math and `ExceptionFlags` transitions (`NESTED_CALL`, `UNWINDING`, `COLLIDED_UNWIND`, `TARGET_UNWIND`).

### Chunk 3: `chunk-593e8f9fe954-00003-of-00003`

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
