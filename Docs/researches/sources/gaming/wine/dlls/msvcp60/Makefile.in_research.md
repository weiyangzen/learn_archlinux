# Research: sources/gaming/wine/dlls/msvcp60/Makefile.in

Source group: `group-019151-c2de9ff7f999`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcp60/Makefile.in`
- **Purpose**: Build recipe for Wine’s `msvcp60.dll` (MSVC++ 6.0 C++ runtime emulation layer).
- **Important configuration**
  - `MODULE = msvcp60.dll`
  - `EXTRADEFS = -D_MSVCP_VER=60` selects version-specific code paths.
  - `PARENTSRC = ../msvcp90` indicates source sharing/inheritance from newer runtime implementation.
  - `IMPORTS = msvcrt` ties this DLL to C runtime exports.
  - `EXTRADLLFLAGS = -Wb,--prefer-native` prefers native DLL when available (compat behavior choice).
  - `SOURCES` spans exception/IO/locale/string/memory/math/misc entrypoints.
- **Dependencies**: Wine build system + `msvcrt` import library + shared code from `msvcp90`.
- **Integration role**: Defines which translation units form the ABI surface for apps linked against old MSVC STL/runtime.
- **Risks**
  - Parent-source coupling can accidentally inherit newer semantics into `msvcp60`.
  - `prefer-native` can hide builtin behavior differences during debugging.
- **Study notes**: Map each source file to exported mangled symbols to verify ABI coverage against native `msvcp60.dll`.

## `sources/gaming/wine/dlls/msvcp60/main.c`
- **Purpose**: DLL bootstrap and core runtime wiring (allocation operators, lifecycle init/teardown, calling convention helpers).
- **Important symbols**
  - `std_Fpz`: exported constant (`? _Fpz@std@@3_JB`) used by legacy runtime code.
  - `operator_new` / `operator_delete`: wrappers over `msvcrt` operators; `operator_new` throws via `_Xmem()` on OOM.
  - `init_cxx_funcs()`: resolves decorated `msvcrt` symbols; split for 32-bit vs 64-bit mangling.
  - `DllMain`: process attach initializes locks/exceptions/locale/io; detach frees io/locale and destroys locks.
  - `vtbl_wrapper_*` (under `__ASM_USE_THISCALL_WRAPPER`): assembly trampolines for thiscall/vtable dispatch compatibility.
- **Dependencies**: `msvcp.h`, Win32 loader APIs (`GetModuleHandleA`, `GetProcAddress`), init/free functions from other module units.
- **Integration role**: Central startup order coordinator; if this file is wrong, all STL components misbehave.
- **Risks**
  - No null-check fallback after `GetProcAddress`; unresolved operators can crash later.
  - Startup ordering is strict; changing init sequence can break exception/locale/IO contracts.
- **Study notes**: Track which exported STL entrypoints depend on lock/locale state being initialized in `DllMain`.

## `sources/gaming/wine/dlls/msvcp60/msvcp.h`
- **Purpose**: Internal ABI contract for the whole DLL: type layouts, function prototypes, runtime enums/flags, and cross-unit interfaces.
- **Important symbols/config**
  - Core alloc/throw APIs: `operator_new/delete`, `_Xmem`, `_Xlength_error`, `_Xout_of_range`, `_CxxThrowException`.
  - Data structure layouts for `basic_string_char`, `basic_string_wchar`, `ios_base`, streambuf iterators, locale facets.
  - Locale/codecvt/ctype contracts (`locale_facet`, `_Ctypevec`, `_Cvtvec`, use_facet helpers).
  - Locking layer: `_Init_locks`, `_Lockit`, `_LOCK_*` constants.
  - I/O formatting/state enums: `IOSB_fmtflags`, `IOSB_openmode`, `IOSB_seekdir`, `IOSB_iostate`.
- **Dependencies**: `cxx.h`, Win32 types, and all module `.c` files implementing declared functions.
- **Integration role**: Single source of binary layout truth; must match native MSVCP60 object model expectations.
- **Risks**
  - Any struct layout mismatch causes silent ABI corruption.
  - Huge shared header increases chance of cross-module drift and subtle calling-convention issues.
- **Study notes**: Prioritize validating offsets/sizes of `basic_string_*`, `ios_base`, and locale facets against native behavior.

## `sources/gaming/wine/dlls/msvcp60/string.c`
- **Purpose**: Main implementation of `char_traits`, `basic_string<char>`, and `basic_string<wchar_t>` behavior, including legacy iterator overloads.
- **Important symbols/implementation patterns**
  - Error throw helpers: `_Xran()` (range), `_Xlen()` (length).
  - Traits ops: compare/length/copy/move/find/assign for both char and wchar.
  - Internal string memory model: refcount/control byte before buffer (`ptr[-1]`), `FROZEN`/`FROZENW` markers, `__Grow/__Tidy/__Split/__Freeze`.
  - Full API surface: constructors, assign/append/erase/replace/insert/find/rfind, comparisons, `c_str`, capacity/reserve, iterator-era compatibility wrappers.
  - Extensive mangled-name comments map each implementation to exported ABI symbol variants (32/64-bit).
- **Dependencies**: `msvcp.h` allocators/exceptions, CRT memory/string funcs, Wine debug helpers.
- **Integration role**: High-impact compatibility layer for STL string semantics used by many Windows binaries.
- **Risks**
  - Copy-on-write/refcount emulation is fragile under aliasing and mutation edge cases.
  - Integer overflow checks exist but are spread across many entrypoints; consistency is hard to audit.
  - In the shown `basic_string_wchar_replace_*` code, several `memmove/memcpy` lengths use `sizeof(char)` instead of `sizeof(wchar_t)`; this is a strong correctness risk if not compensated elsewhere.
- **Study notes**
  - Audit mutation paths with “source pointer inside destination string” cases (`inside_pos` logic).
  - Build focused tests for COW/frozen transitions, iterator-based overloads, and wide-string replace/insert correctness.


