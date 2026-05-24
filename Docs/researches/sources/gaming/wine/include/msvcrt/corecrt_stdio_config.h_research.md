# Research: sources/gaming/wine/include/msvcrt/corecrt_stdio_config.h

Source group: `group-019980-7b5c217e77ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/msvcrt/codecvt`
- **Purpose:** Declares libc++ UTF conversion facets (`codecvt_utf8`, `codecvt_utf16`, `codecvt_utf8_utf16`) used by locale/stream conversion.
- **Important symbols/config:** `codecvt_mode` (`consume_header`, `generate_header`, `little_endian`), template params `_Maxcode`, `_Mode`, many explicit specializations for `wchar_t`/`char16_t`/`char32_t`.
- **Dependencies:** `__config`, `__locale`, `codecvt<...>`, `mbstate_t`.
- **Integration role:** Header-level API surface; actual conversion logic lives in corresponding implementation units via virtual `do_in/do_out/...`.
- **Risks:** Behavior differs by element type and endianness specialization; incorrect assumptions about `wchar_t` width/platform can break interoperability.
- **Study notes:** Track `_Mode & little_endian` dispatch in `codecvt_utf16`; inspect implementation files for BOM and error-handling semantics.

## FILE: `sources/gaming/wine/include/msvcrt/compare`
- **Purpose:** libc++ C++20 comparison category types and helpers (`weak_equality`, `strong_ordering`, etc.).
- **Important symbols/config:** Gated by `_LIBCPP_STD_VER > 17`; internal enums (`_EqResult`, `_OrdResult`, `_NCmpResult`); `common_comparison_category_t`; named predicates (`is_eq`, `is_lt`, ...).
- **Dependencies:** `__config`, `type_traits`, `array`; optional spaceship support via `_LIBCPP_HAS_NO_SPACESHIP_OPERATOR`.
- **Integration role:** Provides comparison category machinery for `<=>` ecosystem and traits-based category composition.
- **Risks:** `[cmp.alg]` algorithms are declared but marked `TODO: unimplemented`; including this header does not guarantee those functions are usable.
- **Study notes:** `__comp_detail::__compute_comp_type` encodes category-lattice rules; worth validating against standard wording if extending.

## FILE: `sources/gaming/wine/include/msvcrt/complex`
- **Purpose:** Full libc++ `<complex>` implementation (types, operators, transcendentals, I/O, literals).
- **Important symbols/config:** Primary template plus `float/double/long double` specializations; robust `operator*`/`operator/` NaN/Inf handling; C++14 constexpr gates; complex UDLs (`i`, `if`, `il`).
- **Dependencies:** `__config`, `type_traits`, `stdexcept`, `cmath`, `sstream`, `version`.
- **Integration role:** Core numeric library component used by scientific/maths code and generic templates expecting standard complex behavior.
- **Risks:** Numerically sensitive branch-heavy code; NaN/Inf corner behavior is subtle and platform FP-mode dependent.
- **Study notes:** Prioritize reading `operator*`, `operator/`, `polar`, `sqrt`, `exp`, `atanh` for correctness strategy around exceptional values.

## FILE: `sources/gaming/wine/include/msvcrt/complex.h`
- **Purpose:** C-facing `<complex.h>` compatibility for Wine CRT, with C++ forwarding to `<ccomplex>`.
- **Important symbols/config:** `_C_double_complex`, `_C_float_complex`, aliases `_Dcomplex/_Fcomplex`; `_Cbuild`, `_FCbuild`, `cexp`, `carg`, `creal`, `cimag`.
- **Dependencies:** `corecrt.h`; architecture guards for i386 ABI quirk.
- **Integration role:** Bridges C complex ABI to Wine/MSVCRT expectations.
- **Risks:** i386 special-case returns `_FCbuild` via `unsigned __int64` to work around struct-return ABI mismatch; easy interop footgun.
- **Study notes:** If debugging C complex calls on x86, inspect macro remap to `__wine__FCbuild`.

## FILE: `sources/gaming/wine/include/msvcrt/condition_variable`
- **Purpose:** libc++ condition variable declarations plus inline `condition_variable_any` implementation.
- **Important symbols/config:** Entire file disabled by `_LIBCPP_HAS_NO_THREADS`; `condition_variable_any` stores `shared_ptr<mutex> __mut_`.
- **Dependencies:** `__config`, `__mutex_base`, `memory`, chrono/time utilities from mutex base.
- **Integration role:** Synchronization primitive layer for generic lock types (`wait`, `wait_for`, `wait_until`).
- **Risks:** Correct unlock/relock choreography depends on RAII (`unique_ptr<_Lock, __lock_external>`); misuse of external lock types can deadlock.
- **Study notes:** Examine `wait(_Lock&)` pattern carefully; it intentionally serializes notifications with internal mutex.

## FILE: `sources/gaming/wine/include/msvcrt/conio.h`
- **Purpose:** Console I/O declarations compatible with MSVCRT.
- **Important symbols/config:** `_getch/_kbhit/_putch`, formatted console APIs (`_cprintf/_cscanf`), x86 port I/O (`_inp/_outp/...`), aliases `cprintf/cscanf`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Legacy DOS/console compatibility API surface in Wine headers.
- **Risks:** Port I/O APIs are x86-only and privileged in many environments; GNU alias handling differs for old GCC.
- **Study notes:** Track underscore/non-underscore wrappers and macro alias behavior by compiler version.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt.h`
- **Purpose:** Foundational CRT portability header for Wine MSVCRT/UCRT compatibility.
- **Important symbols/config:** Platform defines (`_WIN32`, `_WIN64`), `_MSVCR_VER`, `_UCRT`, calling conventions (`__cdecl`, `__stdcall`), import attrs (`_ACRTIMP`), core typedefs (`size_t`, `time_t`, `intptr_t`, locale structs), allocation/format attributes.
- **Dependencies:** `sal.h`; compiler/arch preprocessor environment.
- **Integration role:** Base type and ABI contract included by most other `corecrt_*` headers.
- **Risks:** ABI-critical typedef and calling-convention logic; wrong macro state can silently break binary compatibility.
- **Study notes:** Understand `_USE_32BIT_TIME_T` flow and `__msvcrt_long` 32-bit-long guarantee, especially on LP64 hosts.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_io.h`
- **Purpose:** Narrow-character low-level file I/O and file-search declarations.
- **Important symbols/config:** `_finddata*` structs with time/size variants; `_findfirst/_findnext` macro remapping based on `_UCRT` and `_USE_32BIT_TIME_T`; `_open`, `_read`, `_write`, `_lseeki64`.
- **Dependencies:** `corecrt_wio.h` (and transitively `corecrt.h`), pack pragmas.
- **Integration role:** CRT file descriptor API surface and DOS-style file enumeration.
- **Risks:** Time-size variant macro remaps can cause ODR/signature confusion across translation units with inconsistent macros.
- **Study notes:** Keep matrix of `{UCRT x 32/64-bit time}` when tracing which symbol names are emitted.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_malloc.h`
- **Purpose:** Memory allocation API declarations.
- **Important symbols/config:** Standard allocators plus MSVC-specific aligned alloc family; GNU attributes (`__WINE_ALLOC_SIZE`, `__WINE_DEALLOC`, `__WINE_MALLOC`).
- **Dependencies:** `corecrt.h`.
- **Integration role:** Common allocation declarations consumed by wide-string and other CRT headers.
- **Risks:** Correct deallocator pairing is required (`_aligned_free` vs `free`).
- **Study notes:** Attribute annotations are useful for static analysis and sanitizer-friendly tooling.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_math_defines.h`
- **Purpose:** Defines common math constants (`M_PI`, `M_E`, etc.).
- **Important symbols/config:** Plain macro constants with high-precision literals.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Compatibility constants for code expecting POSIX-like `M_*` macros.
- **Risks:** Macro namespace pollution; type is unqualified literal (usually `double`).
- **Study notes:** No conditional `_USE_MATH_DEFINES` gate here unlike some MSVC setups.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_startup.h`
- **Purpose:** CRT process startup/termination and argv/environment management declarations.
- **Important symbols/config:** `_crt_argv_mode`, `_crt_app_type`, `_initterm`, `_initterm_e`, `_onexit_table_t`, `_crt_atexit`, `_configure_*_argv`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Runtime bootstrap hooks used by CRT startup objects and executable entry glue.
- **Risks:** API differences under `_UCRT` vs non-UCRT (`__getmainargs` exposure).
- **Study notes:** Useful for understanding constructor tables and on-exit registration flow.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_stdio_config.h`
- **Purpose:** Defines internal bitflags controlling stdio formatting/parsing behavior.
- **Important symbols/config:** `_CRT_INTERNAL_PRINTF_*`, `_CRT_INTERNAL_SCANF_*`, defaults `_CRT_INTERNAL_LOCAL_PRINTF_OPTIONS` and `_CRT_INTERNAL_LOCAL_SCANF_OPTIONS`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Consumed by inline stdio wrappers (notably wide stdio header) to select legacy vs standard semantics.
- **Risks:** Behavior toggles (rounding, legacy specifiers, snprintf compatibility) can alter output/parsing semantics globally.
- **Study notes:** Cross-check these defaults when debugging format-compat issues with Windows CRT behavior.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_wctype.h`
- **Purpose:** Wide-character classification and conversion declarations plus ASCII classification bitmasks.
- **Important symbols/config:** `_UPPER/_LOWER/...`, `_ALPHA`, locale variants `_isw*_l`, and public `isw*`, `tow*`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Base wide-char classification API for ctype/wctype wrappers.
- **Risks:** Classification semantics are locale-sensitive; mask constants target Windows binary compatibility expectations.
- **Study notes:** `__pctype_func` and lead-byte APIs are central for multibyte/locale behavior compatibility.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_wdirect.h`
- **Purpose:** Wide-char directory/path working-directory APIs.
- **Important symbols/config:** `_wchdir`, `_wgetcwd`, `_wgetdcwd`, `_wmkdir`, `_wrmdir`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Unicode-path counterparts to narrow direct.h functions.
- **Risks:** Buffer-size parameters are `int`, so caller bounds discipline matters.
- **Study notes:** Keep parity checks with narrow versions when validating path handling.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_wio.h`
- **Purpose:** Wide-character low-level file I/O and file-find declarations.
- **Important symbols/config:** `_wfinddata*` structs, `_wfindfirst/_wfindnext` remap matrix, `_wopen`, `_wsopen`, `_wunlink`.
- **Dependencies:** `corecrt.h`, pack pragmas.
- **Integration role:** Wide-path equivalent of `corecrt_io.h`.
- **Risks:** Same remap complexity across `_UCRT` and time width; symbol mismatch can happen if macro state diverges.
- **Study notes:** `_fsize_t` typedef and struct packing are ABI-relevant.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_wprocess.h`
- **Purpose:** Wide-character process exec/spawn/system declarations.
- **Important symbols/config:** `_wexec*`, `_wspawn*`, `_wsystem`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Unicode process-launch API compatibility layer.
- **Risks:** Varargs forms are easy to misuse; environment/path search variants (`p`, `pe`) have distinct resolution semantics.
- **Study notes:** Distinguish exec (replace) vs spawn (create) behavior when auditing callers.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_wstdio.h`
- **Purpose:** Wide stdio declarations plus extensive UCRT inline wrappers around `__stdio_common_*`.
- **Important symbols/config:** `FILE` shape differs under `_UCRT`; `stdin/stdout/stderr` via `__acrt_iob_func`; many `_snwprintf/_swprintf/fwprintf/wscanf` inline adapters using `_CRT_INTERNAL_LOCAL_*_OPTIONS`.
- **Dependencies:** `corecrt.h`, `corecrt_stdio_config.h`, `stdarg.h`.
- **Integration role:** Central wide I/O API surface and behavioral shim for MSVCRT/UCRT compatibility.
- **Risks:** Large conditional compilation surface; subtle differences in return value normalization (`ret < 0 ? -1`) and secure/non-secure scan/printf flags.
- **Study notes:** Start from UCRT inline block; it defines effective semantics more than raw prototypes.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_wstdlib.h`
- **Purpose:** Wide-character stdlib conversions, environment/path helpers, and multibyte conversion APIs.
- **Important symbols/config:** `_itow/_ui64tow` families, `_wputenv`, `_wfullpath`, `_wsplitpath_s`, `wcsto*`, `mbstowcs/wcstombs` (+ locale/safe variants), `wcstold` wrapper under `_UCRT`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Unicode-aware counterpart to classic stdlib conversions and environment management.
- **Risks:** Function families with overlapping names/signatures can be confused; safe (`*_s`) vs unsafe variants differ in contract.
- **Study notes:** Template overload helper for `_wgetenv_s` in C++ section is a small ergonomic layer.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_wstring.h`
- **Purpose:** Memory and wide-string API declarations, including secure and locale-aware variants.
- **Important symbols/config:** Core memory funcs (guarded by `_CRT_MEMORY_DEFINED`), `_wcs*` extended APIs, `_wcsdup` with dealloc attrs, `wcstok` behavior split by `_UCRT`.
- **Dependencies:** `corecrt.h`, `corecrt_malloc.h`.
- **Integration role:** Main wide-string header bridging MSVCRT behaviors and compatibility shims.
- **Risks:** `wcstok` signature/behavior differs across UCRT and legacy modes; macro/inline remaps can affect thread-safety assumptions.
- **Study notes:** Track which symbols are aliases/wrappers versus direct declarations.

## FILE: `sources/gaming/wine/include/msvcrt/corecrt_wtime.h`
- **Purpose:** Wide-character time formatting/date-time API declarations.
- **Important symbols/config:** Defines `struct tm`; `_wctime32/_wctime64`; inline `_wctime` dispatch based on `time_t` width and `_UCRT`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Wide output/input time utilities for CRT clients.
- **Risks:** `time_t` width macro controls API mapping; mismatch can produce incorrect binary linkage.
- **Study notes:** `_USE_32BIT_TIME_T` behavior is key when supporting legacy 32-bit-time builds.

## FILE: `sources/gaming/wine/include/msvcrt/crtdbg.h`
- **Purpose:** Debug CRT API compatibility, mostly stubbed/redirected in non-debug or Winelib context.
- **Important symbols/config:** Debug block/type macros, `_CrtMemState`; in non-`_DEBUG` many macros become no-ops; in `_DEBUG` exposes `_CrtDbgReport`, `_CrtCheckMemory`, etc.
- **Dependencies:** `corecrt.h`, plus `assert.h` in debug path.
- **Integration role:** Lets code compile against MSVC debug CRT interfaces even when implementation is limited.
- **Risks:** Many diagnostics are effectively disabled/stubbed, so relying on them for runtime validation in Wine can mislead.
- **Study notes:** Header explicitly states debug API not implemented in Winelib; treat as compatibility scaffold.

## FILE: `sources/gaming/wine/include/msvcrt/crtdefs.h`
- **Purpose:** Minimal compatibility umbrella for CRT defs.
- **Important symbols/config:** Just includes `corecrt.h`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Include-path compatibility for code expecting `crtdefs.h`.
- **Risks:** None beyond whatever `corecrt.h` config implies.
- **Study notes:** Acts as alias header, no independent logic.

## FILE: `sources/gaming/wine/include/msvcrt/csetjmp`
- **Purpose:** C++ `<csetjmp>` wrapper exposing C `setjmp.h` entities in `std`.
- **Important symbols/config:** `using ::jmp_buf; using ::longjmp;`.
- **Dependencies:** `__config`, `setjmp.h`.
- **Integration role:** Standard C++ forwarding header for compatibility with libc++ style.
- **Risks:** `setjmp` remains macro-based and non-local jump caveats apply.
- **Study notes:** Thin wrapper; behavior entirely in C runtime.

## FILE: `sources/gaming/wine/include/msvcrt/csignal`
- **Purpose:** C++ `<csignal>` wrapper.
- **Important symbols/config:** Exposes `sig_atomic_t`, `signal`, `raise`.
- **Dependencies:** `__config`, `signal.h`.
- **Integration role:** Namespace forwarding into `std`.
- **Risks:** Signal semantics are platform-dependent and async-signal-safe constraints remain.
- **Study notes:** No custom logic; just imports.

## FILE: `sources/gaming/wine/include/msvcrt/cstdarg`
- **Purpose:** C++ `<cstdarg>` wrapper for variadic list type.
- **Important symbols/config:** `using ::va_list;`.
- **Dependencies:** `__config`, `stdarg.h`.
- **Integration role:** Standard namespace bridge.
- **Risks:** None in header; varargs misuse risks are at call sites.
- **Study notes:** Macro operations (`va_start`, etc.) remain from C headers.

## FILE: `sources/gaming/wine/include/msvcrt/cstdbool`
- **Purpose:** C++ `<cstdbool>` compatibility header.
- **Important symbols/config:** Undefines/redefines `__bool_true_false_are_defined` to `1`.
- **Dependencies:** `__config`.
- **Integration role:** Ensures C compatibility macro presence.
- **Risks:** Macro-only file; minimal risk.
- **Study notes:** Expected triviality for C++ where `bool` is native.

## FILE: `sources/gaming/wine/include/msvcrt/cstddef`
- **Purpose:** C++ `<cstddef>` wrapper plus C++17 `std::byte` bitwise ops.
- **Important symbols/config:** Imports `ptrdiff_t`, `size_t`, `max_align_t`; defines `enum class byte` when `_LIBCPP_STD_VER > 14`.
- **Dependencies:** `__config`, `version`, `stddef.h`, and `<type_traits>` (for remaining byte utilities).
- **Integration role:** Fundamental type header and byte abstraction for generic code.
- **Risks:** Only partial `std::byte` in this snippet (bitwise ops shown; shift/to_integer likely elsewhere).
- **Study notes:** `std` namespace for `byte` is intentionally unversioned here.

## FILE: `sources/gaming/wine/include/msvcrt/cstdint`
- **Purpose:** C++ `<cstdint>` wrapper importing fixed-width integer types.
- **Important symbols/config:** `using ::int8_t ... ::uintmax_t`.
- **Dependencies:** `__config`, `stdint.h`.
- **Integration role:** Canonical fixed-width type exposure in `std`.
- **Risks:** Underlying C header/platform determines exact availability and widths.
- **Study notes:** Pure forwarding; no custom typedef logic here.

## FILE: `sources/gaming/wine/include/msvcrt/cstdio`
- **Purpose:** C++ `<cstdio>` wrapper importing C stdio APIs into `std`.
- **Important symbols/config:** Conditional imports for filesystem/global namespace and stdin/stdout availability; `gets` only for older standards/non-MSVCRT.
- **Dependencies:** `__config`, `stdio.h`.
- **Integration role:** Standard C++ I/O C-API bridge.
- **Risks:** Thread-unsafe functions guarded conditionally; platform macros can hide expected symbols.
- **Study notes:** `_LIBCPP_HAS_NO_GLOBAL_FILESYSTEM_NAMESPACE` and `_LIBCPP_HAS_NO_STDIN/STDOUT` gates are key portability switches.

## FILE: `sources/gaming/wine/include/msvcrt/cstdlib`
- **Purpose:** C++ `<cstdlib>` wrapper with broad C stdlib imports.
- **Important symbols/config:** Guards for long long support, quick-exit support, C11 `aligned_alloc`; `_LIBCPP_UNREACHABLE` macro for compiler intrinsics.
- **Dependencies:** `__config`, `stdlib.h`.
- **Integration role:** Brings C runtime utilities into `std` consistently across libc++ configs.
- **Risks:** API visibility differs by feature macros (`_LIBCPP_WINDOWS_STORE_APP`, `_LIBCPP_HAS_C11_FEATURES`).
- **Study notes:** Mostly namespace plumbing; compatibility behavior comes from C runtime.

## FILE: `sources/gaming/wine/include/msvcrt/cstring`
- **Purpose:** C++ `<cstring>` wrapper importing C string/memory functions.
- **Important symbols/config:** Optional exclusion of `strtok` when thread-unsafe C functions are disabled.
- **Dependencies:** `__config`, `string.h`.
- **Integration role:** Standard bridge for C string APIs.
- **Risks:** `strtok` availability controlled by `_LIBCPP_HAS_NO_THREAD_UNSAFE_C_FUNCTIONS`.
- **Study notes:** No implementation logic; pure imports.

## FILE: `sources/gaming/wine/include/msvcrt/ctgmath`
- **Purpose:** C++ `<ctgmath>` façade including `<ccomplex>` and `<cmath>`.
- **Important symbols/config:** No additional declarations.
- **Dependencies:** `<ccomplex>`, `<cmath>`.
- **Integration role:** Type-generic math include compatibility.
- **Risks:** None in header itself.
- **Study notes:** Minimal aggregator header.

## FILE: `sources/gaming/wine/include/msvcrt/ctime`
- **Purpose:** C++ `<ctime>` wrapper importing time APIs/types into `std`.
- **Important symbols/config:** Conditional exposure of `timespec`/`timespec_get` for newer standards and feature macros; thread-unsafe functions optionally hidden.
- **Dependencies:** `__config`, `time.h`.
- **Integration role:** Standard time bridge.
- **Risks:** `asctime/ctime/localtime/gmtime` may be absent with thread-unsafe-function suppression.
- **Study notes:** Feature gates mirror libc++ portability policy rather than adding new semantics.

## FILE: `sources/gaming/wine/include/msvcrt/ctype.h`
- **Purpose:** Wine/MSVCRT character classification header (narrow + locale helpers).
- **Important symbols/config:** Standard `is*`/`to*`, internal `_isctype*`, `__isascii/__iscsym`, `MB_CUR_MAX` via function macro.
- **Dependencies:** `corecrt_wctype.h`.
- **Integration role:** Narrow-character classification layer complementing wide-char header.
- **Risks:** Macro-defined `MB_CUR_MAX` is runtime function call; can surprise code expecting constant expression.
- **Study notes:** Nonstandard helpers (`iscsym`, `toascii`) included for MSVC compatibility.

## FILE: `sources/gaming/wine/include/msvcrt/cwchar`
- **Purpose:** C++ `<cwchar>` wrapper importing wide C APIs into `std`.
- **Important symbols/config:** Imports conversion, formatting, memory, multibyte-state functions; conditional long long and stdio imports.
- **Dependencies:** `__config`, `<cwctype>`, `<wchar.h>`.
- **Integration role:** Main C++ bridge for wide-char C runtime APIs.
- **Risks:** Availability of stdin/stdout related calls depends on `_LIBCPP_HAS_NO_STDIN/STDOUT`.
- **Study notes:** Pure forwarding; behavior defined by underlying C library.

## FILE: `sources/gaming/wine/include/msvcrt/cwctype`
- **Purpose:** C++ `<cwctype>` wrapper for wide character classification/transforms.
- **Important symbols/config:** Imports `wint_t`, `wctrans_t`, `wctype_t`, `isw*`, `tow*`, `wctrans/wctype`.
- **Dependencies:** `__config`, `<cctype>`, `<wctype.h>`.
- **Integration role:** Wide-character classification bridge into `std`.
- **Risks:** Locale sensitivity and C library implementation differences.
- **Study notes:** No added logic; straightforward namespace exposure.

