# Folder Research: sources/base-system/bash/lib/sh

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 82
- Recursive files: 82
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/lib/sh/Makefile.in`

- Status: `OK`
- Autoconf-templated build script for Bash `lib/sh` static library (`libsh.a`). It defines compile flags, source/object membership, archive rules, and a dense dependency map for portability modules.
- - Library target: `LIBRARY_NAME = libsh.a`.

### `sources/base-system/bash/lib/sh/anonfile.c`

- Status: `OK`
- Provides temporary anonymous-file creation logic used by Bash, preferring memory-backed descriptors when available.
- - `anonopen(const char *name, int flags, char **fn)`:

### `sources/base-system/bash/lib/sh/casemod.c`

- Status: `OK`
- Implements case transformation engine for shell string operations, including pattern-scoped and word-scoped behavior.
- - Flag constants (must align with `externs.h`):

### `sources/base-system/bash/lib/sh/clktck.c`

- Status: `OK`
- Returns runtime clock tick frequency used to convert `clock_t` units to seconds.
- - `get_clk_tck(void)` with static cache `retval`.

### `sources/base-system/bash/lib/sh/clock.c`

- Status: `OK`
- Converts `clock_t` values into user-facing minute/second/millisecond format.
- - Guarded by `HAVE_TIMES`.

### `sources/base-system/bash/lib/sh/compat.c`

- Status: `OK`
- Back-compat wrappers for loadable builtins expecting older symbol names.
- - `legal_number` -> `valid_number`

### `sources/base-system/bash/lib/sh/dprintf.c`

- Status: `OK`
- Fallback implementation of `dprintf(3)` using stdio when libc lacks it.
- - `dprintf(int fd, const char *format, ...)`:

### `sources/base-system/bash/lib/sh/eaccess.c`

- Status: `OK`
- Implements effective-UID/GID access checking and robust `stat` wrappers for shell path semantics.
- - `sh_stat(const char *path, struct stat *finfo)`:

### `sources/base-system/bash/lib/sh/fmtullong.c`

- Status: `OK`
- Type-specialized unsigned long long formatter built by macro-instantiating `fmtulong.c`.
- - Macro remapping:

### `sources/base-system/bash/lib/sh/fmtulong.c`

- Status: `OK`
- Core base-conversion routine for unsigned/signed integer-to-string formatting (bases 2..64).
- - API: `fmtulong(UNSIGNED_LONG ui, int base, char *buf, size_t len, int flags)`.

### `sources/base-system/bash/lib/sh/fmtumax.c`

- Status: `OK`
- `uintmax_t` formatter variant generated from `fmtulong.c`.
- - Macro remapping:

### `sources/base-system/bash/lib/sh/fnxform.c`

- Status: `OK`
- Filename encoding transformation bridge (notably macOS UTF-8-MAC normalization) via `iconv`.
- - `fnx_tofs(char *string, size_t len)`: current locale -> `UTF-8-MAC`.

### `sources/base-system/bash/lib/sh/fpurge.c`

- Status: `OK`
- Portable implementation of `fpurge(3)` to discard pending stdio buffer contents across differing libc internals.
- - Provides `fpurge(FILE *fp)` when missing.

### `sources/base-system/bash/lib/sh/getcwd.c`

- Status: `OK`
- Fallback `getcwd` implementation for systems lacking reliable libc `getcwd`.
- - Compiled only when `!HAVE_GETCWD`.

### `sources/base-system/bash/lib/sh/getenv.c`

- Status: `OK`
- Optional replacement for libc environment APIs to make exported shell variable state authoritative.
- - Active only under `CAN_REDEFINE_GETENV`.

### `sources/base-system/bash/lib/sh/gettimeofday.c`

- Status: `OK`
- Gnulib-derived fallback `gettimeofday` implementation for missing/broken systems.
- - Built only when `!HAVE_GETTIMEOFDAY`.

### `sources/base-system/bash/lib/sh/inet_aton.c`

- Status: `OK`
- Compatibility implementation of `inet_aton` for IPv4 textual parsing.
- - Enabled when lacking system `inet_aton` and network headers exist.

### `sources/base-system/bash/lib/sh/input_avail.c`

- Status: `OK`
- Checks read-availability on file descriptors and optionally blocks until N bytes become available.
- - `input_avail(int fd)`:

### `sources/base-system/bash/lib/sh/itos.c`

- Status: `OK`
- Convenience wrappers converting integer types to decimal strings.
- - `inttostr`, `uinttostr`: caller-supplied buffer conversion.

### `sources/base-system/bash/lib/sh/mailstat.c`

- Status: `OK`
- `stat`-like view for mailbox paths, with special aggregation for Maildir directories.
- - `mailstat(const char *path, struct stat *st)`:

### `sources/base-system/bash/lib/sh/makepath.c`

- Status: `OK`
- Joins directory-prefix path fragments with target subpaths under shell-specific rules.
- - API: `sh_makepath(const char *path, const char *dir, int flags)`.

### `sources/base-system/bash/lib/sh/mbscasecmp.c`

- Status: `OK`
- Case-insensitive multibyte string comparison fallback.
- - Built when `!HAVE_MBSCASECMP && HANDLE_MULTIBYTE`.

### `sources/base-system/bash/lib/sh/mbschr.c`

- Status: `OK`
- Multibyte-safe `strchr` replacement that avoids false hits inside multibyte code units.
- - `mbschr(const char *s, int c)`.

### `sources/base-system/bash/lib/sh/mbscmp.c`

- Status: `OK`
- Multibyte-aware full-string comparison fallback.
- - Enabled when `!HAVE_MBSCMP && HANDLE_MULTIBYTE`.

### `sources/base-system/bash/lib/sh/mbsncmp.c`

- Status: `OK`
- Multibyte-aware prefix comparison for up to N multibyte characters.
- - Built when `!HAVE_MBSNCMP && HANDLE_MULTIBYTE`.

### `sources/base-system/bash/lib/sh/memset.c`

- Status: `OK`
- Minimal fallback implementation of `memset` for old targets.
- - `memset(char *str, int c, unsigned int len)` loops bytewise and returns original pointer.

### `sources/base-system/bash/lib/sh/mktime.c`

- Status: `OK`
- Portable `mktime`/`timelocal` implementation with DST and leap-second aware probing logic.
- - Exports `mktime(struct tm *tp)` and internal `__mktime_internal(...)` inversion routine.

### `sources/base-system/bash/lib/sh/netconn.c`

- Status: `OK`
- Detects whether an fd refers to a socket/network connection.
- - `isnetconn(int fd)`:

### `sources/base-system/bash/lib/sh/netopen.c`

- Status: `OK`
- Implements `/dev/tcp/host/port` and `/dev/udp/host/port` style network open behavior for Bash.
- - `netopen(char *path)` parses network pseudo-path and dispatches by protocol char (`path[5]`, `t`/`u`).

### `sources/base-system/bash/lib/sh/oslib.c`

- Status: `OK`
- Collection of fallback/compat system utilities absent on some Unix variants.
- Potentially defines, depending on feature tests:

### `sources/base-system/bash/lib/sh/pathcanon.c`

- Status: `OK`
- Lexically canonicalizes paths (`.`, `..`, repeated slashes) with optional existence checks during reduction.
- - API: `sh_canonpath(char *path, int flags)`.

### `sources/base-system/bash/lib/sh/pathphys.c`

- Status: `OK`
- Resolves paths to physical absolute forms by expanding symlinks component-by-component.
- - `sh_physpath(char *path, int flags)`:

### `sources/base-system/bash/lib/sh/random.c`

- Status: `OK`
- Random number support for Bash `$RANDOM`-style behavior and stronger seed sources.
- - PRNG core: `intrand32` (Park-Miller minimal standard).

### `sources/base-system/bash/lib/sh/reallocarray.c`

- Status: `OK`
- Overflow-safe array reallocation helper.
- - `reallocarray(void *ptr, size_t nmemb, size_t size)`.

### `sources/base-system/bash/lib/sh/rename.c`

- Status: `OK`
- Fallback `rename` implementation for systems lacking native `rename(2)`.
- - Enabled when `!HAVE_RENAME`.

### `sources/base-system/bash/lib/sh/setlinebuf.c`

- Status: `OK`
- Portable line-buffering setup for stdio streams.
- - `sh_setlinebuf(FILE *stream)`:

### `sources/base-system/bash/lib/sh/shmatch.c`

- Status: `OK`
- Shell-facing POSIX regex match wrapper with optional submatch capture export.
- - Compiled when `HAVE_POSIX_REGEXP`.

### `sources/base-system/bash/lib/sh/shmbchar.c`

- Status: `OK`
- Core multibyte character utility functions used across shell parsing/string modules.
- - Built under `HANDLE_MULTIBYTE`.

### `sources/base-system/bash/lib/sh/shquote.c`

- Status: `OK`
- Provides quoting/dequoting helpers for reusable shell-safe string serialization.
- Key APIs:

### `sources/base-system/bash/lib/sh/shtty.c`

- Status: `OK`
- TTY abstraction layer for terminal mode capture and mode switching (cbreak/noecho/etc.).
- - State management:

### `sources/base-system/bash/lib/sh/snprintf.c`

- Status: `OK`
- Large fallback implementation for `snprintf`/`vsnprintf` and `asprintf`/`vasprintf` when libc support is incomplete.
- - Enabled under `!HAVE_SNPRINTF || !HAVE_ASPRINTF`.

### `sources/base-system/bash/lib/sh/spell.c`

- Status: `OK`
- Path spelling correction heuristics for directory/name typos.
- - `spname(oldname, newname)` walks path components and attempts nearest match.

### `sources/base-system/bash/lib/sh/strcasecmp.c`

- Status: `OK`
- Fallback case-insensitive byte-string comparison (`strcasecmp`/`strncasecmp`).
- - Enabled when `!HAVE_STRCASECMP`.

### `sources/base-system/bash/lib/sh/strcasestr.c`

- Status: `OK`
- Case-insensitive substring search fallback.
- - `strcasestr(const char *s1, const char *s2)`:

### `sources/base-system/bash/lib/sh/strchrnul.c`

- Status: `OK`
- Fallback for GNU `strchrnul`: returns pointer to first matching char or terminal NUL.
- - `strchrnul(const char *s, int c_in)` linear scan.

### `sources/base-system/bash/lib/sh/strdup.c`

- Status: `OK`
- Fallback `strdup` implementation.
- - `strdup(const char *s)` allocates `strlen(s)+1`, `memcpy`s content, returns `NULL` on allocation failure.

### `sources/base-system/bash/lib/sh/strerror.c`

- Status: `OK`
- Fallback conversion from errno value to human-readable message.
- - Built when `!HAVE_STRERROR`.

### `sources/base-system/bash/lib/sh/strftime.c`

- Status: `OK`
- Provides Bash's fallback/extended `strftime()` implementation with POSIX/C99/C11 format handling, locale-aware names, and legacy platform extensions.
- - `strftime(char *s, size_t maxsize, const char *format, const struct tm *timeptr)`

### `sources/base-system/bash/lib/sh/stringlist.c`

- Status: `OK`
- Implements `STRINGLIST` lifecycle and utility routines for shell-managed lists of strings.
- - Constructors/memory: `strlist_create`, `strlist_resize`, `strlist_flush`, `strlist_dispose`

### `sources/base-system/bash/lib/sh/stringvec.c`

- Status: `OK`
- Manages null-terminated `char **` vectors: allocation, copy, search/remove, sort, and conversion to/from shell word lists.
- - Allocation APIs: `strvec_create/mcreate/resize/mresize`

### `sources/base-system/bash/lib/sh/strlcpy.c`

- Status: `OK`
- Portable `strlcpy` implementation for bounded, NUL-terminated string copy.
- - `strlcpy(char *dest, const char *src, size_t size)`

### `sources/base-system/bash/lib/sh/strnlen.c`

- Status: `OK`
- Fallback `strnlen` for platforms without libc support.
- - `strnlen(const char *s, size_t maxlen)`

### `sources/base-system/bash/lib/sh/strpbrk.c`

- Status: `OK`
- Fallback `strpbrk` implementation (find first char from a set).
- - `strpbrk(const char *s, const char *accept)`

### `sources/base-system/bash/lib/sh/strscpy.c`

- Status: `OK`
- Provides bounded copy that reports success/failure via signed return value.
- - `strscpy(char *d, const char *s, size_t len)`

### `sources/base-system/bash/lib/sh/strstr.c`

- Status: `OK`
- Custom high-performance `strstr` fallback from historical GNU sources.
- - `strstr(const char *phaystack, const char *pneedle)`

### `sources/base-system/bash/lib/sh/strtod.c`

- Status: `OK`
- Fallback parser converting decimal text to `double` with exponent support.
- - `strtod(const char *nptr, char **endptr)` under `!HAVE_STRTOD`

### `sources/base-system/bash/lib/sh/strtoimax.c`

- Status: `OK`
- Implements `strtoimax` by dispatching to `strtol` or `strtoll` based on `intmax_t` width.
- - `strtoimax(const char *ptr, char **endptr, int base)`

### `sources/base-system/bash/lib/sh/strtol.c`

- Status: `OK`
- Core fallback implementation for signed/unsigned integer parsing across multiple widths via macro specialization.
- - Main parser: `INT strtol(const char *nptr, char **endptr, int base)` under `!HAVE_STRTOL`

### `sources/base-system/bash/lib/sh/strtoll.c`

- Status: `OK`
- Build-time wrapper that defines `strtoll` by reusing `strtol.c` with `QUAD` mode.
- - `#define QUAD 1`

### `sources/base-system/bash/lib/sh/strtoul.c`

- Status: `OK`
- Build-time wrapper that derives `strtoul` from `strtol.c` unsigned specialization.
- - `#define UNSIGNED 1`

### `sources/base-system/bash/lib/sh/strtoull.c`

- Status: `OK`
- Build-time wrapper producing `strtoull` via `strtol.c` with unsigned+quad specialization.
- - `#define QUAD 1`

### `sources/base-system/bash/lib/sh/strtoumax.c`

- Status: `OK`
- Implements `strtoumax` by selecting `strtoul` or `strtoull` based on `uintmax_t` width.
- - `strtoumax(const char *ptr, char **endptr, int base)`

### `sources/base-system/bash/lib/sh/strtrans.c`

- Status: `OK`
- Translates/untranslates ANSI-C escape sequences and manages `$'...'` style quoting logic used by shell parsing/output.
- - `ansicstr(...)` escape expansion with behavior flags

### `sources/base-system/bash/lib/sh/strvis.c`

- Status: `OK`
- Renders non-printing/unsafe bytes into visible forms (e.g., `^X`, `M-x`) for diagnostics or safe display.
- - `sh_charvis(...)` per-character conversion engine

### `sources/base-system/bash/lib/sh/timers.c`

- Status: `OK`
- Implements shell timer object management, timeout checks, and select/pselect waiting with optional SIGALRM mode.
- - Lifecycle: `shtimer_alloc`, `shtimer_flush`, `shtimer_dispose`, `shtimer_clear`

### `sources/base-system/bash/lib/sh/times.c`

- Status: `OK`
- Fallback implementation of `times(3)` for platforms lacking native support.
- - `times(struct tms *tms)` under `!HAVE_TIMES`

### `sources/base-system/bash/lib/sh/timeval.c`

- Status: `OK`
- Utilities for arithmetic and formatting on `struct timeval` values.
- - Arithmetic: `difftimeval`, `addtimeval`, `multimeval`, `divtimeval`

### `sources/base-system/bash/lib/sh/tmpfile.c`

- Status: `OK`
- Creates temporary names/files/directories for shell internals with portability and basic race-resistance mechanisms.
- - Name/file/dir APIs: `sh_mktmpname`, `sh_mktmpfd`, `sh_mktmpfp`, `sh_mktmpdir`

### `sources/base-system/bash/lib/sh/uconvert.c`

- Status: `OK`
- Parses simple signed decimal strings into integer and fractional-millionth parts.
- - `uconvert(const char *s, long *ip, long *up, char **ep)`

### `sources/base-system/bash/lib/sh/ufuncs.c`

- Status: `OK`
- Implements fractional sleep/alarm utilities (`falarm`, `fsleep`) with multiple platform fallbacks.
- - Alarm: `falarm` using `setitimer` or coarse `alarm` fallback

### `sources/base-system/bash/lib/sh/unicode.c`

- Status: `OK`
- Converts Unicode code points to runtime multibyte representations (UTF-8, UTF-16, locale charset, or C escapes).
- - State/reset: `u32reset`, static `u32init`, `utf8locale`, optional `iconv_t localconv`

### `sources/base-system/bash/lib/sh/utf8.c`

- Status: `OK`
- UTF-8 specific helpers for character length, string length, and simple comparisons/search.
- - `utf8_mblen`, `utf8_mbstrlen`, `utf8_mbsnlen`

### `sources/base-system/bash/lib/sh/vprint.c`

- Status: `OK`
- Legacy emulation for `vfprintf`/`vsprintf` on very old BSD-style libc environments.
- - Enabled only by `USE_VFPRINTF_EMULATION`

### `sources/base-system/bash/lib/sh/wcsdup.c`

- Status: `OK`
- Fallback wide-string duplication routine.
- - `wcsdup(const wchar_t *ws)`

### `sources/base-system/bash/lib/sh/wcsnwidth.c`

- Status: `OK`
- Computes how many wide characters fit in a maximum display column width.
- - `wcsnwidth(const wchar_t *pwcs, size_t n, size_t max)`

### `sources/base-system/bash/lib/sh/wcswidth.c`

- Status: `OK`
- Fallback implementation of `wcswidth` for display width calculation.
- - `wcswidth(const wchar_t *pwcs, size_t n)`

### `sources/base-system/bash/lib/sh/winsize.c`

- Status: `OK`
- Handles terminal window-size retrieval and propagates size changes to shell/readline state.
- - `tcgetwinsize` fallback (if missing)

### `sources/base-system/bash/lib/sh/zcatfd.c`

- Status: `OK`
- Copies all data from one file descriptor to another using shell-safe read/write wrappers.
- - `zcatfd(int fd, int ofd, const char *fn)`

### `sources/base-system/bash/lib/sh/zgetline.c`

- Status: `OK`
- `getline`-like reader for file descriptors with delimiter and buffered/unbuffered modes.
- - `zgetline(int fd, char **lineptr, size_t *n, int delim, int unbuffered_read)`

### `sources/base-system/bash/lib/sh/zmapfd.c`

- Status: `OK`
- Reads entire file descriptor content into a newly allocated string buffer.
- - `zmapfd(int fd, char **ostr, const char *fn)`

- ... 2 more direct files omitted from this compact folder note.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
