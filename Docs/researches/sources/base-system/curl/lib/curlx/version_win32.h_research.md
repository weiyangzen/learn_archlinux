# Research: sources/base-system/curl/lib/curlx/version_win32.h

Source group: `group-001348-f1ee2c2b143d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/lib/curlx/base64.c`
- Purpose: Implements curl’s internal Base64 decode, standard encode, and URL-safe encode helpers.
- Important symbols/config: `curlx_base64encdec`, `base64url`, `decodetable`, `CURL_MAX_BASE64_INPUT`, `CURLE_BAD_CONTENT_ENCODING`, `CURLE_TOO_LARGE`.
- Dependencies: `curl_setup.h`, `curlx/base64.h`, curl allocators (`curlx_malloc`, `curlx_realloc`, `curlx_free`), `DEBUGASSERT`.
- Integration role: Shared utility used by auth/protocol code needing binary<->ASCII transforms with curl error semantics and owned allocations.
- Risks: Decoder rejects non-`len%4==0` input; invalid `=` placement fails; assumes NUL-terminated input; encoded/decoded output ownership is caller-managed.
- Study notes: `base64_encode()` centralizes both RFC4648 standard (`=` padded) and URL-safe (no padding) variants via table/pad parameters.

### `sources/base-system/curl/lib/curlx/base64.h`
- Purpose: Public interface for curlx Base64 helpers.
- Important symbols/config: `curlx_base64_encode`, `curlx_base64url_encode`, `curlx_base64_decode`, `curlx_base64encdec`, `CURL_MAX_BASE64_INPUT` (`16000000`).
- Dependencies: `curl_setup.h` types (`CURLcode`, `uint8_t`, `size_t`).
- Integration role: Contract boundary for callers to allocate-free encoded/decoded buffers via curl alloc APIs.
- Risks: Misusing `insize`/`outlen` or exceeding max input returns hard errors.
- Study notes: Header documents this as a safety cap to catch accidental huge encodes.

### `sources/base-system/curl/lib/curlx/basename.c`
- Purpose: Fallback `basename` implementation when platform lacks `basename()`.
- Important symbols/config: `#ifndef HAVE_BASENAME`, function `curlx_basename(char *path)`.
- Dependencies: `strrchr`, slash/backslash scanning.
- Integration role: Cross-platform path-tail extraction for internal filename handling.
- Risks: Intentionally simplified; does not implement full POSIX corner cases from quoted spec comments; no NULL guard in implementation.
- Study notes: Supports both `/` and `\`, selecting the rightmost separator.

### `sources/base-system/curl/lib/curlx/basename.h`
- Purpose: Exposes `curlx_basename` abstraction.
- Important symbols/config: If `HAVE_BASENAME`, macro-maps to system `basename`; otherwise declares fallback.
- Dependencies: `curl_setup.h`, optional `<libgen.h>`.
- Integration role: Uniform call site API regardless of libc/platform support.
- Risks: System `basename` semantics vary by platform and may mutate input.
- Study notes: Compile-time indirection hides portability complexity from callers.

### `sources/base-system/curl/lib/curlx/dynbuf.c`
- Purpose: Dynamic string/buffer builder with size caps and NUL-termination guarantees.
- Important symbols/config: `struct dynbuf` lifecycle (`curlx_dyn_init/free/reset/take`), append paths (`curlx_dyn_addn/add/addf/vaddf`), cap handling via `toobig`, `MIN_FIRST_ALLOC`.
- Dependencies: `curlx/dynbuf.h`, `curl_printf.h`, curl allocators, `curlx_dyn_vprintf` (external impl in `mprintf.c`).
- Integration role: Core mutable buffer primitive used across protocol parsing/formatting paths.
- Risks: On append OOM or oversize it frees/reset buffer (data loss by design); requires prior `curlx_dyn_init`; debug-only misuse checks.
- Study notes: Growth strategy is doubling with hard cap clamp; always keeps trailing NUL for text-safe access.

### `sources/base-system/curl/lib/curlx/dynbuf.h`
- Purpose: API and limits for dynbuf utility.
- Important symbols/config: `struct dynbuf`, `MAX_DYNBUF_SIZE`, many domain-specific caps (`DYN_HTTP_REQUEST`, `DYN_TRAILERS`, etc.).
- Dependencies: `curl_setup.h`, varargs, attribute macros (`WARN_UNUSED_RESULT`, `CURL_PRINTF`).
- Integration role: Shared bounded-memory contract to prevent unbounded growth in many subsystems.
- Risks: Wrong cap selection can truncate legitimate data or permit large allocations.
- Study notes: `curlx_dyn_take` transfers ownership and resets struct state.

### `sources/base-system/curl/lib/curlx/fopen.c`
- Purpose: Portable file/seek/open/stat/rename wrappers, with extensive Windows long-path and UTF-8 handling.
- Important symbols/config: `curlx_fseek`, `fix_excessive_path`, `curlx_win32_open/fopen/freopen/stat/rename`, `curlx_CreateFile`.
- Dependencies: Windows APIs (`GetFullPathNameW`, `CreateFile`, `_wfsopen`, `_wstati64`, `MoveFileEx`, `Sleep`), `curlx/multibyte.h`, `curlx/timeval.h`.
- Integration role: Normalizes platform behavior for file I/O, especially long paths (`\\?\`/`\\?\UNC\`) and UTF-8 file names.
- Risks: Complex conversion paths can fail on codepage/Unicode boundaries; rename retries for only ~1s; behavior differs by `_UNICODE` and UWP.
- Study notes: Uses system allocators under `CURL_MEMDEBUG` to avoid allocator recursion in debug tracking.

### `sources/base-system/curl/lib/curlx/fopen.h`
- Purpose: Cross-platform file API abstraction macros and Windows declarations.
- Important symbols/config: `curlx_fopen/freopen/fdopen/fclose`, `curlx_open/stat/rename`, Windows typedef aliases (`curlx_struct_stat`).
- Dependencies: `curl_setup.h`, `curlx/multibyte.h`, `<fcntl.h>` and platform headers.
- Integration role: Centralized include so callers use consistent wrappers and memory-debug redirects.
- Risks: Macro indirection can obscure real function used; platform-specific semantics still differ.
- Study notes: `CURL_MEMDEBUG` remaps I/O entry points to debug wrappers with source location.

### `sources/base-system/curl/lib/curlx/inet_ntop.c`
- Purpose: Fallback implementation of `inet_ntop` for IPv4/IPv6 text formatting.
- Important symbols/config: `inet_ntop4`, `inet_ntop6`, `curlx_inet_ntop`, IPv6 zero-run compression logic, embedded IPv4 formatting.
- Dependencies: system net headers, `curlx/snprintf.h`, `curlx/strcopy.h`, errno/Socket errno constants.
- Integration role: Ensures address-to-text conversion where libc lacks `inet_ntop`.
- Risks: Caller must provide adequate buffer; sets `errno` (`ENOSPC`/`WSAEINVAL`, `SOCKEAFNOSUPPORT`) on failures.
- Study notes: Lowercase hex output, RFC-style `::` compression selecting longest zero span.

### `sources/base-system/curl/lib/curlx/inet_ntop.h`
- Purpose: Wrapper header for native vs fallback `curlx_inet_ntop`.
- Important symbols/config: Macro to system `inet_ntop` when present; Amiga casting special-case; fallback declaration otherwise.
- Dependencies: `curl_setup.h`, platform socket headers.
- Integration role: Uniform API for all curl code paths.
- Risks: Macro form means no symbol for link-time interception when native path is used.
- Study notes: Explicit `curl_socklen_t` cast normalizes size argument type.

### `sources/base-system/curl/lib/curlx/inet_pton.c`
- Purpose: Fallback `inet_pton` parser for IPv4 and IPv6 textual addresses.
- Important symbols/config: `inet_pton4`, `inet_pton6`, `curlx_inet_pton`; hex parsing via `curlx_hexval`.
- Dependencies: system net headers, `curlx/strparse.h` (hex table), errno constants.
- Integration role: Address parsing portability when platform lacks `inet_pton`.
- Risks: Strict parser rejects shorthand/non-standard numeric forms; returns `-1` only for unsupported family, `0` for invalid input.
- Study notes: Handles IPv6 `::` expansion and mixed IPv6-with-IPv4 tail formats.

### `sources/base-system/curl/lib/curlx/inet_pton.h`
- Purpose: Wrapper header for native/fallback `curlx_inet_pton`.
- Important symbols/config: Macro mapping to `inet_pton` where available, Amiga const-cast exception, fallback declaration.
- Dependencies: `curl_setup.h`, net/socket headers.
- Integration role: Consistent parse API across build targets.
- Risks: Macro substitution can hide ABI differences between systems.
- Study notes: Keeps call sites source-compatible regardless of libc support.

### `sources/base-system/curl/lib/curlx/multibyte.c`
- Purpose: Windows UNICODE conversion helpers between UTF-8 and wide char.
- Important symbols/config: `curlx_convert_UTF8_to_wchar`, `curlx_convert_wchar_to_UTF8`.
- Dependencies: Windows `MultiByteToWideChar`/`WideCharToMultiByte`, curl alloc/free.
- Integration role: Used by Win32 file/path wrappers and other UTF-8-facing APIs.
- Risks: Conversion failures return NULL; caller must free allocations.
- Study notes: First calls query required size, then allocate exact buffer.

### `sources/base-system/curl/lib/curlx/multibyte.h`
- Purpose: Conversion abstraction for Win32 Unicode/non-Unicode builds.
- Important symbols/config: `curlx_convert_UTF8_to_tchar`, `curlx_convert_tchar_to_UTF8`, `xcharp_u` union types.
- Dependencies: `curl_setup.h`, `_WIN32`, `UNICODE`.
- Integration role: Reduces preprocessor branching at call sites.
- Risks: In non-UNICODE mode conversion macros become `curlx_strdup`, so encoding is pass-through, not true transcoding.
- Study notes: Design intentionally prioritizes build portability over strict encoding guarantees in non-Unicode builds.

### `sources/base-system/curl/lib/curlx/nonblock.c`
- Purpose: Portable socket blocking/non-blocking mode setter.
- Important symbols/config: `curlx_nonblock`, compile-time method selection (`fcntl`, `ioctl`, `ioctlsocket`, `setsockopt`).
- Dependencies: `curl_setup.h`, ioctl/fcntl/socket platform APIs.
- Integration role: Shared lower-level primitive for connection/event-loop behavior.
- Risks: Behavior depends on feature macros; no runtime fallback if compiled path is wrong; compile fails if no method available.
- Study notes: Includes optimization to skip redundant `fcntl(F_SETFL)` when state already matches.

### `sources/base-system/curl/lib/curlx/nonblock.h`
- Purpose: Declares `curlx_nonblock`.
- Important symbols/config: Function takes `curl_socket_t` and boolean-like `int`.
- Dependencies: `curl_setup.h` types.
- Integration role: Tiny interface surface for transport code.
- Risks: Caller must pass valid socket descriptor.
- Study notes: No extra abstraction; portability handled in `.c`.

### `sources/base-system/curl/lib/curlx/snprintf.c`
- Purpose: Windows-only safe-ish `snprintf` wrapper used in test-server/no-libcurl builds.
- Important symbols/config: `curlx_win32_snprintf`, always forces `buf[maxlen-1]=0`.
- Dependencies: `stdarg.h`, `vsnprintf`, `CURL_HAVE_DIAG` pragmas.
- Integration role: Normalizes formatting behavior and NUL termination on Windows.
- Risks: Return value intentionally ignored, so truncation visibility is lost.
- Study notes: Kept deliberately minimal; higher layers choose `SNPRINTF` macro source.

### `sources/base-system/curl/lib/curlx/snprintf.h`
- Purpose: Defines `SNPRINTF` abstraction.
- Important symbols/config: `SNPRINTF` maps to `curlx_win32_snprintf`/`snprintf` in `WITHOUT_LIBCURL`, else `curl_msnprintf`.
- Dependencies: `curl_setup.h`, optional `<curl/mprintf.h>`.
- Integration role: Single formatting macro used by portability code.
- Risks: Behavior differs between tool/test and libcurl builds.
- Study notes: This split avoids depending on libcurl mprintf in standalone components.

### `sources/base-system/curl/lib/curlx/strcopy.c`
- Purpose: Bounded copy helper replacing unsafe `strcpy`.
- Important symbols/config: `curlx_strcopy(dest,dsize,src,slen)`; copy only when `slen < dsize`.
- Dependencies: `curl_setup.h`, `memcpy`, `DEBUGASSERT`.
- Integration role: Safe message copying in error/network formatting helpers.
- Risks: Requires caller-provided `slen` correctness; no partial copy semantics.
- Study notes: On insufficient space, writes empty string if buffer exists.

### `sources/base-system/curl/lib/curlx/strcopy.h`
- Purpose: Declaration for bounded copy helper.
- Important symbols/config: `curlx_strcopy` signature with explicit source length.
- Dependencies: Standard types via includes upstream.
- Integration role: Shared safe copy primitive.
- Risks: Miscomputed length can suppress copies unexpectedly.
- Study notes: API encourages precomputed lengths to avoid repeated `strlen`.

### `sources/base-system/curl/lib/curlx/strdup.c`
- Purpose: Memory duplication utilities plus secure-zero free helpers.
- Important symbols/config: `curlx_memdup`, `curlx_memdup0`, Windows `curlx_wcsdup`, `curlx_freezero`, `curlx_freezeroz`, optional `curlx_memzero`.
- Dependencies: `curl_setup.h`, allocators, `memcpy`, `strlen`.
- Integration role: Common allocation helpers for binary/text duplication and sensitive-buffer cleanup.
- Risks: Caller owns lifetime; `curlx_memdup` requires valid source/length; zeroing path depends on `USE_CURLX_MEMZERO`.
- Study notes: Uses volatile function pointer to `memset` to reduce optimizer removal risk in wipe function.

### `sources/base-system/curl/lib/curlx/strdup.h`
- Purpose: Declares duplication helpers.
- Important symbols/config: `curlx_wcsdup` (Windows), `curlx_memdup`, `curlx_memdup0`.
- Dependencies: `curl_setup.h`.
- Integration role: Shared header for allocation utility consumers.
- Risks: Does not expose ownership semantics explicitly beyond convention.
- Study notes: Narrow API; zeroing helpers are defined in `.c` but not declared here.

### `sources/base-system/curl/lib/curlx/strerr.c`
- Purpose: Thread-safe, cross-platform strerror wrapper with Windows multi-domain fallback.
- Important symbols/config: `curlx_strerror`, Windows helper `get_winsock_error`, POSIX/glibc `strerror_r` branches, `SNPRINTF` unknown-error fallback.
- Dependencies: `curlx/winapi.h`, `curlx/snprintf.h`, `curlx/strcopy.h`, `errno`, Win32 last-error APIs.
- Integration role: Standardizes human-readable error text generation without clobbering global error state.
- Risks: Error-domain overlap on Windows can still be ambiguous; output depends on `CURLVERBOSE`.
- Study notes: Preserves and restores both `errno` and `GetLastError`, and trims trailing CR/LF.

### `sources/base-system/curl/lib/curlx/strerr.h`
- Purpose: Declares `curlx_strerror`.
- Important symbols/config: `const char *curlx_strerror(int err, char *buf, size_t buflen)`.
- Dependencies: shared curl types.
- Integration role: Common error-string API for internal diagnostics.
- Risks: Caller must provide nonzero buffer length.
- Study notes: Returned pointer is caller buffer, not static storage.

### `sources/base-system/curl/lib/curlx/strparse.c`
- Purpose: Small parsing toolkit for token/number extraction from protocol text.
- Important symbols/config: `Curl_str`, status codes (`STRE_*`), token readers (`curlx_str_word/until/untilnl/quotedword`), numeric parsers (`curlx_str_number/hex/octal`), helpers (`curlx_str_trimblanks`, `curlx_str_passblanks`), `curlx_hexasciitable`.
- Dependencies: `curlx/strparse.h`, char classification macros (`ISDIGIT`, `ISXDIGIT`, `ISNEWLINE`, `ISBLANK`), optionally `curl_strnequal`.
- Integration role: Shared parser primitives across text protocol/state-machine code.
- Risks: Many functions assume valid pointers and rely on `DEBUGASSERT`; numeric parsing is unsigned-only, strict format, and max-bounded.
- Study notes: `str_num_base` has careful overflow detection, including low-`max` special-case logic.

### `sources/base-system/curl/lib/curlx/strparse.h`
- Purpose: Public API/types/constants for `strparse` helpers.
- Important symbols/config: `struct Curl_str`, `STRE_*` error constants, `curlx_hexval` macro.
- Dependencies: `curl_setup.h`.
- Integration role: Provides lightweight, allocation-free parsing contract used throughout curl internals.
- Risks: Macros expose raw fields (`curlx_str`, `curlx_strlen`) and require careful lifetime handling.
- Study notes: `curlx_hexval` assumes caller has already validated hex character.

### `sources/base-system/curl/lib/curlx/timediff.c`
- Purpose: Convert between millisecond diffs and `timeval`.
- Important symbols/config: `curlx_mstotv`, `curlx_tvtoms`, overflow clamps per platform type (`time_t`, `long`, `int`).
- Dependencies: `curlx/timediff.h`.
- Integration role: Shared timeout conversion for `select`/wait logic.
- Risks: Negative ms returns NULL (treated as “no timeout”); precision truncates to milliseconds.
- Study notes: Carefully guards assignments where `timediff_t` may exceed target field width.

### `sources/base-system/curl/lib/curlx/timediff.h`
- Purpose: Defines `timediff_t` and conversion function declarations.
- Important symbols/config: `typedef curl_off_t timediff_t`, `TIMEDIFF_T_MAX/MIN`, `FMT_TIMEDIFF_T`.
- Dependencies: `curl_setup.h`.
- Integration role: Unifies time-difference arithmetic width across platforms.
- Risks: Callers must treat `timediff_t` as potentially wider than native `time_t`.
- Study notes: Explicitly chosen to preserve microsecond math on 32-bit `time_t` systems.

### `sources/base-system/curl/lib/curlx/timeval.c`
- Purpose: Time source and time-difference utilities with platform-specific monotonic strategies plus `gmtime` portability.
- Important symbols/config: `curlx_now/curlx_pnow`, Windows `curlx_now_init` + `Curl_freq`, diffs (`curlx_timediff_ms/us`, ceil variant), `curlx_gmtime`.
- Dependencies: `curlx/timeval.h`, platform clocks (`QueryPerformanceCounter`, `clock_gettime`, `mach_absolute_time`, `gettimeofday`, `time`).
- Integration role: Core timing substrate for retries/timeouts/latency measurements.
- Risks: Runtime fallback from monotonic to wall-clock can affect monotonic assumptions; Windows requires init before use in some tool/test contexts.
- Study notes: Diff functions saturate on overflow to `TIMEDIFF_T_MAX/MIN` rather than wrapping.

### `sources/base-system/curl/lib/curlx/timeval.h`
- Purpose: Declares `curltime` struct and timing APIs.
- Important symbols/config: `struct curltime { time_t tv_sec; int tv_usec; }`, diff function families, `curlx_gmtime`.
- Dependencies: `curl_setup.h`, `curlx/timediff.h`.
- Integration role: Stable internal interface for time capture and delta computation.
- Risks: Caller must provide newer/older in correct order to avoid negative deltas.
- Study notes: Header explicitly documents ordering expectation for diff calls.

### `sources/base-system/curl/lib/curlx/version_win32.c`
- Purpose: Windows version verification helper with robust handling of manifest-affected APIs.
- Important symbols/config: `curlx_verify_windows_init`, `curlx_verify_windows_version`, dynamic `RtlVerifyVersionInfo` loading, `VersionCondition`, `PlatformIdentifier`.
- Dependencies: Win32 version APIs (`VerifyVersionInfoW`, `VerSetConditionMask`, `GetProcAddress`).
- Integration role: Enables conditional behavior based on OS version/features in Win32 code.
- Risks: UWP path is heuristic (`_WIN32_WINNT` assumption); build-number compare logic is separate and nuanced.
- Study notes: Prefers `RtlVerifyVersionInfo` to avoid manifest-dependent misreporting from standard version APIs.

### `sources/base-system/curl/lib/curlx/version_win32.h`
- Purpose: Declares Win32 version-check enums and functions.
- Important symbols/config: `VersionCondition`, `PlatformIdentifier`, `curlx_verify_windows_init`, `curlx_verify_windows_version`.
- Dependencies: `curl_setup.h`, `_WIN32`.
- Integration role: Public contract for Windows capability gating.
- Risks: Non-Windows builds exclude API entirely behind preprocessor.
- Study notes: UWP macro maps init call to no-op.

### `sources/base-system/curl/lib/curlx/wait.c`
- Purpose: Millisecond sleep/wait helper used when no fd set is available.
- Important symbols/config: `curlx_wait_ms`, branches for `MSDOS delay`, Win32 `Sleep`, POSIX `select(0,...)`.
- Dependencies: `curl_setup.h`, select headers, `curlx/timediff.h`.
- Integration role: Utility for timeout backoff and idle waits in socket-check/poll paths.
- Risks: Negative timeout treated as error (`SOCKEINVAL`); waits are OS-resolution dependent; no infinite wait support.
- Study notes: EINTR from select is normalized to success-like `0` (non-fatal interruption).

### `sources/base-system/curl/lib/curlx/wait.h`
- Purpose: Declares `curlx_wait_ms`.
- Important symbols/config: `int curlx_wait_ms(timediff_t timeout_ms)`.
- Dependencies: `curl_setup.h`.
- Integration role: Lightweight API used by higher-level waiting code.
- Risks: Return contract (`-1`/`0`) is minimal, no rich status.
- Study notes: Designed for delay semantics more than multiplexing semantics.

### `sources/base-system/curl/lib/curlx/warnless.c`
- Purpose: Safe-ish numeric conversion helpers to reduce compiler warnings and centralize bounds assumptions.
- Important symbols/config: Many converters (`curlx_uztosi`, `curlx_sotouz_fits`, `curlx_uztoso`, etc.), mask constants, debug assertions.
- Dependencies: `curl_setup.h`, type width macros (`SIZEOF_*`, limits).
- Integration role: Canonical cast helpers across codebase for portability and static-analysis friendliness.
- Risks: Many functions rely on `DEBUGASSERT` rather than runtime checks in release builds; misuse can truncate silently.
- Study notes: Some helpers provide boolean success (`*_fits`/`*_sztouz`), others saturate (`curlx_uztoso`) or clamp (`curlx_sotouz_range`).

### `sources/base-system/curl/lib/curlx/warnless.h`
- Purpose: Declarations for conversion helpers and function-cast macro.
- Important symbols/config: `CURLX_FUNCTION_CAST`, full converter API surface.
- Dependencies: shared curl types/macros.
- Integration role: Makes narrowing/widening patterns explicit and reusable.
- Risks: `CURLX_FUNCTION_CAST` is inherently non-portable style and should be used sparingly.
- Study notes: Header documents semantic differences (clamp/saturate/fail-return) for several converters.

### `sources/base-system/curl/lib/curlx/winapi.c`
- Purpose: Windows-API-specific error text helpers.
- Important symbols/config: `curlx_get_winapi_error`, `curlx_winapi_strerror`, `WINAPI_ERROR_LEN` usage from header context.
- Dependencies: Win32 `FormatMessageA`, `GetLastError`/`SetLastError`, `curlx/snprintf.h`, `curlx/strcopy.h`.
- Integration role: Used by `curlx_strerror` fallback chain and direct WinAPI error reporting.
- Risks: `FormatMessageA` returns local-codepage text, not UTF-8; verbose/non-verbose builds differ in detail.
- Study notes: Preserves both `errno` and Windows last-error state to avoid side effects.

### `sources/base-system/curl/lib/curlx/winapi.h`
- Purpose: Win32 error-helper declarations.
- Important symbols/config: `WINAPI_ERROR_LEN`, `curlx_get_winapi_error`, `curlx_winapi_strerror`.
- Dependencies: `_WIN32`, Win32 types (`DWORD`).
- Integration role: Interface boundary for Windows-specific diagnostics.
- Risks: Not available on non-Windows targets.
- Study notes: Complements `strerr` by providing explicit WinAPI-domain lookup API.

