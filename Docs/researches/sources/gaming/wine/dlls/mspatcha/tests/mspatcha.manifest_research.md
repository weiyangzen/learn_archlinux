# Research: sources/gaming/wine/dlls/mspatcha/tests/mspatcha.manifest

Source group: `group-019119-b5d7e2e80646`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mspatcha/tests/Makefile.in`
- **Purpose**: Defines the Wine test module for `mspatcha` patch API tests.
- **Important symbols/config**:
  - `TESTDLL = mspatcha.dll`: test target is tied to mspatcha.
  - `IMPORTS = mspatcha`: links against tested DLL exports.
  - `SOURCES = apply_patch.c mspatcha.rc`: test logic + manifest resource.
- **Dependencies**: Wine test build system, `mspatcha` DLL import library.
- **Integration role**: Build glue that ensures this test suite is compiled and run with Wine’s test harness.
- **Risks**: Minimal; failures here usually surface as missing symbols/build linkage, not runtime patch logic bugs.
- **Study notes**: Start here to confirm what objects/resources are included when extending tests.

## FILE: `sources/gaming/wine/dlls/mspatcha/tests/apply_patch.c`
- **Purpose**: End-to-end and API-contract tests for PatchAPI entry points in `mspatcha.dll` using known binary fixtures.
- **Important symbols/config**:
  - Dynamic function pointers for APIs:
    - `ApplyPatchToFileA/ExA`
    - `ApplyPatchToFileByHandles/Ex`
    - `ApplyPatchToFileByBuffers`
    - `TestApplyPatchToFileA/ByHandles/ByBuffers`
  - `init_function_pointers()` loads exports and detects Windows version via `GetVersion`.
  - Embedded test vectors: old buffers, patch buffers, expected outputs (`windows_output_0`), corrupt/truncated patch scenarios.
  - Flags exercised: `APPLY_OPTION_FAIL_IF_EXACT`, `APPLY_OPTION_TEST_ONLY`.
  - Helpers:
    - temp-file setup/teardown (`setup_test_files`, `delete_test_files`)
    - output verification (`compare_file`)
    - handle closure checks (`file_closed`)
    - progress callbacks (`progress`, `progress_cancel`)
- **Dependencies**:
  - Wine test framework (`wine/test.h`).
  - Win32 file APIs (`CreateFileA`, `ReadFile`, `WriteFile`, `SetFilePointer`, etc.).
  - Patch API headers (`patchapi.h`).
- **Integration role**:
  - Regression suite for Wine’s `mspatcha` behavior against observed Windows behavior.
  - Captures edge/error behavior for file path APIs, handle APIs, and in-memory APIs, including version-specific quirks.
- **Risks**:
  - Uses large hardcoded binary fixtures; difficult to audit/maintain and sensitive to accidental edits.
  - Accepts multiple outcomes in several checks (e.g., `ERROR_SUCCESS` vs patch errors, unchanged last-error), which can hide subtle regressions.
  - Version gating (`win_version`) leaves older-version behavior partially untested.
  - Temp output file (`output_file_temp`) is not explicitly deleted in `delete_test_files`; potential residue.
  - Comment notes missing `mspatchc.dll` limits ability to generate new patches, reducing coverage scalability.
- **Study notes**:
  - Treat this as behavior-spec-by-example for Wine patch semantics.
  - For new tests, follow existing pattern: known byte fixture + explicit last-error + resource/handle cleanup assertions.
  - `ApplyPatchToFileByBuffers` tests are the richest source for parameter-contract expectations.

## FILE: `sources/gaming/wine/dlls/mspatcha/tests/mspatcha.manifest`
- **Purpose**: Declares execution level for the test binary.
- **Important symbols/config**:
  - `requestedExecutionLevel level="asInvoker" uiAccess="false"`.
  - Assembly identity `Wine.mspatcha.Test`.
- **Dependencies**: Windows side-by-side manifest loader.
- **Integration role**:
  - Prevents heuristic UAC elevation prompts tied to installer-like names (notably containing “patch”).
- **Risks**:
  - If omitted/misconfigured, tests may run elevated or fail due to privilege/UI differences, producing noisy false failures.
- **Study notes**:
  - This manifest is a test-stability control, not business logic.

## FILE: `sources/gaming/wine/dlls/mspatcha/tests/mspatcha.rc`
- **Purpose**: Embeds the manifest resource into the test executable.
- **Important symbols/config**:
  - `1 RT_MANIFEST mspatcha.manifest`.
  - `@makedep` comment ensures build dependency tracking.
- **Dependencies**: Resource compiler, `winuser.h`, manifest file.
- **Integration role**:
  - Binds manifest policy into runtime artifact so privilege behavior matches intended test conditions.
- **Risks**:
  - Resource ID/type mismatch would silently drop manifest effect and destabilize runtime behavior.
- **Study notes**:
  - Keep this in sync with manifest filename/location whenever refactoring test resources.

