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
