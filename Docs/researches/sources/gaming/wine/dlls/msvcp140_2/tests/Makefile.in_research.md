# Research: sources/gaming/wine/dlls/msvcp140_2/tests/Makefile.in

Source group: `group-019147-ce3019447f3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msvcp140_2/tests/Makefile.in`

### Purpose
Defines the Wine test module for `msvcp140_2.dll` and registers the test source file to build/run.

### Important symbols/configuration
- `TESTDLL = msvcp140_2.dll`
- `SOURCES = math.c`

### Dependencies
- Wine test build system conventions (`Makefile.in` variables consumed by Wine’s test harness/build scripts).

### Integration role
- Connects this directory’s tests into Wine’s DLL test pipeline.
- Ensures `math.c` is compiled as part of the `msvcp140_2` test suite.

### Risks / gaps
- Minimal config; if more tests are added and not listed in `SOURCES`, they won’t be built/run.
- Assumes target DLL name remains stable (`msvcp140_2.dll`).

### Study notes
- This file is metadata only; behavioral logic is entirely in `math.c`.

---

## FILE: `sources/gaming/wine/dlls/msvcp140_2/tests/math.c`

### Purpose
Runtime test for special math export(s) from `msvcp140_2.dll`, currently validating `__std_smf_hypot3` behavior.

### Important symbols/configuration
- Function pointer:
  - `p___std_smf_hypot3` (`__stdcall`, 3 doubles).
- Loader/init path:
  - `LoadLibraryA("msvcp140_2.dll")`
  - `GetProcAddress` with arch-specific export names:
    - i386: `___std_smf_hypot3@24`
    - non-i386: `__std_smf_hypot3`
- Macros:
  - `SETNOFAIL`, `SET` for export binding + assertion.
- Numeric comparator:
  - `compare_double(f, g, ulps)` ULP-based tolerance check.
- Test entry:
  - `START_TEST(math)` -> `init()` -> `test_hypot3()`.

### Dependencies
- Wine test framework: `wine/test.h` (`ok`, `win_skip`, `START_TEST`).
- Windows loader APIs: `LoadLibraryA`, `GetProcAddress`, `HMODULE`.
- C math header included (`math.h`), though this test mainly calls DLL export via pointer.

### Integration role
- Verifies Wine/host implementation exports the expected symbol names and basic correctness for `hypot3`.
- Acts as ABI + behavior smoke test for `msvcp140_2` math forwarding/implementation.

### Risks / gaps
- Coverage is narrow: only two input vectors (`(0,0,0)` and `(9,12,20)`).
- No edge-case validation (NaN, infinities, denormals, overflow/underflow, signed zero).
- `compare_double` uses pointer reinterpretation (`*(ULONGLONG *)&f`) which can be sensitive to strict-aliasing rules in C.
- Export-name expectations are hard-coded; upstream symbol changes will fail tests even if behavior exists under different naming.

### Study notes
- The ULP comparator normalizes sign ordering before distance comparison; useful for robust floating checks.
- `win_skip` path makes test non-fatal on systems without `msvcp140_2.dll`, which is intentional for optional runtime availability.

