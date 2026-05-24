# Research: sources/gaming/wine/dlls/msvcp110/tests/Makefile.in

Source group: `group-019138-6aea4ddb070f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msvcp110/tests/Makefile.in`

**Purpose**
Defines the Wine test module for `msvcp110.dll`.

**Important symbols/config**
- `TESTDLL = msvcp110.dll`: binds this test binary to the `msvcp110` target.
- `SOURCES = msvcp110.c`: single test source file compiled into this test.

**Dependencies**
- Wine build/test infrastructure that interprets `Makefile.in` conventions.

**Integration role**
- Entry point for including this test in Wine’s DLL test suite; without this file, `msvcp110.c` would not be built/run as part of automated testing.

**Risks**
- Minimal; mostly maintenance risk if source file names change and `SOURCES` is not updated.

**Study notes**
- This is declarative glue only; behavior is entirely in `msvcp110.c`.

---

### FILE: `sources/gaming/wine/dlls/msvcp110/tests/msvcp110.c`

**Purpose**
Validates selected `msvcp110.dll` exports, focusing on:
- `std::tr2::sys` filesystem timestamp APIs (ANSI + wide-char variants),
- vbtable-related exported data symbols for iostream class layouts,
- Concurrency byte-reverse lookup table data export integrity/read-only status.

**Important symbols/configuration**
- Dynamic export binding via `GetProcAddress` with architecture-specific mangled names (`32-bit` vs `64-bit`).
- Time conversion constants:
  - `TICKS_1601_TO_1970`, `TICKSPERSEC` used to reconcile Windows `FILETIME` with Unix-epoch-like seconds.
- Test functions:
  - `test_tr2_sys__Last_write_time()`
  - `test_vbtable_size_exports()`
  - `test_data_exports()`
- Export under test:
  - `?_Byte_reverse_table@details@Concurrency@@3QBEB`
- `vbtable_size_exports_list[]`: expected vbtable offsets by architecture.

**Dependencies**
- Wine test framework: `wine/test.h` (`ok`, `win_skip`, `START_TEST`).
- Win32 APIs: `LoadLibraryA`, `GetProcAddress`, `CreateFileA`, `GetFileTime`, `DeleteFileA`, etc.
- CRT/global state assumptions: `errno` behavior expectations.
- Runtime availability of `msvcp110.dll`.

**Integration role**
- Regression/spec conformance tests for Wine’s MSVCP110 behavior.
- Encodes ABI-level expectations (mangled symbol presence + data layout values), helping detect subtle binary compatibility regressions.

**Risks**
- Brittle against symbol-name or ABI drift; hardcoded mangled names tightly couple tests to specific compiler/runtime ABI forms.
- `IsBadWritePtr` is historically unreliable/deprecated; can be environment-sensitive.
- Filesystem timestamp checks can be flaky on coarse-resolution or unusual FS backends; mitigated here by `10s` margin.
- `errno` non-modification checks assume exact side-effect behavior of these APIs; implementation differences may fail tests despite functional behavior.

**Study notes**
- Timestamp tests verify both API mutation and raw `FILETIME` conversion formula, not just logical change.
- Negative-path coverage is explicit (`not_exist`, `NULL` paths) and checks return-value + `errno` stability.
- vbtable tests are ABI-structure probes: `p_vbtable[0] == 0`, `p_vbtable[1] == expected_arch_value`.
- The byte reverse table is validated algorithmically via local `byte_reverse()` for all 256 values.

