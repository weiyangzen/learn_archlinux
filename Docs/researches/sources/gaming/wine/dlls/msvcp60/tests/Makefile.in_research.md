# Research: sources/gaming/wine/dlls/msvcp60/tests/Makefile.in

Source group: `group-019152-89cb9f7a022b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msvcp60/tests/Makefile.in`
- **Purpose:** Declares the Wine test DLL target `msvcp60.dll` test module and lists source units for this test bundle.
- **Important symbols/configuration:** `TESTDLL = msvcp60.dll`; `SOURCES = ios.c string.c`.
- **Dependencies:** Wine test build system (`Makefile.in` conventions) and the two C test files.
- **Integration role:** Entry point for building/running this test group inside Wine’s `dlls/msvcp60/tests` harness.
- **Risks:** Minimal; mis-listing sources would silently drop coverage.
- **Study notes:** Confirms this work item is a two-file behavioral/ABI test suite for MSVCP60 iostream/string behavior.

### FILE: `sources/gaming/wine/dlls/msvcp60/tests/ios.c`
- **Purpose:** ABI-level and behavior-level tests for `msvcp60.dll` iostream/locale/file-stream functionality across `char` and `wchar_t` paths.
- **Important symbols/configuration:**  
  - Large set of local struct mirrors (`ios_base`, `basic_streambuf_*`, `basic_stringstream_*`, `fpos_int`, etc.) to match MSVC STL object layouts.  
  - Enum mirrors for flags/modes/states (`IOSB_fmtflags`, `IOSB_openmode`, `IOSB_seekdir`, `IOSB_iostate`).  
  - Dynamic export binding via mangled names in `init()` with separate 32/64-bit symbol sets.  
  - `__thiscall` emulation thunk on i386 (`init_thiscall_thunk`, `call_func*`) to call C++ member exports from C tests.
- **Dependencies:** `msvcp60.dll`, Win32 loader/API (`LoadLibraryA`, `GetProcAddress`, `VirtualAlloc`), Wine test macros, C runtime/file APIs, locale support (`"C"`, `"English"`, `"German"`).
- **Integration role:** Validates Wine’s `msvcp60` compatibility against MSVC STL semantics for:
  - numeric parse/format (`double`, locale decimal/grouping behavior),
  - stream prefix/ignore/seek/peek/tell/getline operations,
  - file-backed vs string-backed stream position behavior,
  - unsigned-short ostream insertion,
  - vbtable export contents (binary layout sanity checks).
- **Risks:**  
  - Highly brittle to exact mangled names and class layout offsets; toolchain/ABI drift can break tests without runtime logic regression.  
  - Locale-sensitive assertions may vary across environments; includes skips for known odd non-`C` behavior.  
  - i386 thunk uses executable memory and manual calling-convention bridging, so failures can be low-level/crash-prone.
- **Study notes:**  
  - The file is effectively a reverse-engineered ABI contract document for MSVCP60 iostream internals.  
  - Repeated char/wchar dual-path checks are intentional to catch parity bugs.  
  - `SETNOFAIL` optional binds indicate API availability differences across runtime variants.

### FILE: `sources/gaming/wine/dlls/msvcp60/tests/string.c`
- **Purpose:** Tests `basic_string` and selected exception/charset APIs exported by `msvcp60.dll`, again through ABI-bound C calls.
- **Important symbols/configuration:**  
  - `basic_string_char`/`basic_string_wchar` layout mirrors plus exception object mirrors (`runtime_error`, `range_error`, `logic_error`).  
  - Export pointers for constructors/destructors, modifiers (`erase`, `assign`, `append`, `replace`), queries (`c_str`, `data`, `size`, `capacity`), search/compare (`find`, `rfind`, `compare`), swap, optional concatenate helpers, and `npos`.  
  - 32/64-bit split mangled-name resolution in `init()`; i386 `__thiscall` thunk machinery similar to `ios.c`.
- **Dependencies:** `msvcp60.dll`, Wine test framework, C runtime locale/wchar conversion, `wcsrtombs` export, Windows loader APIs.
- **Integration role:** Ensures Wine `msvcp60` reproduces expected STL string semantics including:
  - object lifecycle and content integrity after copy/erase/assign/swap,
  - append/substring/compare/find/rfind/replace edge cases,
  - optional concatenate helper behavior,
  - wide-char conversion behavior under specific locale (`Japanese_Japan.932`),
  - exception message plumbing via `what()` and constructor-from-string behavior.
- **Risks:**  
  - ABI and mangled-name coupling is strict; small signature/layout changes can invalidate tests.  
  - Locale-dependent `wcsrtombs` checks may be skipped or vary if locale missing.  
  - Some expectations rely on implementation details (e.g., `npos`, internal exception fields like `do_free`).
- **Study notes:**  
  - Strong focus on boundary conditions (`len` overflow-like values, `npos`, embedded NUL content).  
  - Good reference for historical MSVCP60 string behavior that differs from newer STL implementations.

