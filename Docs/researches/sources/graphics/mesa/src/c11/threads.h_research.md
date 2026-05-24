# Research: sources/graphics/mesa/src/c11/threads.h

Source group: `group-020833-223cbf30422b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/c11/threads.h`

**Purpose**
- Provides a portability layer for C11 `<threads.h>` APIs when native support is missing (`!HAVE_THRD_CREATE`).
- Normalizes thread, mutex, condition variable, once, and thread-specific storage interfaces across Win32 and pthread platforms.

**Important symbols / configuration**
- Platform gates:
- `_WIN32 && !HAVE_PTHREAD` uses Windows-compatible typedef shims.
- `HAVE_PTHREAD` maps directly to pthread types.
- `HAVE_THRD_CREATE` bypasses emulation and includes system `<threads.h>`.
- TLS compatibility:
- Defines `_Thread_local` for MSVC/GCC fallback when needed.
- Defines `thread_local` macro for C (not C++).
- API surface:
- Type aliases: `cnd_t`, `thrd_t`, `tss_t`, `mtx_t`, `once_flag`.
- Constants: `mtx_plain`, `mtx_recursive`, `mtx_timed`; `thrd_success`, `thrd_timedout`, `thrd_error`, `thrd_busy`, `thrd_nomem`.
- Declares full C11-like thread API (`thrd_*`, `mtx_*`, `cnd_*`, `tss_*`, `call_once`).
- `TSS_DTOR_ITERATIONS` sourced from pthread macro when available, else fallback `1`.

**Dependencies**
- Local dependency: `"c11/time.h"` for `struct timespec`/`timespec_get` compatibility.
- Standard headers: `errno.h`, `limits.h`, `stdlib.h`.
- OS backends: `<pthread.h>` (+`unistd.h`) or Windows headers (`io.h`, `process.h`).

**Integration role**
- Acts as a stable include for Mesa code that wants C11-style threading API regardless of compiler/libc feature level.
- Likely paired with corresponding implementation units in the same portability layer.

**Risks / caveats**
- Macro namespace changes (`thread_local`, `timespec`-related through included header) can affect include-order-sensitive code.
- Windows `mtx_t` is a mock `CRITICAL_SECTION` layout; ABI assumptions are fragile if mixed with native APIs incorrectly.
- `_Thread_local` may remain undefined on unsupported compilers by design, causing compile failures instead of silent non-TLS behavior.
- If both system and emulated threading facilities are inconsistently detected, behavior may diverge across build targets.

**Study notes**
- Track build-system definitions (`HAVE_THRD_CREATE`, `HAVE_PTHREAD`) first; they decide the entire code path.
- Confirm where function bodies live to validate semantic parity with C11 return codes and timing behavior.
- Verify cross-language (`extern "C"`, `[[noreturn]]`/`_Noreturn`) handling in mixed C/C++ builds.

---

### `sources/graphics/mesa/src/c11/time.h`

**Purpose**
- Supplies C11/C23 time-base constants and `timespec_get` compatibility where platform headers are incomplete or inconsistent.

**Important symbols / configuration**
- Feature probe logic:
- If all of `TIME_UTC`, `TIME_MONOTONIC`, `TIME_ACTIVE`, `TIME_THREAD_ACTIVE`, `TIME_MONOTONIC_RAW` are present, no emulation macro path is used.
- Otherwise defines `_TIMESPEC_GET_NEED_IMPL`, redefines time-base constants, and maps `timespec_get` to `c23_timespec_get`.
- `struct timespec` fallback is provided when `HAVE_STRUCT_TIMESPEC` is absent.
- Apple/C++ compatibility:
- Forces declaration path for `timespec_get` on macOS with pre-C++17 mode.

**Dependencies**
- Standard `<time.h>` is always included.
- Build-time macro from Meson (`HAVE_STRUCT_TIMESPEC`) controls local `struct timespec` definition.

**Integration role**
- Foundation header used by threading emulation and any code needing consistent `timespec`/time-base APIs across libc/compiler variants.
- Prevents missing declarations on specific toolchain combinations (notably MinGW/MSVC/macOS C++14).

**Risks / caveats**
- Redefining `timespec_get` to `c23_timespec_get` can surprise external code if headers are mixed inconsistently.
- Undefining and redefining `TIME_*` macros may conflict with system headers or third-party assumptions.
- Conditional `struct timespec` definition requires accurate build detection to avoid duplicate-type issues.

**Study notes**
- Check where `c23_timespec_get` is implemented and whether all defined bases are truly supported at runtime.
- Validate Meson detection accuracy for `HAVE_STRUCT_TIMESPEC` on each target toolchain.
- For Apple C++ builds, verify this header is included before code that calls `timespec_get` to ensure declaration visibility.

