# Research: sources/gaming/mangohud/src/mesa/util/os_socket.h

Source group: `group-017907-383ce7e23f0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/mangohud/src/mesa/util/detect_os.h`

- **Purpose**: Centralized preprocessor OS-family detection for Mesa utility code, exposing normalized `DETECT_OS_*` feature macros.
- **Important symbols/config**:
  - Platform flags: `DETECT_OS_LINUX`, `..._ANDROID`, `..._BSD` variants, `..._WINDOWS`, `..._UNIX`, etc.
  - Normalization step at end forces every `DETECT_OS_*` macro to `0` or `1`, enabling safe `#if DETECT_OS_X` usage.
  - Notable rule: Android sets `DETECT_OS_ANDROID` but also inherits Linux/Unix flags.
- **Dependencies**: Compiler predefined macros only (`__linux__`, `__APPLE__`, `_WIN32`, etc.); no runtime deps.
- **Integration role**: Foundational include used by OS-abstraction layers (e.g., time/socket code) to choose compile-time implementations.
- **Risks**:
  - Coverage can lag new/less-common targets.
  - Ambiguous multi-identity platforms (e.g., Cygwin, Android) can trigger unintended Unix/Linux branches if callers assume exclusivity.
- **Study notes**: Treat this as capability tagging, not strict mutually-exclusive OS identity.

---

## `sources/gaming/mangohud/src/mesa/util/macros.h`

- **Purpose**: Small shared macro utility header for array sizing, unreachable assertions, and symbol visibility.
- **Important symbols/config**:
  - `ARRAY_SIZE(x)` for compile-time element count.
  - `UNREACHABLE(str)`:
    - Uses `__builtin_unreachable` when available, MSVC `__assume(0)` otherwise, always guarded by `assert(!str)`.
    - `(void)"" str` enforces string-literal input.
  - `PUBLIC` = `__attribute__((visibility("default")))`.
  - Haiku C-only compatibility alias for `static_assert`.
- **Dependencies**:
  - `c99_compat.h`, `c11_compat.h`.
  - Compiler feature checks: `HAVE___BUILTIN_UNREACHABLE`, `__has_builtin`, `_MSC_VER`.
- **Integration role**: Cross-module consistency for low-level compile/runtime assumptions and exported symbol annotations.
- **Risks**:
  - `PUBLIC` is GCC/Clang-style; portability depends on build-system handling for non-supporting compilers.
  - `UNREACHABLE` in release may remove safety paths aggressively if misused.
- **Study notes**: Check where `HAVE___BUILTIN_UNREACHABLE` is defined in build config; behavior depends on it.

---

## `sources/gaming/mangohud/src/mesa/util/os_socket.c`

- **Purpose**: Minimal socket abstraction wrapper with Linux implementation and non-Linux stubs.
- **Important symbols/config**:
  - Linux-only real support (`#if defined(__linux__)`), especially:
    - `os_socket_listen_abstract` creates Unix **abstract namespace** socket (`sun_path + 1`).
    - `os_socket_block` toggles `O_NONBLOCK`.
  - Non-Linux branch returns `-1` and sets `errno` to `-ENOSYS`.
- **Dependencies**:
  - Linux syscalls/libs: `socket`, `bind`, `listen`, `accept`, `recv`, `send`, `fcntl`, `close`.
  - Header contract from `os_socket.h`.
- **Integration role**: Provides a stable API for local IPC use-sites without exposing syscall details.
- **Risks**:
  - Resource leak in Linux path: on `bind` failure, socket `s` is not closed.
  - `listen` return value ignored.
  - `strncpy` + `strlen(path)` mismatch risk: bind length uses original `path`, not truncated copied length.
  - Stub branch sets `errno = -ENOSYS` (nonstandard sign; typical errno assignment is positive code).
- **Study notes**: This abstraction is Linux-centric; portability currently means graceful failure, not alternative implementations.

---

## `sources/gaming/mangohud/src/mesa/util/os_socket.h`

- **Purpose**: Public C API for socket helper abstraction used by utility/IPC code.
- **Important symbols/config**:
  - APIs: `os_socket_listen_abstract`, `os_socket_accept`, `os_socket_recv/send`, `os_socket_block`, `os_socket_close`.
  - MSVC compatibility typedef for `ssize_t` via `BaseTsd.h`.
  - `extern "C"` guards for C++ consumers.
- **Dependencies**: `stdio.h` (for `size_t`), `stdbool.h`; platform-specific type bridge on MSVC.
- **Integration role**: Decouples callers from OS-specific syscall signatures and conditional compilation.
- **Risks**:
  - API appears portable, but implementation support is effectively Linux-only in current `.c`.
- **Study notes**: Consumers should handle failure paths robustly on non-Linux builds.

---

## `sources/gaming/mangohud/src/mesa/util/os_time.c`

- **Purpose**: OS abstraction for monotonic-ish timing, sleep, and spin-wait helpers with timeout handling.
- **Important symbols/config**:
  - Clock selection: `MANGOHUD_CLOCKTYPE` prefers `CLOCK_MONOTONIC_RAW`, then `CLOCK_MONOTONIC_FAST`, else `CLOCK_MONOTONIC`.
  - `os_time_get_nano`:
    - Linux/BSD: `clock_gettime`.
    - Other Unix: `gettimeofday` fallback.
    - Windows: `QueryPerformanceCounter/Frequency`.
  - `os_time_sleep`:
    - Linux: `clock_nanosleep` loop on `EINTR`.
    - Unix: `usleep`.
    - Windows: `Sleep` with ceil-to-ms behavior.
  - Wait helpers: `os_wait_until_zero`, `_abs_timeout` poll `volatile int` and `sched_yield` on Unix.
  - Atomic read macro optionally uses GCC `__atomic_load_n(..., __ATOMIC_ACQUIRE)`.
- **Dependencies**:
  - `os_time.h`, `detect_os.h`.
  - POSIX/Windows timing and scheduling APIs.
  - Optional compile flag `USE_GCC_ATOMIC_BUILTINS`.
- **Integration role**: Core timing primitive layer likely reused by synchronization, polling, and timeout-sensitive utility code.
- **Risks**:
  - Non-Linux Unix fallback (`gettimeofday`) is not monotonic; conflicts with API assumptions in timeout helpers.
  - Busy-wait loops can consume CPU under contention.
  - `volatile int` is not full synchronization; correctness depends on external memory-order discipline.
- **Study notes**: Distinguish “monotonic clock quality” per target; behavior differs materially across Unix subclasses.

---

## `sources/gaming/mangohud/src/mesa/util/os_time.h`

- **Purpose**: Public interface for OS-independent time and wait utilities.
- **Important symbols/config**:
  - `OS_TIMEOUT_INFINITE = 0xffffffffffffffffull` (must match external timeout conventions).
  - APIs for nanosecond time, sleep, relative→absolute timeout conversion, and wait-until-zero variants.
  - Inline `os_time_timeout(start,end,curr)` handles wrap-around interval logic.
- **Dependencies**: Standard integer/bool headers; C++ linkage guard.
- **Integration role**: Contract layer for code needing portable timeout arithmetic and wait loops.
- **Risks**:
  - Documentation expects monotonic `os_time_get_nano`; implementation may violate this on some Unix fallbacks.
  - Infinite-time sentinel coupling (“must be equal to PIPE_TIMEOUT_INFINITE”) creates cross-module constant dependency risk.
- **Study notes**: Verify all callers use nanoseconds consistently; interface mixes microsecond sleep input with nanosecond timeout APIs.

