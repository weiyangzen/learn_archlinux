# Research: sources/gaming/wine/dlls/kernel32/tests/mailslot.c

Source group: `group-018953-f6577188a00a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernel32/tests/loader.c`

- **Purpose:** Large conformance/regression suite for Windows PE loader behavior (image mapping, DLL load/unload semantics, import resolution, TLS/FLS, process shutdown, WOW64 redirection, delay-load, forwarders, section protections, and module list integrity).
- **Important symbols/configuration:**
  - Core globals: `dos_header`, `nt_header_template`, `section`, `page_size`, `is_wow64`, `system_dir`, `syswow_dir`.
  - Dynamic NT/loader entrypoints via `GetProcAddress`: `NtCreateSection`, `NtMapViewOfSection`, `NtQuerySection`, `LdrLoadDll`, `LdrShutdownProcess`, `RtlDllShutdownInProgress`, `ResolveDelayLoadedAPI`, WOW64 APIs, FLS APIs.
  - Image builders/helpers: `create_test_dll()`, `create_test_dll_sections()`, `map_image_section()`, `query_image_section()`.
  - Major test blocks: `test_Loader`, `test_section_access`, `test_import_resolution`, `test_export_forwarder_dep_chain`, `test_ExitProcess`, `test_wow64_redirection`, `test_ResolveDelayLoadedAPI`, `test_dll_file`.
  - Uses `todo_wine`/`broken()` heavily to encode known Windows-version and Wine divergence.
- **Dependencies:**
  - Win32 + ntdll internals (`winternl.h`, section/process info classes, `Ldr*`, `Rtl*`).
  - Wine test framework macros (`ok`, `skip`, `todo_wine`, `winetest_push_context`).
  - PE structures (`IMAGE_NT_HEADERS*`, import/export/tls/reloc directories, COM descriptor).
- **Integration role:** Acts as a high-value behavioral contract for Wine’s loader implementation in `kernel32/ntdll` boundary areas; catches regressions in low-level mapping/protection, import binding, loader lock behavior, and architecture-specific load rules.
- **Risks / fragility points:**
  - Highly version-dependent expectations (XP→Win10+), many conditional pass criteria.
  - Some tests intentionally mutate malformed PE metadata and note loader-state corruption risk; `test_Loader()` is deliberately last.
  - Concurrency/deadlock scenarios (`ExitProcess`, lock ownership) are timing-sensitive and can be flaky.
  - Architecture/WOW64 branches are complex; assumptions differ by `Machine`, bitness, and IL-only flags.
- **Study notes:**
  - Start from `START_TEST(loader)` to see execution order and child-process mode.
  - Track helper-generated PE layouts first (`create_test_dll*`) before reading individual assertions.
  - For shutdown/lock behavior, follow `child_process()` + `dll_entry_point()` phases (`test_dll_phase` 0..7).
  - For dependency graphs, inspect forwarder-chain generation in `gen_forward_chain_testdll()` and `subtest_export_forwarder_dep_chain()`.

## `sources/gaming/wine/dlls/kernel32/tests/mailslot.c`

- **Purpose:** Regression tests for mailslot IPC semantics: creation/open rules, share/access behavior, read/write semantics, queue metadata, timeouts, and NT-layer API status mapping.
- **Important symbols/configuration:**
  - Test path constants: DOS path `\\\\.\\mailslot\\wine_mailslot_test` and NT path `\\??\\MAILSLOT\\wine_mailslot_test`.
  - Main routine: `mailslot_test()` (invoked by `START_TEST(mailslot)`).
  - Key APIs: `CreateMailslotA`, `GetMailslotInfo`, `CreateFileA`, `ReadFile`, `WriteFile`, `NtReadFile`, `NtWriteFile`, `NtCreateMailslotFile`, `NtQueryInformationFile(FileMailslotQueryInformation)`.
  - Validates queued-message ordering, zero-length message handling, and `WaitForSingleObject` signaling behavior.
- **Dependencies:**
  - Win32 file/mailslot APIs plus NT syscall-layer equivalents.
  - `FILE_MAILSLOT_QUERY_INFORMATION`, `IO_STATUS_BLOCK`, `OBJECT_ATTRIBUTES` from `winternl`.
  - Wine test macros (`ok`, `todo_wine`).
- **Integration role:** Provides compatibility checks for kernel32/ntdll mailslot implementation and ensures Win32-visible behavior matches native edge cases (errors, async semantics, share mode quirks).
- **Risks / fragility points:**
  - Some expected outcomes are OS-version specific (noted Vista/Win<8 differences).
  - Timeout assertions use elapsed wall-clock thresholds (`>= 900ms`) and can be sensitive under load/slow CI.
  - Mixed Win32 vs NT status expectations require careful interpretation (`ERROR_*` vs `STATUS_*` paths).
- **Study notes:**
  - Read in three passes: invalid handle/name tests, single-reader/multi-writer queue behavior, then NT async/query tests.
  - Pay attention to places where IO status block is expected to remain unchanged on immediate failure.
  - `todo_wine` markers indicate known divergence hotspots worth targeting for implementation parity.

