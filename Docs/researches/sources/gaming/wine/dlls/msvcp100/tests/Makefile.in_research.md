# Research: sources/gaming/wine/dlls/msvcp100/tests/Makefile.in

Source group: `group-019136-5c0a8d86ba12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/wine/dlls/msvcp100/tests/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msvcp100/tests/Makefile.in)
- **Purpose**: Declares the Wine test DLL target for `msvcp100` and enumerates test source units.
- **Important symbols/configuration**:
  - `TESTDLL = msvcp100.dll`: binds this test module to the MSVC++ runtime DLL under test.
  - `SOURCES = misc.c string.c`: composes the test binary from two focused suites.
- **Dependencies**: Wine build/test infrastructure that consumes `Makefile.in` conventions for per-DLL tests.
- **Integration role**: Entry point for including these ABI/behavior tests in Wine’s regression pipeline for `msvcp100`.
- **Risks**: Minimal by itself; if source list drifts from actual tests, coverage gaps appear silently.
- **Study notes**: Use this file to scope what behaviors are covered in this directory before diving into C tests.

## [sources/gaming/wine/dlls/msvcp100/tests/misc.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msvcp100/tests/misc.c)
- **Purpose**: Validates selected internal/ABI behaviors of `msvcp100.dll` exports: `_Container_base12`, vbtable-size symbols, and `Concurrency::details::_Runtime_object`.
- **Important symbols/configuration**:
  - Local struct mirrors: `_Container_base12`, `_Iterator_base12`, `_Container_proxy`, `_Runtime_object`.
  - Dynamic export binding via `GetProcAddress` with arch-specific decorated names for x64, x86, ARM.
  - `__thiscall` emulation thunk on i386 (`VirtualAlloc` + tiny trampoline), with `call_func1/call_func2` wrappers.
  - Test bodies: `test__Container_base12`, `test_vbtable_size_exports`, `test__Runtime_object`.
- **Dependencies**:
  - Windows APIs: `LoadLibraryA`, `GetProcAddress`, `VirtualAlloc`, `FreeLibrary`.
  - Wine test harness macros (`ok`, `win_skip`, `START_TEST`).
  - Presence of native/builtin `msvcp100.dll` with expected mangled exports.
- **Integration role**: Guards binary compatibility assumptions Wine needs for STL container bookkeeping and concurrency runtime semantics across architectures.
- **Risks**:
  - Highly ABI-fragile: decorated names and class layout expectations can break across compiler/runtime variants.
  - Architecture-condition complexity increases false negatives/maintenance burden.
  - Directly testing semi-internal behaviors may lock Wine to specific MSVC runtime quirks.
- **Study notes**:
  - Read `init()` first: it defines the exact ABI contract under test.
  - `_Container_base12` checks focus more on pointer graph invariants than ownership/lifetime safety.
  - `vbtable` checks assert fixed offsets (`p_vbtable[1]`) as a strict layout sentinel.

## [sources/gaming/wine/dlls/msvcp100/tests/string.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msvcp100/tests/string.c)
- **Purpose**: Tests `std::_Yarn<char>`-related behavior in `msvcp100.dll` (construction, copy, emptiness, C-string access, teardown).
- **Important symbols/configuration**:
  - `_Yarn_char` struct mirror (`char *str`, `char null_str`).
  - Export pointers: ctor from C-string, copy ctor, dtor, `_C_str`, `_Empty`.
  - Same i386 `__thiscall` thunk pattern and arch-specific mangled-name resolution as `misc.c`.
  - `test__Yarn_char` cases: `NULL`, empty string, non-empty string, copy semantics, resilience to modified `null_str`.
- **Dependencies**:
  - Same Win32 loader/proc APIs and Wine test framework.
  - Runtime behavior of `_Yarn` in `msvcp100.dll`.
- **Integration role**: Verifies small but important string-adjacent helper semantics that upstream STL-dependent code may rely on.
- **Risks**:
  - Internal type exposure (`_Yarn`) is implementation-specific and may vary by toolset/version.
  - Tests depend on assumed object layout and bool return casting (`(char)(INT_PTR)`), which is ABI-sensitive.
- **Study notes**:
  - Distinguishes “null input” vs “empty string” semantics carefully (`str == NULL` vs allocated `""`).
  - Copy tests explicitly assert deep-copy pointer inequality for `str`, not just content equality.

