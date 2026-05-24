# Research: sources/base-system/systemd/src/libc/musl/meson.build

Source group: `group-008685-93a729e69736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/libc/musl/crypt.c`

- **Purpose:** Provides fallback/missing `crypt` helpers with a deliberately reduced feature set for musl builds, forcing SHA-512 style salts (`$6$`).
- **Important symbols/configuration:**
  - `missing_crypt_preferred_method()` returns `"$6$"`.
  - `missing_crypt_gensalt_ra(...)` ignores inputs (`prefix`, `count`, `rbytes`, `nrbytes`) and always generates a 16-char salt from `getrandom()` bytes mapped through a 64-char table.
  - `missing_crypt_ra(...)` manages `struct crypt_data` allocation/reuse and normalizes `crypt_r()` errors to `NULL`.
- **Dependencies:** `<crypt.h>` (`crypt_r`, `struct crypt_data`), `<sys/random.h>` (`getrandom`), libc allocation/string/errno APIs.
- **Integration role:** Compatibility shim to match caller expectations (notably “`NULL` on error”) while avoiding legacy hash-method support.
- **Risks/edge cases:**
  - Silent argument ignoring in salt generation could surprise callers expecting configurable method/rounds.
  - `getrandom()` failure path is strict (good for security, but can hard-fail in constrained environments).
  - If `crypt_r()` returns `'*'`-prefixed failure strings, wrapper maps to `NULL`; behavior depends on downstream error handling.
- **Study notes:** This is intentionally opinionated toward secure-default SHA-512 and minimal implementation surface, not full `crypt` feature parity.

---

### FILE: `sources/base-system/systemd/src/libc/musl/meson.build`

- **Purpose:** Build-system gate and source registration for musl-specific libc wrapper sources.
- **Important symbols/configuration:**
  - `if get_option('libc') != 'musl' subdir_done()` disables this subtree unless musl is selected.
  - Appends `crypt.c`, `printf.c`, `stdio.c`, `stdlib.c`, `string.c`, `unistd.c` to `libc_wrapper_sources`.
- **Dependencies:** Meson option `libc`; consuming build logic that compiles `libc_wrapper_sources`.
- **Integration role:** Central switch ensuring wrappers are only compiled/linked in musl builds.
- **Risks/edge cases:** Misconfigured `libc` option could exclude required wrappers or include wrong compatibility code.
- **Study notes:** This file defines the scope of musl behavioral shims; useful entrypoint for impact analysis.

---

### FILE: `sources/base-system/systemd/src/libc/musl/printf.c`

- **Purpose:** Implements `parse_printf_format()` compatibility logic using a local format parser and type-mapping table.
- **Important symbols/configuration:**
  - Parsing helpers: `consume_nonarg`, `consume_num`, `consume_argn`, `consume_flags`.
  - State machine enums: `state` (length/modifier parsing) and `type` (argument classes).
  - `pa_types[]` maps local types to glibc `PA_*`/flag bitmasks with compile-time width checks (`ULLONG_MAX`, `UINTMAX_MAX`, `SIZE_MAX`).
  - `states[][]` transition table decodes conversion specifiers and modifiers.
- **Dependencies:** `<printf.h>` (`PA_*` constants/interface), integer limit macros, `memset`, `strncmp`-style parser primitives.
- **Integration role:** Enables callers that rely on glibc-style format introspection APIs, bridging musl gaps.
- **Risks/edge cases:**
  - Complex parser/state table is correctness-sensitive; malformed formats fall through as invalid/`%m` handling.
  - Behavior for uncommon specifier combinations depends entirely on encoded table coverage.
  - Uses positional and sequential argument tracking (`$` forms + `*` width/precision), so off-by-one bugs would be impactful.
- **Study notes:** The core is table-driven; auditing should focus on `states` coverage and `pa_types` ABI assumptions across architectures.

---

### FILE: `sources/base-system/systemd/src/libc/musl/stdio.c`

- **Purpose:** Wraps character/string output functions with explicit writability checks to emulate expected failure behavior.
- **Important symbols/configuration:**
  - Macros `DEFINE_PUT` and `DEFINE_FPUTS` generate `_check_writable` wrappers.
  - Wrappers set `errno = EBADF` and return `EOF` when `!__fwritable(stream)`.
  - Undefines stdio macros (`putc`, `fputc`, etc.) before defining wrappers.
- **Dependencies:** `<stdio_ext.h>` (`__fwritable`), standard stdio functions and errno.
- **Integration role:** Ensures calls fail consistently on non-writable streams before delegating to libc function implementations.
- **Risks/edge cases:**
  - Reliance on non-standard `__fwritable` may be libc-specific.
  - Behavior differences vs native musl/glibc might still exist beyond writability precheck.
- **Study notes:** Small but behaviorally important shim for error semantics around stream writability.

---

### FILE: `sources/base-system/systemd/src/libc/musl/stdlib.c`

- **Purpose:** Provides `strtoll_fallback` to align musl behavior with glibc expectations in one specific parsing case.
- **Important symbols/configuration:**
  - `#undef strtoll` to bypass header remapping.
  - `strtoll_fallback(...)` special-cases strings starting with `'.'`: returns `0` and sets `endptr` to input start.
- **Dependencies:** Standard `strtoll` from `<stdlib.h>`.
- **Integration role:** Compatibility adapter for caller code that assumes glibc’s non-error handling of leading `'.'`.
- **Risks/edge cases:** Introduces deliberate semantic divergence from native musl; callers may rely on this and mask invalid input.
- **Study notes:** Very targeted behavioral patch; easy to test with `".123"` and normal numeric strings.

---

### FILE: `sources/base-system/systemd/src/libc/musl/string.c`

- **Purpose:** Implements `strerror_r_gnu` wrapper to approximate glibc-style unknown-error behavior and fix musl catchall-message quirks.
- **Important symbols/configuration:**
  - Constants: `ERRNO_MAX=4095`, `ERRNO_BUF_LEN=1024`.
  - `#undef strerror_r` to call native symbol.
  - Returns `"Success"` for `errnum==0`; otherwise tries native `strerror_r`, compares against message for `0`, and falls back to `"Unknown error %i"`.
- **Dependencies:** `strerror_r`, `strncmp`, `snprintf`, errno/string/stdio headers.
- **Integration role:** Normalizes error-string behavior expected by glibc-oriented code paths.
- **Risks/edge cases:**
  - `buflen==0` returns string literal `"Unknown error"` (no buffer write), which may differ from strict caller expectations.
  - Uses heuristic comparison against `strerror_r(0,...)`; locale/message differences could affect fallback decision.
  - Assumes Linux errno range upper bound 4095.
- **Study notes:** Core intent is message-shape compatibility, not strict POSIX/GNU API fidelity in every corner case.

---

### FILE: `sources/base-system/systemd/src/libc/musl/unistd.c`

- **Purpose:** Adds syscall-level wrappers for APIs that may be missing in musl headers/libs.
- **Important symbols/configuration:**
  - `missing_close_range(unsigned first_fd, unsigned end_fd, unsigned flags)` calls `syscall(__NR_close_range, ...)`.
  - `missing_execveat(int dirfd, const char *pathname, char * const argv[], char * const envp[], int flags)` calls `syscall(__NR_execveat, ...)`.
- **Dependencies:** `<sys/syscall.h>` syscall numbers and `syscall(2)`.
- **Integration role:** Exposes expected interfaces by direct kernel syscall forwarding when libc does not provide wrappers.
- **Risks/edge cases:**
  - Availability depends on kernel support and `__NR_*` definitions at build/runtime.
  - `close_range` uses unsigned fd parameters (matching glibc interface choice) though userspace often treats FDs as signed ints.
- **Study notes:** Thin wrappers; primary concerns are portability/kernel compatibility, not algorithmic correctness.

