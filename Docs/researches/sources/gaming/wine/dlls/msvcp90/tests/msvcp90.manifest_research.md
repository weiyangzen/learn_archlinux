# Research: sources/gaming/wine/dlls/msvcp90/tests/msvcp90.manifest

Source group: `group-019158-35b1f3c65fa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcp90/tests/Makefile.in`
- **Purpose:** Declares the Wine test DLL target for `msvcp90` tests and enumerates test source units.
- **Important symbols/configuration:** `TESTDLL = msvcp90.dll`; `SOURCES = ios.c misc.c msvcp90.rc string.c`.
- **Dependencies:** Wine build/test harness consumes this metadata; resource file inclusion pulls in manifest embedding path.
- **Integration role:** Build entrypoint that wires all test modules into one test binary.
- **Risks:** If source list drifts from actual files, tests silently stop covering areas.
- **Study notes:** Use this file as authoritative scope map for the test suite.

### `sources/gaming/wine/dlls/msvcp90/tests/ios.c`
- **Purpose:** Extensive ABI-level conformance tests for `msvcp90` iostream/locale/numeric parsing and formatting behavior (char + wchar variants).
- **Important symbols/configuration:**  
  - Large set of hand-modeled STL-ish structs (`ios_base`, `basic_stringstream_*`, `basic_fstream_*`, `basic_string_*`, `fpos_int`, etc.) to match VC90 layouts.  
  - Dynamic symbol table via `GetProcAddress` for many mangled C++ exports; separate mappings for x64 vs x86/ARM.  
  - `__thiscall` thunk emulation on i386 (`VirtualAlloc` executable trampoline + `call_funcN` macros).  
  - Test groups: `test_num_get_get_uint64`, `test_num_get_get_double`, `test_num_put_put_double/int`, stream ops (`ipfx`, `ignore`, `seekg`, `tellg`, `getline`, `peek`), complex I/O, `time_get::_Getint`, `basic_ios::widen`.
- **Dependencies:** `msvcp90.dll`, `msvcr90.dll`, Wine test macros (`ok`, `win_skip`), CRT invalid-parameter hook, filesystem (`file.txt`) for fstream/tellg tests, locale names (`English`, `German`, `C`).
- **Integration role:** Validates Wine’s `msvcp90` implementation against native VC90 behavior at low ABI/mangling level.
- **Risks:**  
  - Extremely layout- and mangling-sensitive; compiler/arch differences can break tests even when logic is fine.  
  - Locale-dependent expectations may vary by runtime/OS locale data.  
  - Some known runtime quirks are hardcoded (`skip` on max uint64 issue in specific version).
- **Study notes:** Focus first on `init()` export resolution and arch branches, then table-driven tests to understand behavioral coverage.

### `sources/gaming/wine/dlls/msvcp90/tests/misc.c`
- **Purpose:** Tests miscellaneous VC90 STL/CRT internals: traits, locale/collation helpers, allocator behavior, virtual-base/vbtable correctness, complex math helpers, transform APIs.
- **Important symbols/configuration:**  
  - Dynamic bindings for `_Getctype`, `_Getcoll`, `wctype`, `wctrans`, `towctrans`, `_Strxfrm`, `_Wcsxfrm`, allocator/traits methods, complex<float> helpers, `_Raise_handler`.  
  - i386 `__thiscall` thunk machinery similar to `ios.c`.  
  - `vbtable_size_exports_list[]` asserts expected virtual base offsets per arch (`sizeof(void*)` index).  
  - Invalid-parameter handler + `errno` checks used in `_Copy_s` tests.
- **Dependencies:** `msvcp90.dll`, `msvcr90.dll`, CRT locale APIs (`_get_current_locale`, `_free_locale`), math/float behavior (`NAN`, `INFINITY`, custom IND).
- **Integration role:** Guards ABI compatibility and edge-case semantics beyond iostream/string core areas.
- **Risks:**  
  - Some tests are tightly coupled to undocumented/internal behavior (facet counts, vbtable offsets, handler globals).  
  - Floating-point expectations can be precision/platform fragile (`almost_eq` tolerance helps but not everywhere).  
  - Locale handle manipulation relies on CRT internal structures.
- **Study notes:** Prioritize `init()` symbol map, `test_vbtable_size_exports`, and `test_complex` for highest compatibility sensitivity.

### `sources/gaming/wine/dlls/msvcp90/tests/msvcp90.manifest`
- **Purpose:** Side-by-side assembly manifest for the test binary, declaring VC90 CRT dependency.
- **Important symbols/configuration:**  
  - Assembly identity: `Wine.msvcp90.Test`, version `1.0.0.0`.  
  - Dependency: `microsoft.vc90.crt`, version `9.0.20718.0`, token `1fc8b3b9a1e18e3b`.
- **Dependencies:** Windows SxS loader behavior and matching VC90 CRT assembly availability.
- **Integration role:** Ensures runtime binds to expected VC90 CRT family during tests.
- **Risks:** Version/token mismatch can cause load failures or wrong CRT binding.
- **Study notes:** This file explains why tests explicitly target VC90-era runtime semantics.

### `sources/gaming/wine/dlls/msvcp90/tests/msvcp90.rc`
- **Purpose:** Embeds the manifest resource into the test module.
- **Important symbols/configuration:** `1 RT_MANIFEST msvcp90.manifest`; `@makedep` comment declares build dependency.
- **Dependencies:** Resource compiler + manifest file path.
- **Integration role:** Connects manifest metadata to produced binary at resource ID 1.
- **Risks:** Missing/incorrect manifest embedding can invalidate CRT binding assumptions in tests.
- **Study notes:** Small but critical glue between build and runtime loader behavior.

### `sources/gaming/wine/dlls/msvcp90/tests/string.c`
- **Purpose:** ABI/behavior tests for `basic_string<char>` and `basic_string<wchar_t>` operations in `msvcp90`.
- **Important symbols/configuration:**  
  - Struct models for small-string optimization layout (`BUF_SIZE_CHAR=16`, `BUF_SIZE_WCHAR=8`).  
  - Dynamic binding for constructors/destructors and methods: `erase`, `assign`, `swap`, `append`, `compare`, `find/rfind`, `replace`, `find_last_not_of`, plus concatenation operators and `npos` export.  
  - i386 `__thiscall` thunk with up to 6 args.  
  - Includes compatibility regression test for destructor return register behavior on x86 (FEAR installer case).
- **Dependencies:** `msvcp90.dll`, `msvcr90.dll`, Wine test harness, architecture-specific mangled export names.
- **Integration role:** Verifies core STL string semantics and binary interface compatibility for legacy applications.
- **Risks:**  
  - Internal layout assumptions and mangled signatures are brittle across compiler/runtime variants.  
  - Tests with embedded NUL and `npos` are sensitive to exact implementation details.
- **Study notes:** Best entry points are `test_basic_string_char()` and `test_basic_string_wchar()`; then move to edge-case suites (`replace`, `rfind`, `find_last_not_of`, x86 dtor behavior).

