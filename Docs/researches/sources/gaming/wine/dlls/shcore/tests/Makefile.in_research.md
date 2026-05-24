# Research: sources/gaming/wine/dlls/shcore/tests/Makefile.in

Source group: `group-019432-c43c0e50a0ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/shcore/tests/Makefile.in`

- **Purpose**: Declares the Wine test module build for `shcore.dll` tests.
- **Important symbols/configuration**:
  - `TESTDLL = shcore.dll` ties this test binary to the `shcore` DLL test target.
  - `IMPORTS = advapi32 ole32` declares runtime/import dependencies needed by tests (registry/COM-related APIs).
  - `SOURCES = shcore.c` indicates all test logic lives in one C file.
- **Dependencies**:
  - Build/test harness expects Wine test infrastructure plus imported Win32 libs (`advapi32`, `ole32`).
- **Integration role**:
  - Entry-point metadata for Wine’s test build system; wires `shcore.c` into DLL-specific conformance testing.
- **Risks**:
  - Minimal at file level; incorrect imports here would cause unresolved symbols or runtime skips/failures.
- **Study notes**:
  - This file is purely declarative; behavior analysis is entirely in `shcore.c`.

### FILE: `sources/gaming/wine/dlls/shcore/tests/shcore.c`

- **Purpose**: Conformance tests for `shcore` and related Shell APIs, including string conversion helpers, registry helpers, process reference plumbing, AppUserModelID behavior, and stream size semantics.
- **Important symbols/configuration**:
  - Dynamic proc table via `GetProcAddress` in `init()`:
    - App ID: `SetCurrentProcessExplicitAppUserModelID`, `GetCurrentProcessExplicitAppUserModelID`
    - Process reference: `GetProcessReference`, `SetProcessReference`, `SHGetInstanceExplorer`
    - String conversion: `SHUnicodeToAnsi`, `SHAnsiToUnicode`, `SHAnsiToAnsi`, `SHUnicodeToUnicode`
    - Registry helpers: `SHRegDuplicateHKey`, `SHDeleteKeyA`, `SHGetValueA`, `SHRegGetValueA`, `SHQueryValueExA`, `SHRegGetPathA`, `SHCopyKeyA`
    - Stream/file: `SHCreateStreamOnFileA`, `IStream_Size`
  - Test constants:
    - Registry roots: `REG_TEST_KEY`, `REG_CURRENT_VERSION`
    - Env-var expansion fixtures: `test_path1`, `test_path2`, `test_envvar1`, `test_envvar2`
  - Custom COM object `test_unk` with manual `IUnknown` vtable to verify ref semantics.
  - `START_TEST(shcore)` orchestrates all test cases.
- **Dependencies**:
  - Win32/NT headers and APIs (`windows.h`, `winternl.h`, registry, file, env-var APIs).
  - COM interfaces (`objidl.h`, `objbase.h`, `IStream`).
  - Wine test harness (`wine/test.h`) macros like `ok`, `win_skip`, `ok_`.
  - Cross-DLL interaction with `shell32.dll` (`SHGetInstanceExplorer` lookup).
- **Integration role**:
  - Guards Wine compatibility against native Windows behavior for edge cases:
    - Buffer-length and truncation return contracts.
    - Registry type/expansion behavior (`REG_EXPAND_SZ` -> `REG_SZ` views).
    - Process-global shell reference sharing.
    - Stream size/position behavior under read/write modes.
    - AppUserModelID length validation and storage in process parameters flags/title.
- **Risks**:
  - **Global state mutation**: modifies process env vars and process parameters flags/title; failures could leak state across tests.
  - **Registry side effects**: writes under `HKCU\Software\Wine\Test`; cleanup exists but failed cleanup can pollute host state.
  - **Platform variance**: assumes presence/shape of keys like `HKLM\...\explorer\Shell Folders`; may differ by environment.
  - **Undocumented/internal coupling**: directly inspects/modifies `PEB->ProcessParameters` fields; brittle across implementations.
  - **Behavioral tolerance**: some assertions allow multiple outcomes (e.g., partial expansion cases), indicating implementation divergence risk.
- **Study notes**:
  - `test_process_reference()` validates that setting process reference doesn’t `AddRef` on set, but retrieval paths (`GetProcessReference`, `SHGetInstanceExplorer`) do.
  - Conversion tests are largely about return-value contracts under `NULL`, zero-size buffers, truncation, and NUL termination.
  - Registry tests emphasize expansion semantics and size reporting under insufficient buffer (`ERROR_MORE_DATA`) without clobbering caller data.
  - `test_stream_size()` captures non-obvious behavior: `IStream_SetSize` in read-only mode reports success but doesn’t change underlying file size, while seek position may still change.

