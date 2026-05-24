# Research: sources/gaming/wine/dlls/advapi32/tests/registry.c

Source group: `group-018427-297ca455f992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/advapi32/tests/registry.c`

- **Purpose:** Large Wine conformance suite for `advapi32` registry behavior, validating API semantics against Windows across ANSI/Unicode, legacy/new APIs, WOW64, HKCR merge behavior, perflib keys, symlinks, notification, key loading/unloading, and edge/error handling.
- **Important symbols/configuration:**
  - Global state: `hkey_main` (test root `HKCU\Software\Wine\Test`), `GLE`, `limited_user`, `is_64bit`, `ptr_size`.
  - Dynamic API pointers loaded in `InitFunctionPtrs()` for optional/versioned APIs (`RegGetValue*`, `RegCopyTreeA`, `RegDeleteTreeA`, `RegDeleteKeyExA`, `RegSetKeyValueW`, `RegLoadMUIString*`, `EnumDynamicTimeZoneInformation`, `NtDeleteKey`, `NtUnloadKey`, etc.).
  - Key helpers: `delete_key()` recursive cleanup, `setup_main_key()`, `check_user_privs()`, `set_privileges()`, `wait_file_available()`, HKCR-handle detection macro `IS_HKCR`.
  - Version-variance controls via `broken(...)`, `todo_wine`, `win_skip`.
- **Dependencies:**
  - Win32/NT registry + security APIs from `advapi32`, `kernel32`, `ntdll`.
  - Wine test framework (`wine/test.h`, `ok`, `todo_wine`, `win_skip`, context helpers).
  - Requires environment manipulation (`SetEnvironmentVariable`), temp filesystem use, token privilege adjustment (`SE_BACKUP_NAME`, `SE_RESTORE_NAME`) for hive tests.
- **Integration role:**
  - `START_TEST(registry)` orchestrates all test blocks and cleanup.
  - Acts as executable behavioral spec for Wine registry implementation and regression guard for subtle Windows-compat details (buffer sizes, null termination, error codes, WOW64 redirection/reflection, HKCR layering).
- **Risks / fragility points:**
  - Highly environment-sensitive: admin vs limited user, 32/64-bit mode, locale/codepage, OS version differences, and privilege availability.
  - Touches `HKLM` and creates/deletes keys (`Software\Wine`, `Classes`, temp hives), so failures can leave residue if interrupted.
  - Some tests explicitly encode known Windows inconsistencies; incorrect cleanup or missing skips can cause flaky CI behavior.
- **Study notes:**
  - Use this file as canonical reference for expected return codes/side effects under odd inputs.
  - `todo_wine` marks currently known Wine mismatches; good starting points for compatibility work.
  - The test order matters because shared state (`hkey_main`, created keys, env vars, privileges) is reused across blocks.

## FILE: `sources/gaming/wine/dlls/advapi32/tests/rsrc.rc`

- **Purpose:** Minimal test resource file providing a `STRINGTABLE` entry (`ID 1 -> "dummy"`).
- **Important symbols/configuration:** One string resource only; no conditional/resource-language complexity in this file.
- **Dependencies:** Resource compiler/link integration for test binary resources.
- **Integration role:** Supplies deterministic resource data for tests that need resource-backed lookup paths (directly or indirectly via module/resource-loading behavior).
- **Risks:** Very low; main risk is build/resource packaging misconfiguration causing resource lookup tests to fail.
- **Study notes:** Keep this file minimal and stable; it is a fixture, not logic.

