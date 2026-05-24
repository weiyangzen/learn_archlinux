# Research: sources/gaming/wine/dlls/ktmw32/ktmw32_main.c

Source group: `group-018978-1d6f7577dc52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ktmw32/Makefile.in`
- **Purpose**: Declares Wine build metadata for `ktmw32.dll`.
- **Important symbols/configuration**:
  - `MODULE = ktmw32.dll`
  - `SOURCES = ktmw32_main.c`
- **Dependencies**: Implicitly depends on Wine’s DLL build system and the single C translation unit.
- **Integration role**: Wires this DLL into Wine’s build graph as a minimal implementation unit for KTM (Kernel Transaction Manager) Win32 API surface.
- **Risks**:
  - Single-source build means all exported behavior is concentrated in one file; missing implementations remain unresolved at runtime via stubs.
- **Study notes**:
  - Useful as a scope indicator: this module is intentionally thin and likely incomplete by design.

## `sources/gaming/wine/dlls/ktmw32/ktmw32.spec`
- **Purpose**: Defines exported `ktmw32` API entry points and calling conventions for Wine.
- **Important symbols/configuration**:
  - Implemented exports: `CommitTransaction(ptr)`, `CreateTransaction(ptr ptr long long long long wstr)`, `RollbackTransaction(ptr)`.
  - Most other KTM APIs are marked `stub` (e.g., enlistment/resource manager/transaction manager and async variants).
  - Uses `@ stdcall` annotations to match Win32 ABI expectations.
- **Dependencies**:
  - Depends on corresponding C implementations for non-stub exports.
  - Relies on Wine loader/export machinery to expose symbols exactly as specified.
- **Integration role**:
  - Acts as the contract between Windows apps and Wine’s `ktmw32.dll`; currently provides a partial compatibility layer.
- **Risks**:
  - Large stub surface can break apps that expect full KTM behavior.
  - ABI/signature mismatches here would cause hard runtime failures.
- **Study notes**:
  - This file is the fastest way to assess API coverage gaps and prioritize missing functionality.

## `sources/gaming/wine/dlls/ktmw32/ktmw32_main.c`
- **Purpose**: Minimal implementation of selected KTM APIs by forwarding to NT native transaction syscalls.
- **Important symbols/configuration**:
  - `set_ntstatus(NTSTATUS)`: converts NTSTATUS to Win32 `LastError` via `RtlNtStatusToDosError`/`RtlSetLastWin32Error`.
  - `get_nt_timeout(LARGE_INTEGER*, DWORD)`: maps millisecond timeout to relative NT timeout (`-10000 * ms`), returns `NULL` for `INFINITE`.
  - `CommitTransaction(HANDLE)`: calls `NtCommitTransaction(transaction, TRUE)`.
  - `CreateTransaction(...)`: builds `OBJECT_ATTRIBUTES`, optional inherit/security settings, description `UNICODE_STRING`, then calls `NtCreateTransaction(...)`; returns `INVALID_HANDLE_VALUE` on failure.
  - `RollbackTransaction(HANDLE)`: calls `NtRollbackTransaction(transaction, TRUE)`.
- **Dependencies**:
  - Wine/NT headers: `windef.h`, `winbase.h`, `winternl.h`.
  - NT APIs: `NtCommitTransaction`, `NtCreateTransaction`, `NtRollbackTransaction`.
  - RTL helpers: `RtlInitUnicodeString`, `InitializeObjectAttributes`, error conversion functions.
- **Integration role**:
  - Bridges user-mode Win32 `ktmw32` calls to underlying NT transaction primitives, supplying basic transactional handle lifecycle operations.
- **Risks**:
  - `NtCreateTransaction` desired access is `0 /* FIXME */`, suggesting incomplete access-right handling and potential behavioral mismatch vs Windows.
  - Sparse parameter validation may differ from native edge-case semantics.
  - Unimplemented APIs in `.spec` limit practical KTM interoperability.
- **Study notes**:
  - Good starting point for extending coverage: implement spec stubs incrementally and align access masks/flags with Windows behavior.
  - Error-path behavior is centralized in `set_ntstatus`, so changes there affect all implemented exports.

