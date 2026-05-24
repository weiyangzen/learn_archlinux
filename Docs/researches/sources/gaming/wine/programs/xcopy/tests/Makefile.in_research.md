# Research: sources/gaming/wine/programs/xcopy/tests/Makefile.in

Source group: `group-020475-cd1b05ddb41a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/programs/xcopy/tests/Makefile.in`

- **Purpose**: Declares the Wine test target for `xcopy` program tests.
- **Important configuration**:
  - `TESTDLL = xcopy.exe`: test module name in Wine’s test build system.
  - `SOURCES = xcopy.c`: single test source file compiled into the test binary.
- **Dependencies**: Relies on Wine’s build/test infrastructure conventions for `TESTDLL` and `SOURCES`.
- **Integration role**: Registers this test unit so it is built and runnable alongside other Wine program tests.
- **Risks**:
  - Minimal file, but test coverage is entirely dependent on `xcopy.c`; no split test sources.
- **Study notes**:
  - This file is only orchestration metadata; behavior expectations are all encoded in `xcopy.c`.

### FILE: `sources/gaming/wine/programs/xcopy/tests/xcopy.c`

- **Purpose**: Functional regression tests for `xcopy.exe` CLI behavior, especially option parsing, date format handling, empty-directory copy semantics, and attribute preservation.
- **Important symbols / behaviors**:
  - `runcmd(const char *cmd)`: helper that launches `xcopy` with `CreateProcessA`, waits up to 5s, returns process exit code, returns `260` if process creation fails.
  - `test_date_format()`: validates `/D:` date parsing accepts U.S. `m-d-y` but rejects `d-m-y` in tested scenarios.
  - `test_parms_syntax()`: stresses switch syntax combinations (`/H/D:...`, `/D.../H`, `/D/S`, `/D/S/E`, `/DSE`, quoting edge case `/\"E\"`, space-containing paths, file-to-self copy).
  - `test_keep_attributes()`: checks default copy clears readonly bit unless `/K` is used.
  - `START_TEST(xcopy)`: test entrypoint; sets temp dir, creates fixture directory/file, runs subtests, cleans up.
- **Dependencies**:
  - Win32 APIs from `windows.h`: process, file, directory, and attribute APIs (`CreateProcessA`, `WaitForSingleObject`, `GetFileAttributesA`, etc.).
  - Wine test framework via `wine/test.h`: `ok`, `trace`, `skip`, `START_TEST`.
  - Runtime dependency on `xcopy` executable being available in test environment.
- **Integration role**:
  - Acts as conformance guard for Wine’s `xcopy` implementation/behavior against Windows-like semantics.
  - Captures parsing/exit-code contracts that other components or scripts may rely on.
- **Risks / fragility**:
  - **Locale/format sensitivity**: date parsing expectations are hard-coded and may vary across environments/Windows versions.
  - **Timing sensitivity**: fixed 5-second wait can cause flaky failures on slow CI; fallback kills process.
  - **Cleanup incompleteness**: relies on successful deletions; failures can leave residue in temp directory.
  - **Known divergence**: one recursive test is commented out due to Wine behavior (`todo_wine` note), indicating unresolved compatibility gap.
- **Study notes**:
  - Exit code `4` is treated as syntax/failure path in several assertions.
  - Test intentionally uses `CREATE_NEW_CONSOLE` due to legacy Windows behavior where non-console stdin breaks `xcopy`.
  - Good file for learning how Wine tests encode real-world command-line quirks rather than pure API-level behavior.

