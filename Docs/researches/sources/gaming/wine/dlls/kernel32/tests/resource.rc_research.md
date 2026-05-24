# Research: sources/gaming/wine/dlls/kernel32/tests/resource.rc

Source group: `group-018957-2de25cd4c9ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernel32/tests/profile.c`
- **Purpose:** Extensive conformance tests for Win32 profile/INI APIs in `kernel32` (`Get/WritePrivateProfile*`, section/section-name enumeration, struct serialization, cache refresh, sharing semantics, registry `IniFileMapping` behavior).
- **Important symbols/config:**
  - Constants: `KEY`, `SECTION`, `TESTFILE*`.
  - Helpers: `check_profile_string_()`, `check_registry_value_()`, `create_test_file()`, `check_file_data()`.
  - Major test blocks: `test_profile_int`, `test_profile_string`, `test_profile_sections`, `test_profile_sections_names`, `test_profile_existing`, `test_profile_refresh`, `test_WritePrivateProfileString`, `test_profile_struct`, `test_registry_mapping`.
- **Dependencies:** Win32 file APIs, profile APIs, registry APIs, security descriptor APIs (`sddl.h`), Wine test macros (`ok`, `todo_wine`, `broken`, `skip`).
- **Integration role:** Defines expected Windows-compatible edge behavior for INI parsing/writing/caching and registry-backed mapping; acts as regression guard for Wine’s profile implementation.
- **Risks/fragility:**
  - Many OS-version-specific assertions (`broken`, `todo_wine`) and historical differences (Win98/NT4/Win7) can be brittle.
  - Heavy reliance on filesystem/registry side effects and path semantics (`C:/windows/...`, relative names) can vary by environment/permissions.
  - Cache-timing sensitivity (`Sleep(2500)`).
- **Study notes:** Focus first on registry mapping prefixes (`USR:`, `SYS:`), deletion semantics (`NULL` key/string), and section/key enumeration truncation rules (double-null termination behavior).

## `sources/gaming/wine/dlls/kernel32/tests/resource.c`
- **Purpose:** Tests resource update/query behavior, including PE section rewriting by `Begin/Update/EndUpdateResource`, resource lookup error codes, and MUI metadata parsing (`GetFileMUIInfo`).
- **Important symbols/config:**
  - PE layout constants: `page_size`, `rva_rsrc_start`, `max_sections`.
  - Section templates: `sh_rodata_*`, `sh_rsrc_*`, `sh_junk*`.
  - Variant matrix: `sec_variants` with expected post-update layouts (`chk_none/delete/version/bigdata`).
  - Builders/verifiers: `build_exe()`, `check_exe()`, `create_test_dll()`.
  - MUI fixtures: `ln_mui_res`, `en_mui_res`.
- **Dependencies:** PE/COFF structures from Windows headers, resource APIs, file mapping APIs, Wine test framework.
- **Integration role:** Validates that Wine resource mutation logic matches Windows behavior in tricky image-layout scenarios and MUI metadata interpretation.
- **Risks/fragility:**
  - Low-level PE assumptions (section alignment/RVA/raw offsets) are easy to regress.
  - Some behavior differs across Windows generations; tests already encode this with `broken(...)`.
  - Internal-structure probing (`QUEUEDUPDATES`) is implementation-sensitive.
- **Study notes:** The `sec_variants` table is the core model; read it before following `build_exe()` and `check_exe()` to understand expected transformations.

## `sources/gaming/wine/dlls/kernel32/tests/resource.rc`
- **Purpose:** Provides compiled resources consumed by `resource.c` tests.
- **Important symbols/config:**
  - Menu resource ID `1`, type `MENU`, language `LANG_GERMAN/SUBLANG_DEFAULT`.
  - Manifest resource: `124 24 wine_test.manifest` (`24` = manifest RT type).
- **Dependencies:** Resource compiler input (`windef.h`, `wine_test.manifest` via `@makedep`).
- **Integration role:** Supplies known in-module resources so `FindResource/FindResourceEx` language/type/name tests have deterministic fixtures.
- **Risks/fragility:** Changing IDs, language, or manifest entry breaks expected lookup/error-code paths in `resource.c`.
- **Study notes:** This file is minimal but critical; treat resource IDs/types as test ABI.

## `sources/gaming/wine/dlls/kernel32/tests/sync.c`
- **Purpose:** Broad synchronization and APC behavior suite for kernel32/ntdll primitives: waits, mutex/event/semaphore/timer objects, timer queues, condition variables, SRW locks, InitOnce, barriers, critical sections, APC delivery, and edge deadlock scenarios.
- **Important symbols/config:**
  - Runtime-resolved function pointers (`GetProcAddress`) for optional APIs (`InitOnce*`, condvars, SRW, barriers, `QueueUserAPC2`, `Nt*` calls).
  - `init_fastcall_thunk()` and `call_func4` on i386 for `RtlInterlockedPushListSList` calling convention.
  - Large scenario tests: `test_timer_queue`, `test_WaitForSingleObject`, `test_WaitForMultipleObjects`, `test_initonce`, `test_condvars_*`, `test_srwlock_*`, `test_barrier`, `test_apc_deadlock`, `test_crit_section`.
  - Child-mode branch in `START_TEST(sync)` for `apc_deadlock` subprocess.
- **Dependencies:** `kernel32` + `ntdll` APIs, multithreading primitives, SEH/vectored exception handling, Wine test macros.
- **Integration role:** Acts as a high-value compatibility/regression net for concurrency semantics and return/error-code parity with Windows, including many historical quirks.
- **Risks/fragility:**
  - Timing-sensitive logic (`Sleep`, short waits, race orchestration) can produce flaky behavior under load/slow CI.
  - Some tests intentionally stress undefined/edge states (invalid handles, recursive SRW patterns, APC in waits).
  - Platform/version differences handled by `todo_wine`, `broken`, and optional API guards; gaps here are common regression points.
- **Study notes:** Start with `START_TEST(sync)` to map execution order, then study grouped domains (wait/APC, timer queues, InitOnce/condvar/SRW/barrier). The sequence-counter tests (`condvar_seq`, `srwlock_seq`) encode expected happens-before relationships.

