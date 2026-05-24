# Research: sources/gaming/wine/dlls/ntdll/tests/virtual.c

Source group: `group-019256-3b6d1e82a5be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/tests/virtual.c`

### Purpose
This is Wine’s `ntdll` virtual-memory conformance test suite. It validates low-level NT memory APIs and related ABI behavior against Windows semantics, including allocation/free/protect/map rules, placeholder mechanics, stack growth, syscall thunk behavior, query classes, and newer write-to-executable-memory protections.

### Important symbols and configuration
- `START_TEST(virtual)`: entrypoint; resolves optional exports with `GetProcAddress`, initializes `page_size`, `is_wow64`, `sbi`, then runs all test blocks.
- Global function pointers gate optional/new APIs:
  - `pNtAllocateVirtualMemoryEx`, `pNtMapViewOfSectionEx`, `pNtSetInformationVirtualMemory`
  - `pRtlCreateUserStack`, `pRtlCreateUserThread`, `pRtlFreeUserStack`
  - `pRtlGetEnabledExtendedFeatures`, `pGetEnabledXStateFeatures`
  - arch-specific `pRtlGetNativeSystemInformation`, `pRtlIsEcCode`
- Helper utilities:
  - `create_target_process("sleep")` creates child process for cross-process mapping tests.
  - `get_zero_bits()` / `get_zero_bits_mask()` model `ZeroBits` semantics.
  - `check_region_size_()` wraps `NtQueryVirtualMemory(MemoryBasicInformation)` assertions.
  - `perform_relocations()` applies PE base relocations for mapped image thunk tests.
- Major test groups:
  - `test_NtAllocateVirtualMemory`, `test_NtAllocateVirtualMemoryEx`, `..._address_requirements`
  - `test_NtFreeVirtualMemory`, `test_NtProtectVirtualMemory`
  - `test_RtlCreateUserStack` + stack growth worker threads
  - `test_NtMapViewOfSection`, `test_NtMapViewOfSectionEx`
  - `test_prefetch` (`VmPrefetchInformation`)
  - `test_user_shared_data` (KUSER_SHARED_DATA/XSTATE)
  - `test_syscalls`, `test_invalid_syscalls`, `test_syscall_numbers`, `test_syscall_abi`
  - `test_query_region_information`, `test_query_image_information`
  - `test_exec_memory_writes` (Process/ThreadManageWritesToExecutableMemory)

### Dependencies
- Wine test framework: `wine/test.h` (`ok`, `todo_wine`, `broken`, `win_skip`, context helpers).
- NT headers and structs: `winternl.h`, `ddk/wdm.h`, NTSTATUS constants.
- Win32 APIs for setup/IO/process/thread/file mapping (`CreateProcessA`, `CreateFileMapping`, `ReadProcessMemory`, etc.).
- Architecture-conditional decoding of syscall stubs in `get_syscall_id()` for x86/x64/arm/arm64 patterns.
- Assumes Windows system DLL files exist at `c:\windows\system32\...` for image mapping tests.

### Integration role
- Acts as behavioral spec coverage for Wine `ntdll` virtual memory and syscall surface.
- Encodes version/arch compatibility expectations with `broken(...)` and `todo_wine`, documenting known divergence regions and legacy Windows quirks.
- Cross-process and image-mapping cases exercise both user-mode contract and kernel-facing semantics used by many higher-level components.

### Risks and fragile areas
- Highly platform-sensitive:
  - Different outcomes by OS version, WoW64 mode, architecture, and CPU features (AVX/ARM64EC).
  - File-path and image-layout assumptions may fail in constrained/nonstandard environments.
- Flakiness potential:
  - Race/timing around spawned process lifetime (`Sleep(5000)` sentinel).
  - Guard-page/stack-growth behavior is subtle and partially marked `todo_wine`.
- Dangerous mutation tests:
  - Runtime patching syscall IDs (`test_invalid_syscalls`) and changing page protections can expose emulator/kernel inconsistencies.
- Pattern-based syscall decoding may break with new thunk encodings, creating false negatives in `test_syscall_numbers`.

### Study notes
- Read in thematic order, not file order: allocation/free/protect -> section mapping -> placeholders -> query classes -> stack mechanics -> syscall thunk/ABI -> executable-write protections.
- Treat `todo_wine` as implementation backlog hints; treat `broken(...)` as observed Windows variance, not strict failures.
- `ZeroBits`, placeholder split/coalesce, and `MemoryRegionInformation` tests are especially valuable for matching edge-case NT semantics.
- `test_exec_memory_writes` is a modern security-behavior probe; it couples process/thread info classes with dirty-page state and vectored exception flow.

