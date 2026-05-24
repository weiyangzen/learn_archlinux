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
