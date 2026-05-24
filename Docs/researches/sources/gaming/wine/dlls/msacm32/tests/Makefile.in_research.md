# Research: sources/gaming/wine/dlls/msacm32/tests/Makefile.in

Source group: `group-019047-3f042b2a5595`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msacm32/tests/Makefile.in`
- **Purpose**: Declares the Wine test module build inputs for `msacm32` tests.
- **Important symbols/config**:
- `TESTDLL = msacm32.dll` binds tests to the `msacm32` target.
- `IMPORTS = msacm32 winmm` links test runtime against ACM + multimedia APIs.
- `SOURCES = msacm.c` indicates a single C test source file.
- **Dependencies**: Wine build system conventions (`Makefile.in` variables), `msacm32` and `winmm` DLL exports.
- **Integration role**: Minimal glue so the Wine test harness compiles and runs `msacm.c` as the module’s test payload.
- **Risks**: If import list or `TESTDLL` drifts from actual tested APIs, tests may compile but fail at runtime or miss coverage.
- **Study notes**: This file is straightforward; most behavior is fully defined in `msacm.c`.

### `sources/gaming/wine/dlls/msacm32/tests/msacm.c`
- **Purpose**: Comprehensive conformance/behavioral tests for Audio Compression Manager APIs (`acm*`) in `msacm32`, including parameter validation, format enumeration, stream conversion, and driver callback behavior.
- **Important symbols/configuration**:
- Callback probes: `FormatTagEnumProc`, `FormatEnumProc`, `DriverEnumProc` validate enum-time invariants and error handling.
- Metric helpers: `get_metric`, `check_count`, `driver_tests` exercise `acmMetrics`, `acmDriverEnum`, `acmDriverDetailsA`, `acmDriverOpen/Close/ID`.
- Stream tests: `test_prepareheader`, `test_convert` validate `acmStreamPrepareHeader`, `acmStreamConvert`, `acmStreamUnprepareHeader`, `acmStreamOpen/Close`.
- Format tests: `test_acmFormatSuggest`, `test_acmFormatTagDetails`, `test_acmFormatChoose`.
- MP3 edge cases: `test_mp3` stresses `MPEGLAYER3WAVEFORMAT` combinations and historical Windows behavior.
- Synthetic driver path: `acm_driver_func` + `test_acmDriverAdd` track message flow/counters for `acmDriverAddA`.
- Data fixtures: `expected_output[]` defines deterministic PCM conversion expectations across channel-depth-rate transformations.
- Compatibility annotations: pervasive `todo_wine`, `todo_wine_if`, `broken(...)` encode known Wine-vs-Windows divergences.
- **Dependencies**:
- Wine test harness (`wine/test.h`, `ok`, `todo_wine`, `broken`, `START_TEST`).
- Win32 multimedia/ACM headers (`mmsystem.h`, `mmreg.h`, `msacm.h`, `msacmdrv.h`).
- Heap and process APIs (`HeapAlloc`, `HeapFree`, `GetProcessHeap`), driver message constants (`DRV_*`, `ACMDM_*`).
- **Integration role**: Acts as regression guardrail for `msacm32` implementation fidelity, especially API contract details and codec/driver interactions that affect app compatibility.
- **Risks**:
- High environment sensitivity (installed codecs/drivers, decode-only drivers, host architecture, Windows-version-specific semantics).
- Some assertions intentionally tolerate multiple outcomes; strictness changes can break CI unexpectedly.
- `test_acmDriverAdd` is intentionally last due to codec lookup/order side effects.
- **Study notes**:
- Read in layers: driver enumeration/metrics first, then format suggestion/details, then stream lifecycle/conversion.
- Track all `todo_wine`/`broken` sites as known behavioral gaps and version quirks.
- `expected_output[]` is the core oracle for PCM conversion correctness; changes here imply algorithmic behavior changes, not just API plumbing.

