# Research: sources/gaming/wine/dlls/fltmgr.sys/fltmgr.sys.spec

Source group: `group-018831-60b142f135ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/fltmgr.sys/Makefile.in`
- **Purpose**: Build recipe for Wine’s `fltmgr.sys` module (Filter Manager kernel-driver shim).
- **Important configuration**:
  - `MODULE = fltmgr.sys`: builds as a native-subsystem driver-style module.
  - `IMPORTLIB = fltmgr`: exports import library name used by linkers/consumers.
  - `EXTRADLLFLAGS = -Wl,--subsystem,native`: marks binary as native subsystem, matching kernel/driver-style loading expectations.
  - `IMPORTS = ntoskrnl`: explicit dependency on kernel-style APIs from Wine’s `ntoskrnl` layer.
  - `SOURCES`: only `fltmgr.sys.spec` + `main.c`, indicating a mostly API-surface shim.
- **Dependencies**: Wine build system conventions for dlls/sys modules; `ntoskrnl` import target must provide pool/RTL/security primitives used in `main.c`.
- **Integration role**: Declares and wires the minimal module so other components expecting `fltmgr.sys` symbols can link/load.
- **Risks**:
  - Very small source set suggests incomplete behavior; likely compatibility-only for callers that need symbols present.
  - Native subsystem flag can hide user-mode assumptions if callers misuse APIs.
- **Study notes**:
  - Cross-check how Wine loads `.sys` modules and resolves import libraries for kernel-style exports.
  - Track future changes in `ntoskrnl` ABI expectations; this module is tightly coupled to it.

### `sources/gaming/wine/dlls/fltmgr.sys/fltmgr.sys.spec`
- **Purpose**: Export table specification for `fltmgr.sys` API surface.
- **Important symbols/configuration**:
  - Large set of `@ stub` exports for Filter Manager APIs (context, volume, file, oplock, communication port, I/O helpers).
  - Implemented/non-stubbed entries include:
    - `FltAcquirePushLockExclusive`
    - `FltBuildDefaultSecurityDescriptor`
    - `FltDeletePushLock`
    - `FltFreeSecurityDescriptor`
    - `FltGetRoutineAddress`
    - `FltInitializePushLock`
    - `FltRegisterFilter`
    - `FltReleasePushLock`
    - `FltStartFiltering`
    - `FltUnregisterFilter`
  - Calling conventions/signatures are declared here; runtime behavior lives in `main.c`.
- **Dependencies**: Must stay consistent with `ddk/fltkernel.h` declarations and consumers expecting Windows-like symbol names/ABI.
- **Integration role**: Primary compatibility contract for modules/drivers importing `fltmgr` entry points under Wine.
- **Risks**:
  - High stub ratio: callers may “succeed to load” but fail functionally at runtime.
  - Signature drift risk if spec entries diverge from headers/Windows ABI.
- **Study notes**:
  - Map which stubs are most commonly hit by real-world mini-filter drivers to prioritize implementation.
  - Validate spec ordinal/name behavior against Wine conventions if binary compatibility issues appear.

### `sources/gaming/wine/dlls/fltmgr.sys/main.c`
- **Purpose**: Minimal implementation of selected `fltmgr.sys` exports; mostly scaffold/stub behavior for compatibility.
- **Important symbols/behavior**:
  - `DriverEntry(...)` logs and returns `STATUS_SUCCESS` unconditionally.
  - Push-lock APIs (`FltInitializePushLock`, `FltDeletePushLock`, `FltAcquirePushLockExclusive`, `FltReleasePushLock`) are stubbed (`FIXME`) with no locking semantics.
  - `FltRegisterFilter(...)` is stubbed but returns success and writes fake handle `0xdeadbeaf` when `filter` is non-null.
  - `FltStartFiltering(...)` returns success without doing filter pipeline setup.
  - `FltUnregisterFilter(...)` stubbed no-op.
  - `FltGetRoutineAddress(...)` dynamically resolves export by name from module handle `fltmgr.sys`.
  - `FltBuildDefaultSecurityDescriptor(...)` is substantive:
    - Allocates/admin+SYSTEM SIDs using `ExAllocatePool`.
    - Builds ACL and DACL-containing security descriptor.
    - Returns allocated descriptor via out-param; freed by `FltFreeSecurityDescriptor(...)`.
- **Dependencies**:
  - Headers: `ntstatus.h`, `winternl.h`, `ddk/fltkernel.h`.
  - Wine debug macros/channels (`WINE_DEFAULT_DEBUG_CHANNEL(fltmgr)`).
  - Kernel-like memory/security APIs via `ntoskrnl` (`ExAllocatePool`, `ExFreePool`, `Rtl*` security functions).
  - `GetModuleHandleW`/`GetProcAddress` for routine lookup.
- **Integration role**:
  - Lets software that checks/loads `fltmgr` exports proceed.
  - Provides a limited real utility in default security descriptor construction and export lookup.
- **Risks**:
  - **Semantic gap**: success-returning stubs can mask missing functionality and cause later hard-to-debug failures.
  - **Concurrency correctness**: push-lock APIs do not lock, so code relying on synchronization may race.
  - **Fake filter handle**: downstream code may treat `0xdeadbeaf` as real and hit undefined behavior.
  - **Security descriptor implementation details**: uses `SECURITY_NULL_SID_AUTHORITY` while setting builtin/system RIDs; worth verifying SID authority choice against expected Windows behavior.
- **Study notes**:
  - Prioritize real implementations for lock/filter lifecycle APIs if targeting mini-filter compatibility.
  - Add behavioral tests around descriptor ACL composition and expected access principals.
  - Audit callers that interpret `STATUS_SUCCESS` as full feature readiness; consider returning `STATUS_NOT_IMPLEMENTED` where safer.

