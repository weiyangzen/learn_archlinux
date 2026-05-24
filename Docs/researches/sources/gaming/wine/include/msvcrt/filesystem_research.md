# Research: sources/gaming/wine/include/msvcrt/filesystem

Source group: `group-019981-48abaeba0588`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/msvcrt/deque`
- **Purpose:** Full libc++ `std::deque` implementation (not just declarations), adapted into Wine’s `msvcrt` include tree.
- **Important symbols/config:** `__deque_iterator`, `__deque_base`, `deque`; block sizing via `__deque_block_size` (`4096/sizeof(T)` else `16`); ABI toggle `_LIBCPP_ABI_INCOMPLETE_TYPES_IN_DEQUE`; allocator propagation paths for copy/move/swap.
- **Dependencies:** libc++ internals (`__config`, `__split_buffer`, allocator/type-trait helpers), STL algorithms/iterators, exception helpers.
- **Integration role:** Supplies Windows-targeted C++ code (built against Wine headers) with libc++ deque behavior, including C++03/C++11+ and C++20 erase/erase_if branches.
- **Risks:** High complexity around segmented-buffer reallocation and iterator math; subtle alias-handling logic (`__move*_and_check`) can regress under refactors; ABI/config macro mismatches can break binary compatibility.

### FILE: `sources/gaming/wine/include/msvcrt/direct.h`
- **Purpose:** MSVCRT-style directory/path API declarations for narrow-char functions.
- **Important symbols/config:** `_diskfree_t`; `_chdir/_mkdir/_rmdir/_getcwd/_getdcwd/_getdrive/_getdrives`; inline POSIX-looking wrappers `chdir/getcwd/mkdir/rmdir`.
- **Dependencies:** `corecrt_wdirect.h`, `corecrt` types/macros (`_ACRTIMP`, calling conventions).
- **Integration role:** Compatibility facade so Windows/MSVCRT code compiles under Wine with expected names/signatures.
- **Risks:** `_diskfree_t` duplication across headers relies on guard consistency; inline wrapper names may conflict with other libc environments in mixed builds.

### FILE: `sources/gaming/wine/include/msvcrt/dirent.h`
- **Purpose:** Minimal compatibility shim.
- **Important symbols/config:** No own declarations; just includes `<direct.h>`.
- **Dependencies:** `direct.h`.
- **Integration role:** Satisfies source trees that include `dirent.h` in MSVCRT-oriented codepaths.
- **Risks:** Not POSIX `dirent` semantics (no `DIR`, `readdir`), so portability assumptions can fail.

### FILE: `sources/gaming/wine/include/msvcrt/dos.h`
- **Purpose:** DOS-era MSVCRT constants/types plus `_getdiskfree`.
- **Important symbols/config:** `_A_*` attribute flags; `_diskfree_t`; `diskfree_t` alias; `_getdiskfree`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Legacy API surface used by older Windows code and compatibility layers.
- **Risks:** Attribute macro overlap with other headers (`io.h`) can cause redefinition noise; semantics are legacy and not cross-platform-stable.

### FILE: `sources/gaming/wine/include/msvcrt/eh.h`
- **Purpose:** C++ exception-handling control API header (MSVC-style).
- **Important symbols/config:** `terminate_handler`, `unexpected_handler`, `_se_translator_function`; `set_terminate`, `set_unexpected`, `set_se_translator`, `terminate`, `unexpected`, `__uncaught_exception(s)`.
- **Dependencies:** `corecrt.h`; forward declaration of `_EXCEPTION_POINTERS`.
- **Integration role:** Bridges C++ EH runtime control hooks expected by MSVC-targeted code.
- **Risks:** `unexpected` is legacy/removed in modern C++; SEH translator behavior is runtime-specific and easy to misuse across module boundaries.

### FILE: `sources/gaming/wine/include/msvcrt/errno.h`
- **Purpose:** Defines MSVCRT errno values and access API.
- **Important symbols/config:** Numeric `E*` macros; POSIX-extension block gated by `_CRT_NO_POSIX_ERROR_CODES`; `_errno()` and `#define errno (*_errno())`.
- **Dependencies:** `corecrt.h`.
- **Integration role:** Provides stable numeric error contract for Windows CRT-compatible code in Wine.
- **Risks:** Numeric mappings differ from some Unix libcs; compile-time gating can change available symbols and break assumptions in shared code.

### FILE: `sources/gaming/wine/include/msvcrt/exception`
- **Purpose:** libc++ `<exception>` API surface (with Microsoft ABI split paths).
- **Important symbols/config:** `std::exception`, `bad_exception`, `terminate/unexpected` handlers, `exception_ptr`, `current_exception`, `rethrow_exception`, `nested_exception`, `throw_with_nested`, `rethrow_if_nested`; `_LIBCPP_ABI_MICROSOFT` branches.
- **Dependencies:** libc++ config/type traits, optional `vcruntime_exception.h`, C++ runtime exception support.
- **Integration role:** Core exception ABI/contracts for C++ code compiled against Wine’s MSVCRT/libc++ headers.
- **Risks:** ABI divergence between Microsoft and non-Microsoft paths is sensitive; no-exceptions builds alter behavior (`abort` paths), which can surprise callers.

### FILE: `sources/gaming/wine/include/msvcrt/fcntl.h`
- **Purpose:** File open-mode macro definitions (`_O_*` and `O_*` aliases).
- **Important symbols/config:** Access modes, create/truncate/exclusive flags, text/binary/unicode text mode flags (`_O_WTEXT/_O_U16TEXT/_O_U8TEXT`).
- **Dependencies:** `corecrt.h`.
- **Integration role:** Lets `open`-style code compile with Windows-compatible flag values.
- **Risks:** Flag semantics are CRT/OS-specific; mixing with POSIX expectations can cause behavioral mismatches (text translation, inheritance, temporary semantics).

### FILE: `sources/gaming/wine/include/msvcrt/fenv.h`
- **Purpose:** Floating-point environment API and constants.
- **Important symbols/config:** `FE_*` mapped to `_RC_*`/`_SW_*`; `fenv_t` (`_Fe_ctl`, `_Fe_stat`), `fexcept_t`; standard `fe*` function declarations.
- **Dependencies:** `float.h` for control/status bit definitions.
- **Integration role:** Exposes C99-style fenv operations through Wine’s MSVCRT-compatible layer.
- **Risks:** Backend support varies by architecture/runtime; mapping correctness depends on `float.h` control-word compatibility.

### FILE: `sources/gaming/wine/include/msvcrt/filesystem`
- **Purpose:** Large libc++ `<filesystem>` header with `path`, status enums, iterators, and inline wrappers over internal `__*` filesystem operations.
- **Important symbols/config:** `path` (UTF conversion pipeline via `_PathCVT`/`__is_pathable`), `file_status`, `filesystem_error`, `directory_entry` cache model, `directory_iterator`, `recursive_directory_iterator`, `copy_options/perms/directory_options`.
- **Dependencies:** libc++ internals, `<system_error>`, `<string_view>`, chrono, locale, memory; non-inline backend functions declared as `_LIBCPP_FUNC_VIS __...`.
- **Integration role:** C++17 filesystem facade in Wine’s MSVCRT include set, with throwing and `error_code` overload patterns aligned to standard API.
- **Risks:** Correctness depends heavily on out-of-line `__*` implementations; path normalization and encoding conversion are subtle; iterator caching/error propagation paths are complex and easy to regress.

### FILE: `sources/gaming/wine/include/msvcrt/float.h`
- **Purpose:** Floating-point limits, control-word/status masks, and CRT fp helper declarations.
- **Important symbols/config:** `DBL_*`, `FLT_*`, `LDBL_*`; control masks (`_MCW_*`), exception/status bits (`_SW_*`), rounding/precision constants (`_RC_*`, `_PC_*`), `_CW_DEFAULT` per arch.
- **Dependencies:** `corecrt.h`; architecture guards (`__i386__`, `__x86_64__`).
- **Integration role:** Base numeric/fenv contract used by both C and C++ runtime-facing headers (`fenv.h` etc.) in Wine.
- **Risks:** `long double` is aliased to `double` here (MSVC-like), which differs from many Unix ABIs; architecture-specific defaults can create cross-target behavioral differences.

