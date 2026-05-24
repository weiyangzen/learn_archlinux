# Research: sources/gaming/wine/include/msvcrt/shared_mutex

Source group: `group-019990-6586b77bb869`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/msvcrt/set`
- **Purpose**: libc++ implementation of `std::set` and `std::multiset` in the Wine MSVCRT include tree, providing ordered associative containers.
- **Important symbols/config**:
  - Core templates: `set<_Key,_Compare,_Allocator>`, `multiset<_Key,_Compare,_Allocator>`.
  - Backing storage: `__tree<value_type, value_compare, allocator_type> __tree_`.
  - Feature gates: `_LIBCPP_STD_VER > 11/14/17`, `_LIBCPP_CXX03_LANG`.
  - C++17 node-handle APIs: `node_type`, `insert_return_type`, `extract`, `merge`.
  - Transparent lookup SFINAE: `__is_transparent<_Compare, _K2>`.
- **Dependencies**: `__config`, `__tree`, `__node_handle`, `<functional>`, `<version>`.
- **Integration role**: foundational STL container layer used by higher-level C++ code compiled against Wine’s bundled libc++ headers.
- **Risks/edge cases**:
  - Allocator compatibility assertions for `insert(node_type)` and `merge`.
  - Distinction between unique vs multi behavior is subtle (`__insert_unique` vs `__insert_multi`, etc.).
  - Some heterogeneous overloads for `set` call `__count_multi`/`__equal_range_multi`, worth verifying for intended semantics.
- **Study notes**:
  - Read alongside `__tree` to understand complexity/invariants.
  - Track C++ version conditionals to map ABI/API availability.

### FILE: `sources/gaming/wine/include/msvcrt/setjmp.h`
- **Purpose**: defines `jmp_buf`, `_JUMP_BUFFER`, `setjmp`/`longjmp` interface and architecture-specific register save layouts.
- **Important symbols/config**:
  - Arch-specific `_JUMP_BUFFER` for `__i386__`, `__x86_64__`, `__arm__`, `__aarch64__`.
  - `_JBLEN`, `_JBTYPE`, `typedef _JBTYPE jmp_buf[_JBLEN]`.
  - `setjmp` macro routing to `_setjmp`/`_setjmpex`, including builtin frame/SP entry helpers.
  - `_UCRT` handling of intrinsic setjmp variants.
- **Dependencies**: `<corecrt.h>`, compiler builtins (`__has_builtin`, `__builtin_sponentry`, `__builtin_frame_address`).
- **Integration role**: low-level non-local jump ABI bridge for C runtime compatibility on multiple CPU targets.
- **Risks/edge cases**:
  - ABI fragility: layout mismatches break unwinding/state restoration.
  - Macro indirection differs by target/UCRT; behavior can diverge across compilers.
- **Study notes**:
  - Validate against target MSVC/UCRT ABI docs when porting.
  - Treat as ABI contract, not an implementation detail to casually change.

### FILE: `sources/gaming/wine/include/msvcrt/share.h`
- **Purpose**: defines file-sharing mode constants (`SH_*`, `_SH_*`) used by CRT file-open APIs.
- **Important symbols/config**: `SH_COMPAT`, `SH_DENYRW`, `SH_DENYWR`, `SH_DENYRD`, `SH_DENYNO`, `SH_SECURE`, plus `_SH_*` aliases.
- **Dependencies**: none beyond internal guard macros.
- **Integration role**: compatibility shim for legacy MSVCRT-style share modes (e.g., `_sopen` ecosystem).
- **Risks/edge cases**:
  - Numeric flag conflicts with Unix-style expectations if code assumes POSIX semantics.
- **Study notes**:
  - Keep this header paired with callers using Windows CRT open/share APIs, not POSIX `open` sharing semantics.

### FILE: `sources/gaming/wine/include/msvcrt/shared_mutex`
- **Purpose**: libc++ implementation of `shared_mutex`, `shared_timed_mutex`, and `shared_lock`.
- **Important symbols/config**:
  - Internal primitive: `__shared_mutex_base` with `mutex`, two `condition_variable`s, and bit-packed `__state_`.
  - State bits: `__write_entered_` (high bit), `__n_readers_` mask.
  - Feature gating: `_LIBCPP_STD_VER > 11`; `shared_mutex` only for `_LIBCPP_STD_VER > 14`.
  - Thread annotations and availability macros.
- **Dependencies**: `__config`, `__mutex_base`, `<version>`, threading-enabled build.
- **Integration role**: read-write lock primitive for concurrent C++ components in Wine/libc++ builds.
- **Risks/edge cases**:
  - Fairness/starvation behavior depends on gate logic; writer/readers can contend heavily.
  - Correct timeout behavior relies on repeated `wait_until` loops and state checks.
  - Not available when `_LIBCPP_HAS_NO_THREADS`.
- **Study notes**:
  - Focus on `try_lock_until` / `try_lock_shared_until` state transitions.
  - `shared_lock` throws `system_error` on misuse (`EPERM`, `EDEADLK`).

### FILE: `sources/gaming/wine/include/msvcrt/signal.h`
- **Purpose**: CRT signal constants and declarations for `signal()`/`raise()`.
- **Important symbols/config**:
  - Signal IDs: `SIGINT`, `SIGILL`, `SIGFPE`, `SIGSEGV`, `SIGTERM`, `SIGBREAK`, `SIGABRT`, `NSIG`.
  - Handler type: `__sighandler_t`.
  - Special handlers: `SIG_DFL`, `SIG_IGN`, `SIG_ERR`.
  - Extra CRT hook: `__pxcptinfoptrs`.
- **Dependencies**: `<corecrt.h>`.
- **Integration role**: MSVCRT-compatible signal API for C code compiled in Wine environment.
- **Risks/edge cases**:
  - C signal behavior on Windows is narrower than POSIX expectations.
  - `__pxcptinfoptrs` implies interaction with structured exception paths.
- **Study notes**:
  - Treat as compatibility layer, not full Unix signal model.

### FILE: `sources/gaming/wine/include/msvcrt/span`
- **Purpose**: libc++ C++20 `std::span` implementation (fixed and dynamic extent), plus byte-view helpers.
- **Important symbols/config**:
  - `dynamic_extent = -1`.
  - Traits for constructor eligibility: `__is_span`, `__is_std_array`, `__is_span_compatible_container`.
  - Two specializations: `span<_Tp,_Extent>` and `span<_Tp,dynamic_extent>`.
  - Helpers: `as_bytes`, `as_writeable_bytes`.
  - Guard: `_LIBCPP_STD_VER > 17`.
- **Dependencies**: `__config`, `<array>`, `<iterator>`, `<type_traits>`, `<cstddef>`.
- **Integration role**: non-owning contiguous view abstraction used across modern C++ APIs.
- **Risks/edge cases**:
  - Runtime bounds checks are `_LIBCPP_ASSERT` (debug-oriented).
  - `as_writeable_bytes` disabled for `const` element types.
  - Constructor SFINAE can surprise with custom containers.
- **Study notes**:
  - Compare static-extent vs dynamic-extent behavior (size stored vs compile-time constant).
  - Check conversion rules between `span<U>` and `span<T>` carefully.

### FILE: `sources/gaming/wine/include/msvcrt/sstream`
- **Purpose**: libc++ implementation of string-based stream classes (`basic_stringbuf`, `istringstream`, `ostringstream`, `stringstream`).
- **Important symbols/config**:
  - `basic_stringbuf` holds `string_type __str_`, high-water mark `__hm_`, mode `__mode_`.
  - Overridden streambuf virtuals: `underflow`, `pbackfail`, `overflow`, `seekoff`, `seekpos`.
  - Move/swap logic reconstructs buffer pointers after string relocation.
  - C++03 gating around move operations.
- **Dependencies**: `__config`, `<ostream>`, `<istream>`, `<string>`, underlying `streambuf` APIs.
- **Integration role**: core text serialization/parsing in-memory stream facility.
- **Risks/edge cases**:
  - Pointer rebasing complexity during move/swap is error-prone.
  - `overflow()` growth via `capacity()`-based resize has nuanced behavior.
  - Mode flags (`in/out/app/ate`) materially alter buffer pointers and returned `str()`.
- **Study notes**:
  - Trace `str(const string_type&)` then `seekoff`/`overflow` interactions.
  - Validate invariants: `eback/gptr/egptr`, `pbase/pptr/epptr`, `__hm_`.

### FILE: `sources/gaming/wine/include/msvcrt/stack`
- **Purpose**: libc++ adapter for LIFO container `std::stack`.
- **Important symbols/config**:
  - Template `stack<_Tp,_Container=deque<_Tp>>`, storage member `container_type c`.
  - API wrappers: `top`, `push`, `emplace`, `pop`, comparison operators.
  - Allocator-aware constructors via `uses_allocator`.
  - Deduction guides when supported.
- **Dependencies**: `__config`, `<deque>`, container requirements (`back/push_back/pop_back`).
- **Integration role**: thin adapter used by code needing constrained LIFO interface over general containers.
- **Risks/edge cases**:
  - Underlying container determines behavior/performance/exception safety.
  - `emplace` return type differs by std version (`decltype(auto)` in newer modes).
- **Study notes**:
  - This header is mostly forwarding; deep behavior lives in chosen `container_type`.

### FILE: `sources/gaming/wine/include/msvcrt/stdarg.h`
- **Purpose**: maps standard variadic macros to CRT-provided implementations.
- **Important symbols/config**: `va_start`, `va_arg`, `va_end`, `va_copy` -> `_crt_va_*`.
- **Dependencies**: `<vadefs.h>`.
- **Integration role**: normalizes variadic handling across compilers/targets with CRT-specific primitives.
- **Risks/edge cases**:
  - Must match ABI/calling convention expectations from `vadefs.h`.
- **Study notes**:
  - Minimal wrapper; all real behavior is in `_crt_va_*`.

### FILE: `sources/gaming/wine/include/msvcrt/stdbool.h`
- **Purpose**: C `stdbool` compatibility definitions.
- **Important symbols/config**:
  - In C mode: `bool` -> `_Bool`, `true`/`false`.
  - `__bool_true_false_are_defined`.
- **Dependencies**: none.
- **Integration role**: standards compatibility for C sources using boolean macros.
- **Risks/edge cases**:
  - Avoid macro clashes in mixed C/C++ translation units.
- **Study notes**:
  - Straightforward shim; behavior suppressed in C++ mode.

### FILE: `sources/gaming/wine/include/msvcrt/stddef.h`
- **Purpose**: defines `offsetof`, `max_align_t`, `nullptr_t` exposure, and thread ID/handle CRT declarations.
- **Important symbols/config**:
  - `offsetof` uses `__builtin_offsetof` for GCC/Clang, fallback pointer arithmetic otherwise.
  - `typedef double max_align_t;`
  - C++: `std::nullptr_t` aliasing and `using`.
  - APIs: `__threadid()`, `__threadhandle()`, `_threadid` macro.
- **Dependencies**: `<corecrt.h>`.
- **Integration role**: fundamental type/macro substrate for both C and C++ code in this runtime.
- **Risks/edge cases**:
  - `max_align_t` choice may differ from other libc implementations.
  - Fallback `offsetof` forms are compiler/UB-sensitive if misused.
- **Study notes**:
  - Compare with platform headers when ABI-compatibility issues appear.

### FILE: `sources/gaming/wine/include/msvcrt/stdexcept`
- **Purpose**: libc++ exception class declarations (`logic_error`, `runtime_error`, derived classes) and throw helper functions.
- **Important symbols/config**:
  - Message storage via internal `__libcpp_refstring`.
  - Exception hierarchy matching standard.
  - Internal throwing helpers `__throw_*`; under `_LIBCPP_NO_EXCEPTIONS` they call `abort()`.
- **Dependencies**: `__config`, `<exception>`, `<iosfwd>`, optionally `<cstdlib>`.
- **Integration role**: shared standard exception ABI surface across libc++ consumers.
- **Risks/edge cases**:
  - Behavior flips from throw to abort in no-exception builds.
  - ABI attributes/macros (`_LIBCPP_EXCEPTION_ABI`) matter for linkage compatibility.
- **Study notes**:
  - Pair with libc++ source implementing constructors/destructors/`what()` bodies.

### FILE: `sources/gaming/wine/include/msvcrt/stdint.h`
- **Purpose**: fixed-width integer typedefs, limit macros, and integer constant macros for MSVCRT-compatible environment.
- **Important symbols/config**:
  - Typedef families: exact/least/fast/intmax/uintptr-related limits.
  - Macro gates for C++ exposure: `__STDC_LIMIT_MACROS`, `__STDC_CONSTANT_MACROS`, C++11+ checks.
  - `_WIN64`-dependent pointer-size limits (`INTPTR_*`, `SIZE_MAX`, `PTRDIFF_*`).
- **Dependencies**: `<corecrt.h>`, `<stddef.h>`.
- **Integration role**: core portability header used throughout C/C++ code for explicit-width integers.
- **Risks/edge cases**:
  - “fast” typedefs are policy choices, not guaranteed fastest.
  - Macro visibility differences in C++ can cause missing constants if guards not met.
- **Study notes**:
  - Confirm macro gates in mixed-standard builds to avoid missing `INT*_C`/limit macros.

### FILE: `sources/gaming/wine/include/msvcrt/stdio.h`
- **Purpose**: large MSVCRT `stdio` compatibility header; declares C stdio APIs, secure variants, and extensive UCRT inline wrappers.
- **Important symbols/config**:
  - Constants/macros: `EOF`, `BUFSIZ`, `SEEK_*`, `STDIN_FILENO`, `_IO*` flags.
  - File globals access: `_iob` via `__p__iob`/`__iob_func`.
  - Huge API surface: classic stdio, `_nolock`, secure `_s`, locale variants, scanning/printing variants.
  - UCRT path uses `__stdio_common_v*` backends for inline wrappers.
  - Conditional behavior: `_UCRT`, `_NO_CRT_STDIO_INLINE`, `_STDIO_DEFINED`.
- **Dependencies**: `<corecrt_wstdio.h>` plus varargs/types from CRT ecosystem.
- **Integration role**: primary C runtime I/O API bridge for both legacy and UCRT-style consumers.
- **Risks/edge cases**:
  - Many conditionally inlined wrappers; subtle behavior differences across build flags.
  - Legacy functions like `gets` remain declared (safety concern).
  - Return-value normalization (`ret < 0 ? -1 : ret`) may differ from caller expectations.
- **Study notes**:
  - For debugging formatting behavior, trace wrapper -> `__stdio_common_*` flags.
  - Review secure vs non-secure variant mappings carefully.

### FILE: `sources/gaming/wine/include/msvcrt/stdlib.h`
- **Purpose**: broad MSVCRT `stdlib` compatibility layer: constants, types, environment/process globals, conversion, allocation-adjacent and process-control APIs.
- **Important symbols/config**:
  - Core constants: `EXIT_*`, `RAND_MAX`, `_MAX_*`, `_TRUNCATE`.
  - Types: `div_t`, `ldiv_t`, `lldiv_t`, CRT float wrappers.
  - Global runtime variable accessors/macros (`_osver`, `__argc`, `_environ`, `_fmode`) with arch-conditional indirection.
  - Large API set for conversion, env, process exit, qsort/bsearch, handlers.
  - C++ overload helpers (e.g., `abs(long)`, `abs(long long)`).
- **Dependencies**: `<corecrt_malloc.h>`, `<corecrt_wstdlib.h>`, `<limits.h>`.
- **Integration role**: central CRT standard library header for Wine compatibility with MSVC-style code.
- **Risks/edge cases**:
  - Arch/compiler-conditional `div/ldiv` hacks on i386 non-MS toolchains can be brittle.
  - Many legacy APIs with security pitfalls (`_putenv`, non-_s converters, etc.).
  - Macro aliases (`max/min`, `environ`) can conflict with user code.
- **Study notes**:
  - Keep track of `_UCRT`/arch branches when diagnosing symbol resolution issues.
  - Treat this as ABI compatibility surface first, style-modern API second.

### FILE: `sources/gaming/wine/include/msvcrt/streambuf`
- **Purpose**: libc++ implementation of `basic_streambuf`, base class for iostream buffering and positioning.
- **Important symbols/config**:
  - Pointer triplets for get/put areas: `__binp_/__ninp_/__einp_` and `__bout_/__nout_/__eout_`.
  - Public buffer operations (`sbumpc`, `sgetc`, `sputc`, `sgetn`, `sputn`) delegate to virtual hooks when needed.
  - Default virtuals mostly no-op/failure (`underflow/overflow` return EOF, seek returns -1).
  - Contains explicit template instantiation declarations (unless disabled).
- **Dependencies**: `__config`, `<iosfwd>`, `<ios>`.
- **Integration role**: base abstraction used by `stringstream`, file streams, and custom stream buffers.
- **Risks/edge cases**:
  - Off-by-one/pointer-state errors in derived classes can corrupt stream behavior.
  - The include guard typo (`_LIBCPP_STEAMBUF`) is intentional here but unusual; consistency matters.
- **Study notes**:
  - Understand this class first before reading higher stream classes (`sstream`, filebuf-like implementations).
  - Map each public `s*` API to its fallback virtual path for debugging I/O behavior.

