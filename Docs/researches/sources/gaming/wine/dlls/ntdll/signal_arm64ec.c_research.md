# Research: sources/gaming/wine/dlls/ntdll/signal_arm64ec.c

Source group: `group-019242-2c209ddcaded`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/ntdll/sec.c`

- **Purpose:** Core NTDLL security implementation for Wine: SID lifecycle/validation, ACL/ACE manipulation, security descriptor conversion (absolute/self-relative), privilege toggling, and SID derivation helpers.
- **Important symbols/config:**
  - `SELF_RELATIVE_FIELD` for relative SD pointer math.
  - `world_sid`, `get_world_access_acl()` used by `RtlNewSecurityObjectEx()` default descriptor creation.
  - Shared ACE builder `add_access_ace()` used by `RtlAddAccessAllowed*`, `Denied*`, `Audit*`, `Mandatory*`, `ProcessTrustLabel*`.
  - Conversion/copy paths: `RtlMakeSelfRelativeSD()`, `RtlSelfRelativeToAbsoluteSD()`, `RtlCopySecurityDescriptor()`.
  - Hash-derived SID creators: `RtlCreateServiceSid()` (SHA-1), `RtlDeriveCapabilitySidsFromName()` (SHA-256).
- **Dependencies:** NTDLL heap/token/syscall APIs (`RtlAllocateHeap`, `NtAdjustPrivilegesToken`, `NtOpen*Token`), Wine exception guards (`__TRY/__EXCEPT_PAGE_FAULT`), and `tomcrypt` hash functions.
- **Integration role:** Foundational compatibility layer for Windows security semantics consumed across object creation, access checks, token/privilege flows, and app-container/service identity behavior.
- **Risks:**
  - Multiple `FIXME`/semi-stubs (`RtlValidRelativeSecurityDescriptor`, object ACE variants, inherit conversion, default NP ACL) can cause behavioral gaps.
  - Some copy/allocation paths don’t robustly unwind on partial failure.
  - Strict/legacy assumptions in SID/ACL math may diverge from Windows edge-case behavior.
- **Study notes:** Follow call chains from high-level descriptor APIs into `add_access_ace()` and conversion functions; compare stubbed paths against modern Windows behavior first.

---

### FILE: `sources/gaming/wine/dlls/ntdll/signal_arm.c`

- **Purpose:** ARM32 exception/signal runtime: context capture/restore, SEH dispatch/unwind, APC/callback dispatchers, `setjmp/longjmp`, thread/bootstrap debugger breakpoints.
- **Important symbols/config:**
  - `virtual_unwind()` + `RtlVirtualUnwind2()` drive frame traversal.
  - `call_seh_handlers()` and `RtlUnwindEx()` implement search/unwind phases.
  - Assembly entrypoints: `KiUserExceptionDispatcher`, `KiUserApcDispatcher`, `KiUserCallbackDispatcher`, `RtlRaiseException`, `RtlUserThreadStart`.
- **Dependencies:** unwind metadata (`RtlLookupFunctionEntry`, `RtlVirtualUnwind*`), TEB exception list fallback handlers, Nt syscalls (`NtContinue`, `NtRaiseException`, token/sysinfo wow64 helpers).
- **Integration role:** Architecture-specific plumbing that makes ARM32 Wine processes follow Windows SEH/unwind semantics and syscall ABI stubs.
- **Risks:**
  - Heavy inline asm + unwind directives are brittle and hard to validate.
  - “hack” TEB-chain fallback indicates non-standard paths.
  - Subtle PC adjustments (`-2` Thumb) are correctness-critical.
- **Study notes:** Verify parity with ARM64 logic for collided-unwind/nested cases; test longjmp, callback, and noncontinuable exception behavior.

---

### FILE: `sources/gaming/wine/dlls/ntdll/signal_arm64.c`

- **Purpose:** ARM64 counterpart of signal/SEH runtime with full context capture, unwind/dispatch, APC/callback dispatch, longjmp, and processor feature reporting.
- **Important symbols/config:**
  - `RtlCaptureContext` writes full GPR/SIMD/FP state.
  - `call_seh_handlers()` and `RtlUnwindEx()` mirror Windows EH flow.
  - `RtlIsProcessorFeaturePresent()` combines static feature mask + runtime bitmap from `SystemProcessorFeaturesBitMapInformation` via `RtlRunOnceExecuteOnce`.
- **Dependencies:** Nt syscalls, unwind APIs, TEB stack metadata, optional `pWow64PrepareForException` hook.
- **Integration role:** Main ARM64 execution-time exception model for Wine-native ARM64 processes.
- **Risks:**
  - Correctness relies on precise instruction-size assumptions (`pc -= 4` when unwound-to-call).
  - APC dispatcher comments indicate TODO/FIXME context concerns.
  - Feature reporting depends on kernel query availability and shared-data consistency.
- **Study notes:** Compare unwind/dispatcher behavior against ARM32 and ARM64EC for shared bugs; prioritize stress tests on nested/collided unwinds.

---

### FILE: `sources/gaming/wine/dlls/ntdll/signal_arm64ec.c`

- **Purpose:** Hybrid ARM64EC runtime bridging x64 semantics on ARM64: exception dispatch, context translation, syscall thunking/wrapping, emulator notifications, and arm64x call redirection checks.
- **Important symbols/config:**
  - Dynamic xtajit64 hooks (`pProcessInit`, `pThreadInit`, `pNotifyMemory*`, `pResetToConsistentState`, etc.).
  - `arm64ec_process_init()` sets CHPE/metadata, dispatcher pointers, processor feature emulation, and cross-process work list.
  - Wrapped syscalls (`NtAllocateVirtualMemory*`, `NtProtectVirtualMemory`, `NtMap/UnmapViewOfSection*`, `NtReadFile`, etc.) inject emulator notifications.
  - `arm64x_check_call()` inspects target code patterns (fast-forward/syscall/jmp) and redirects safely.
  - Mixed-context unwind path via `DISPATCHER_CONTEXT_ARM64EC`, `context_arm_to_x64`, `context_x64_to_arm`.
- **Dependencies:** CHPE/ARM64EC metadata structures, unwind engine, Nt syscalls, cross-process work list helpers, emulator runtime exports.
- **Integration role:** Critical compatibility layer enabling ARM64EC execution model, x64 interop, and coherent memory/code-state notifications to emulation components.
- **Risks:**
  - Very high complexity at ABI boundaries (ARM64, ARM64EC, AMD64 contexts).
  - Notification paths may fail silently (e.g., no free work entries), risking stale emulator state.
  - Self-modifying metadata/protection changes are sensitive to races and loader timing.
- **Study notes:** Trace lifecycle: `LdrInitializeThunk` -> `arm64ec_process_init` -> wrapped syscalls -> `ProcessPendingCrossProcessEmulatorWork`; this is the core mental model.

---

### FILE: `sources/gaming/wine/dlls/ntdll/signal_i386.c`

- **Purpose:** x86 SEH/signal implementation: frame-chain handler walk, context capture/unwind/raise, FPU/debug-register capture, APC/callback/thread bootstrap, and i386 syscall stubs.
- **Important symbols/config:**
  - `struct x86_thread_data` stored in TEB `GdiTebBatch` region for debug regs and selectors.
  - `call_seh_handlers()` for handler search; `__regs_RtlUnwind()` for unwind phase.
  - `save_fpu()`/`save_fpux()` enrich exception context before `NtRaiseException`.
  - Low-level helper `EXC_CallHandler` / `call_exception_handler` includes nested handler frame injection.
- **Dependencies:** FS-based TEB access, inline asm stdcall thunks, Nt wow64 helpers for native-system queries, `NtContinue`/`NtRaiseException`.
- **Integration role:** Legacy x86 execution correctness for Wine on 32-bit paths, including Windows-compatible SEH stack-chain semantics.
- **Risks:**
  - Explicit “hacky” assumptions (notably Shrinker comments) make this path fragile.
  - Classic EBP-chain frame walking (`RtlWalkFrameChain`) can be unreliable with non-frame-pointer code.
  - Manual stack/register manipulation in asm is error-prone and hard to audit.
- **Study notes:** Keep focus on stack-frame validity checks and nested/collided exception behavior; these are the main correctness and security-sensitive areas.

