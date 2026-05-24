# Research: sources/gaming/wine/programs/fsutil/tests/Makefile.in

Source group: `group-020367-a4cf5f20527f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/fsutil/tests/Makefile.in`
- **Purpose**: Defines the Wine test module build for `fsutil` command tests.
- **Important symbols/config**:
  - `TESTDLL = fsutil.exe`: test binary name registered with Wine test infrastructure.
  - `IMPORTS = advapi32 user32`: links Win32 APIs needed by tests/runtime.
  - `SOURCES = fsutil.c`: single test source file.
- **Dependencies**: Wine build system conventions for `programs/*/tests`, and imported system DLLs.
- **Integration role**: Entry point for compiling this test into the repository-wide Wine conformance/regression test suite.
- **Risks**:
  - Minimal here; dependency drift if test source starts using APIs from DLLs not listed in `IMPORTS`.
- **Study notes**:
  - If new test helpers are added (e.g., filesystem/security APIs), verify `IMPORTS` stays complete.

### `sources/gaming/wine/programs/fsutil/tests/fsutil.c`
- **Purpose**: Validates `fsutil hardlink` behavior via end-to-end command execution and filesystem checks.
- **Important symbols/config**:
  - `is_process_elevated()`: checks token elevation using `OpenProcessToken` + `GetTokenInformation(TokenElevationType)`.
  - `runcmd(const char *cmd)`: launches command with `CreateProcessA`, waits up to 5s, returns process exit code (or `260` on launch failure, `1` on forced termination path).
  - `test_hardlink()`: core scenario:
    - create source file
    - run `fsutil`, `fsutil hardlink`, `fsutil hardlink create link file`
    - verify link count via `GetFileInformationByHandle().nNumberOfLinks == 2`
    - negative cases: existing destination and missing source should fail with exit code `1`
    - cleanup (`DeleteFileA`)
  - `START_TEST(fsutil)`: uses temp directory (`GetTempPathA`, `SetCurrentDirectoryA`) then executes test.
- **Dependencies**:
  - Win32 APIs: process, token, file I/O, handle/file info APIs.
  - Wine test framework: `wine/test.h` (`ok`, `win_skip`, `START_TEST`).
  - External command availability: `fsutil` in execution environment.
- **Integration role**: Regression coverage for Wine’s `fsutil` compatibility, especially hardlink semantics and CLI error handling.
- **Risks**:
  - Environment sensitivity: requires `fsutil` presence and sometimes elevation (explicit skip path for older Windows behavior).
  - Fixed 5s timeout may cause flakiness on slow/loaded environments.
  - Exit-code assumptions (`0` success, `1` failure) are implementation/OS-version sensitive.
  - Uses plain filenames (`file`, `link`) in temp dir; collisions are possible if tests run concurrently in same cwd.
- **Study notes**:
  - If extending tests, prefer unique per-test names/directories to reduce cross-test interference.
  - Consider validating stderr/stdout text if CLI contract coverage is needed beyond exit codes.
  - Revisit timeout strategy if sporadic CI failures appear.

