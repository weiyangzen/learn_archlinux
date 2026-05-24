# Research: sources/gaming/wine/dlls/pdh/tests/Makefile.in

Source group: `group-019326-e89a35c6c3e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/pdh/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for PDH (`pdh.dll`) and its source list.
- **Important configuration**:
  - `TESTDLL = pdh.dll`: this test suite targets the PDH DLL test harness.
  - `IMPORTS = pdh`: links against/imports the PDH implementation under test.
  - `SOURCES = pdh.c`: single test source file.
- **Dependencies**: Wine build/test infrastructure for DLL tests.
- **Integration role**: Registers this PDH conformance test in Wine’s test build so `pdh.c` is compiled/executed as part of DLL validation.
- **Risks**: Minimal; if this file is misconfigured, tests may silently not build/run.
- **Study notes**: Good entry point for locating how Wine wires per-DLL test suites into its build.

### `sources/gaming/wine/dlls/pdh/tests/pdh.c`
- **Purpose**: Comprehensive behavioral/conformance tests for PDH APIs, especially argument validation, handle lifecycle, status code correctness, and Windows-version quirks.
- **Important symbols/configuration**:
  - Dynamic optional API pointers: `pPdhAddEnglishCounterA/W`, `pPdhCollectQueryDataWithTime`, `pPdhValidatePathExA/W`, `pPdhVbGetDoubleCounterValue`.
  - `GETFUNCPTR` macro + `init_function_ptrs()` for runtime feature detection.
  - Locale gate: `is_lang_english()`; entire suite skips if UI language is non-English.
  - Canonical counter/path constants:
    - `\\System\\System Up Time`
    - `\\Processor(_Total)\\% Processor Time`
    - non-existent counter variants for negative tests.
  - Hardcoded expected perf indexes: `% Processor Time` -> `6`, `System Up Time` -> `674`.
- **Dependencies**:
  - Headers: `windows.h`, `pdh.h`, `pdhmsg.h`, `wine/test.h`.
  - Runtime APIs: PDH core APIs plus `kernel32` language APIs (`GetThreadUILanguage`, `GetUserDefaultUILanguage` fallback chain).
- **Integration role**:
  - Acts as a compatibility contract for Wine’s PDH implementation.
  - Encodes Windows differences with `broken(...)` allowances (e.g., Win2K, Win10 <= 1909, Vista+ behavior).
  - Validates both ANSI/Wide variants and optional exports without hard-failing when absent.
- **Risks / fragility points**:
  - **Locale-sensitive**: skipped outside English UI; coverage drops on non-English environments.
  - **Environment-sensitive**: relies on real perf counter names/index mappings and availability.
  - **Version-sensitive**: many assertions depend on historically inconsistent Windows behavior.
  - **Timing/event behavior**: `PdhCollectQueryDataEx` loop waits on event signaling; possible CI flakiness.
  - Includes a deliberately disabled crash-prone case (`if (0)`) for Win10 2004+.
- **Study notes**:
  - Strong example of Wine test style: strict status-code checks, negative-path coverage, `broken()` for known platform deviations.
  - Useful map of PDH API contracts (invalid argument vs invalid handle semantics, scaling limits, counter info retrieval, path composition format).

