# Research: sources/gaming/wine/include/msvcrt/system_error

Source group: `group-019991-bafa72a46f11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/msvcrt/string`
- **Purpose**: Full libc++ `<string>` implementation vendored under Wine’s `msvcrt` include tree; defines `std::fpos`, `std::basic_string`, operators, hashing, literals, and string conversions (`stoi`, `to_string`, etc.).
- **Important symbols/configuration**:
  - Storage model internals: `__long`/`__short` union (`__rep`) with SSO and null-termination invariant.
  - ABI/config switches: `_LIBCPP_ABI_ALTERNATE_STRING_LAYOUT`, `_LIBCPP_BIG_ENDIAN`, `_LIBCPP_STD_VER`, `_LIBCPP_CXX03_LANG`, `_LIBCPP_DEBUG_LEVEL`.
  - Safety/diagnostics: `_LIBCPP_ASSERT`, iterator invalidation hooks, `__invariants()`, length/out-of-range throw helpers.
  - String-view interop gating via `__can_be_converted_to_string_view`.
- **Dependencies**: libc++ internals (`<__config>`, `<__debug>`, `<__functional_base>`), `<string_view>`, allocators/traits, iostream forward decls, algorithms, iterator/memory/type_traits.
- **Integration role**: Core C++ string ABI surface used by higher-level Wine C++ headers; provides behavior-compatible `std::string` for code expecting libc++ semantics.
- **Risks**:
  - ABI/layout sensitivity across `_LIBCPP_ABI_*` and endianness flags.
  - Subtle aliasing/self-overlap paths in `append/insert/replace`.
  - Debug vs release iterator behavior divergence.
  - 32/64-bit and exception/no-exception mode interaction in growth/alloc paths.
- **Study notes**:
  - Follow lifecycle hotspots: `__init`, `__grow_by`, `__grow_by_and_replace`, `reserve`, `__clear_and_shrink`.
  - Track iterator invalidation rules around mutators.
  - Note C++20 additions (`starts_with`, `ends_with`, `erase_if`) gated by standard version.

## `sources/gaming/wine/include/msvcrt/string.h`
- **Purpose**: C `string.h` facade for Wine/MSVCRT, exposing CRT entry points and compatibility aliases.
- **Important symbols/configuration**:
  - `_ACRTIMP` declarations for classic and secure APIs (`strcpy_s`, `strncat_s`, `memmove_s`).
  - Locale-aware variants (`_strcoll_l`, `_strnicmp_l`, etc.).
  - `_NLSCMPERROR` constant and inline alias layer (`strcasecmp`→`_stricmp`, `strdup`→`_strdup`).
- **Dependencies**: `<corecrt_malloc.h>`, `<corecrt_wstring.h>`, Wine annotations (`__WINE_DEALLOC`, `__WINE_MALLOC`), `_locale_t`, `errno_t`.
- **Integration role**: Bridges POSIX-ish and Microsoft naming conventions for C and C++ callers in Wine code.
- **Risks**:
  - Non-standard function semantics differ from glibc/POSIX equivalents.
  - Inline aliasing can hide platform portability issues.
  - Mixed signed/unsigned length types in wrappers (`unsigned int` vs `size_t`).
- **Study notes**:
  - Separate “declared import” APIs from inline aliases when debugging symbol resolution.
  - Audit secure `_s` API callsites for correct buffer length handling.

## `sources/gaming/wine/include/msvcrt/string_view`
- **Purpose**: libc++ `<string_view>` implementation (`std::basic_string_view`) in Wine’s msvcrt include tree.
- **Important symbols/configuration**:
  - Core state: pointer+size (`__data`, `__size`), `npos = -1`.
  - constexpr-heavy API for search/compare/substr; C++20 `starts_with`/`ends_with` gated by `_LIBCPP_STD_VER > 17`.
  - Comparison overload set including `common_type` forms.
- **Dependencies**: `<__string>` search primitives (`__str_find*`), `<algorithm>`, `<iterator>`, `<limits>`, `<stdexcept>`, libc++ config/debug macros.
- **Integration role**: Non-owning string abstraction used by modern overloads in `basic_string` and other C++ APIs for zero-copy parameter passing.
- **Risks**:
  - Lifetime hazards (view to temporary/dangling buffers).
  - Null-pointer assumptions: constructor/assert behavior differs by build mode.
  - API behavior depends on standard-version feature gates.
- **Study notes**:
  - Distinguish unchecked `operator[]` from checked `at`.
  - Search methods delegate to shared internal primitives; useful for tracing consistency with `basic_string`.

## `sources/gaming/wine/include/msvcrt/strstream`
- **Purpose**: Deprecated C++ `strstream` family (`strstreambuf`, `istrstream`, `ostrstream`, `strstream`) compatibility header.
- **Important symbols/configuration**:
  - `strstreambuf` mode flags: `__allocated`, `__constant`, `__dynamic`, `__frozen`.
  - Manual buffer ownership and freeze semantics (`freeze()`, `str()`, `pcount()`).
  - Move constructors/assignments enabled outside C++03.
- **Dependencies**: `<ostream>`, `<istream>`, libc++ streambuf base behavior.
- **Integration role**: Legacy API compatibility for old code expecting mutable char-buffer stream behavior.
- **Risks**:
  - Ownership complexity and leak/double-free risk if `freeze`/allocator hooks misused.
  - Deprecated API; behavior may diverge from modern `stringstream` expectations.
  - Raw pointer buffer math with append-mode offset logic.
- **Study notes**:
  - Track who owns the backing buffer after `str()` + `freeze(true/false)`.
  - Prefer migration strategy to `stringstream` unless strict compatibility is required.

## `sources/gaming/wine/include/msvcrt/system_error`
- **Purpose**: libc++ `<system_error>` implementation for `error_category`, `error_code`, `error_condition`, `system_error`.
- **Important symbols/configuration**:
  - Enum trait hooks: `is_error_code_enum`, `is_error_condition_enum` (+ C++17 `_v` vars).
  - Category singletons: `generic_category()`, `system_category()`.
  - `make_error_code(errc)` / `make_error_condition(errc)`, comparison operators, hash specializations.
- **Dependencies**: `<__errc>`, `<stdexcept>`, `<string>`, `<type_traits>`, `<__functional_base>`.
- **Integration role**: Standardized error transport layer used by threading and other subsystems to convert platform errors into exception/condition objects.
- **Risks**:
  - Category identity is pointer-based; cross-module/category duplication can break equality expectations.
  - Hash uses only numeric value, ignoring category (potential collisions by design).
  - Behavior can differ if custom categories implement `equivalent` unexpectedly.
- **Study notes**:
  - For debugging comparisons, inspect both `value()` and `category().name()`.
  - `__throw_system_error` is key for runtime failures in low-level components (e.g., threading).

## `sources/gaming/wine/include/msvcrt/thread`
- **Purpose**: libc++ `<thread>` implementation on top of abstracted threading backend (`__threading_support`).
- **Important symbols/configuration**:
  - `std::thread`, `std::thread::id` (`__thread_id`), `this_thread::{get_id,yield,sleep_for,sleep_until}`.
  - Internal TLS wrapper `__thread_specific_ptr<__thread_struct>` and thread-exit cleanup hookups.
  - Thread launch proxy packs callable + args into tuple/heap object and invokes via `__invoke`.
- **Dependencies**: `<system_error>`, `<chrono>`, `<__mutex_base>`, `<__threading_support>`, `<functional>`, `<memory>`, `<tuple>` (non-C++03).
- **Integration role**: Core C++ threading API for Wine’s libc++ layer; maps platform thread errors to `system_error`.
- **Risks**:
  - `std::thread` destruction/assignment semantics (`terminate` on joinable thread) are easy footguns.
  - TLS key intentionally leaked at termination (documented tradeoff).
  - Backend assumptions about null thread id and ordering semantics may vary by platform.
- **Study notes**:
  - Trace creation path: constructor → `__libcpp_thread_create` → `__thread_proxy`.
  - Validate join/detach ownership transitions when auditing runtime thread bugs.

## `sources/gaming/wine/include/msvcrt/time.h`
- **Purpose**: Wine MSVCRT C time API header with 32/64-bit time bridging and timezone globals.
- **Important symbols/configuration**:
  - Types: `clock_t`, `_timespec32`, `_timespec64`, `timespec`.
  - Timezone globals via function-backed macros: `_daylight`, `_dstbias`, `_timezone`, `_tzname`.
  - 32/64 dispatch controlled by `_USE_32BIT_TIME_T`, `_MSVCR_VER`, `_UCRT`; inline remaps for `ctime/gmtime/localtime/mktime/time`.
- **Dependencies**: `<corecrt_wtime.h>`, CRT scalar typedefs (`__time32_t`, `__time64_t`, `__msvcrt_long`), locale/time structs.
- **Integration role**: Compatibility shim that normalizes MSVCRT time symbols across CRT versions and time-width configurations.
- **Risks**:
  - Year-2038 exposure when `_USE_32BIT_TIME_T` paths are active.
  - Macro/function remapping can obscure which ABI is actually called.
  - Thread-safety caveats for legacy functions returning static buffers (`ctime`, `asctime`, etc.).
- **Study notes**:
  - Confirm build defines to know whether `time_t` maps to 32-bit or 64-bit entry points.
  - Prefer `_s` and explicit `_time64`-style APIs in new code for safety/clarity.

