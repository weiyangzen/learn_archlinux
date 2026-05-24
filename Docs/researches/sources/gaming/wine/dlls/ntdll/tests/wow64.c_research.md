# Research: sources/gaming/wine/dlls/ntdll/tests/wow64.c

Source group: `group-019257-a4f7f3a76241`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/tests/wow64.c`

### Purpose
Comprehensive Wine `ntdll` conformance test suite for WoW64/CHPE/ARM64EC behavior.  
It validates architecture reporting, process/thread metadata (PEB/TEB), 32↔64 syscall bridges, cross-process emulator work queues, image mapping machine constraints, and notification hooks used by WOW translation layers (`wow64*`, `xtajit64`).

### Important Symbols / Configuration
- Dynamic imports via `GetProcAddress` into `p*` function pointers (feature-probing runtime surface).
- Global environment flags:
  - `is_win64`, `is_wow64`, `current_machine`, `native_machine`
  - `old_wow64` (legacy Wine WOW64 mode on 32-bit build path)
- Key test groups:
  - `test_query_architectures()` + helpers: `NtQuerySystemInformationEx`, machine matrices.
  - `test_peb_teb()`: TEB/PEB/WOW64 pointer-layout invariants.
  - `test_cross_process_notifications()`, `test_notifications()`: CROSS_PROCESS_WORK_LIST semantics + callback argument verification.
  - `test_image_mappings()`: `NtMapViewOfSectionEx` with `MemExtendedParameterImageMachine`.
  - 64-bit branch: `test_xtajit64()`, `test_cross_process_work_list()`, `test_cpu_area()`, `test_exception_dispatcher()`.
  - 32-bit branch: `test_nt_wow64()`, `test_modules()`, `test_init_block()`, `test_iosb()`, `test_syscalls()`.
  - ARM64EC-specific: `test_suspend_doorbell()`, `test_arm64ec()`.
- Heavy conditional compilation: `_WIN64`, `__arm64ec__`, `__aarch64__`, `__x86_64__`, `__arm__`, etc.

### Dependencies
- Windows NT native APIs (`Nt*`, `Rtl*`, WOW64-specific exports).
- Wine test framework macros (`ok`, `skip`, `todo_wine`, `broken`, contexts).
- Low-level structures from `winternl.h`, `ddk/wdm.h`, processor/image headers.
- Runtime presence of modules/files:
  - `ntdll.dll`, `wow64.dll`, `wow64win.dll`, `wow64cpu.dll` or `xtajit64.dll`
  - system DLL test targets like `version.dll` from `system32/syswow64/sysnative`.

### Integration Role
- Acts as a compatibility contract for Wine’s WoW64 implementation against real Windows behavior.
- Encodes architecture-specific and version-specific expected statuses, pointer layouts, and callback semantics.
- Guards regressions in emulation plumbing: memory notifications, syscall dispatch, CPU-area bookkeeping, exception path hooks.

### Risks / Fragility
- Highly version-sensitive expectations (many `broken()`/`todo_wine` paths).
- Architecture/environment dependence can cause false failures on unsupported hosts.
- Uses process memory patching/hooking (`WriteProcessMemory`, instruction stubs), so failures can be non-local and timing-sensitive.
- Assumes availability/location of system binaries and translator modules.
- Some tests rely on subtle async/sync IO semantics and suspend/resume races.

### Study Notes
- Read top-down by test domain, not linearly:
  1. `init()` capability detection
  2. architecture query tests
  3. PEB/TEB invariants
  4. cross-process work-list + notification pipeline
  5. branch-specific suites (`_WIN64` vs 32-bit)
- Track expected NTSTATUS patterns; this file is effectively a behavioral matrix.
- The cross-process notification helpers (`add_work_item`, `expect_notifications`, list push/pop wrappers) are central for understanding emulator callback contract verification.
- `START_TEST(wow64)` order matters: it reveals intended dependency flow and baseline assumptions before advanced paths.

