# Research: sources/gaming/wine/programs/sc/tests/Makefile.in

Source group: `group-020412-3c2299d7383a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/wine/programs/sc/tests/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/sc/tests/Makefile.in)
- **Purpose:** Declares the Wine test target for `sc.exe` and the single test source file.
- **Important symbols/config:**
  - `TESTDLL = sc.exe`: test module binds to the `sc` program test suite.
  - `IMPORTS = advapi32`: links service-control-related Win32 APIs from `advapi32`.
  - `SOURCES = sc.c`: only one test implementation unit.
- **Dependencies:** Wine build/test system conventions (`Makefile.in` variables), `advapi32`.
- **Integration role:** Entry point that wires `sc.c` into Wine’s test runner for the `programs/sc` area.
- **Risks:** Minimal file-level risk; mis-declared imports or source list would silently drop/break tests at build time.
- **Study notes:** Use this file to confirm compilation scope before interpreting test coverage claims.

## [sources/gaming/wine/programs/sc/tests/sc.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/sc/tests/sc.c)
- **Purpose:** Behavioral test suite for `sc create`/`sc delete` semantics, validating exit codes and resulting SCM service configuration.
- **Important symbols/config:**
  - Service fixtures: `TEST_SERVICE_NAME`, `TEST_SERVICE_NAME2`, binary path constants (including boot/system variants).
  - Exit-code aliases: `SC_EXIT_*` map expected `sc.exe` exits to Win32 error codes.
  - Compatibility masks: `BROKEN_*` flags + `todo_wine_if(...)` to mark known Wine divergences.
  - Helpers:
    - `run_sc_exe_()`: launches `sc` command, redirects stdio to `NUL`, waits up to 10s.
    - `check_service_definition_()`: opens created service and validates `QueryServiceConfigA` + delayed-autostart via `QueryServiceConfig2A`.
    - `delete_service_()`: cleanup wrapper around `sc delete`.
    - `test_create_service()`: parameter matrix for `type=`, `start=`, `error=`, `tag=`, `depend=`, `displayname=`, spacing/case behavior.
    - `running_elevated()`: UAC elevation check gate.
- **Dependencies:**
  - Win32 APIs: process/token (`CreateProcessA`, `OpenProcessToken`, `GetTokenInformation`), SCM (`OpenSCManagerA`, `OpenServiceA`, `QueryServiceConfig*`).
  - Wine test framework: `ok`, `todo_wine`, `win_skip`, `broken`, `START_TEST`.
- **Integration role:** Regression/conformance coverage for Wine’s `sc` CLI parsing and service-creation translation into SCM state.
- **Risks:**
  - Requires elevation for create/delete tests; non-elevated runs skip major coverage.
  - Uses fixed 256-byte command buffers with `strcpy/strcat`; safe for current literals but fragile if parameters grow.
  - External-state side effects (real service creation/deletion) can leave residue if interrupted.
  - Timing sensitivity from 10s process wait and forced termination path.
- **Study notes:**
  - Test design separates CLI return-code validation from post-create SCM state validation.
  - “Broken” masks document expected Windows/Wine mismatches and are key when triaging failures.
  - Coverage focuses heavily on `create`; broader `sc` verbs are not represented in this file.

