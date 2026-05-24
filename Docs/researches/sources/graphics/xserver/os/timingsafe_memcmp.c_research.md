# Research: sources/graphics/xserver/os/timingsafe_memcmp.c

Source group: `group-022514-8051b9df1baf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/os/oscolor.c`
- **Purpose:** Built-in color-name resolver for X server (`OsLookupColor`), mapping textual names to RGB.
- **Important symbols/config:** `BuiltinColor` struct and very large static `BuiltinColors[]` table; `OsLookupColor()` binary-searches this table and returns 16-bit channel values by scaling 8-bit (`* 0x101`).
- **Dependencies:** `os/osdep.h` for declaration, `dix.h`/`os.h` for core types/macros, libc string functions (`strlen`, `strncasecmp`).
- **Integration role:** Fallback/portable color-name lookup used when parsing named colors from client requests.
- **Risks:** Binary search requires `BuiltinColors` to stay lexicographically sorted in the same comparison semantics (`strncasecmp` + length handling). Any unsorted insertion silently breaks lookups.
- **Study notes:** Includes many alias names (`gray/grey`, CamelCase variants, CSS-like names like `rebecca purple`) to preserve compatibility.

## `sources/graphics/xserver/os/osdep.h`
- **Purpose:** Central OS-layer header for server internals (I/O comm records, auth hooks, polling, signal/thread helpers, utility macros).
- **Important symbols/config:** `OsCommRec`, auth callback typedefs (`AuthCheckFunc`, etc.), `ETEST(err)` portability macro, `server_poll` extern, `OsLookupColor` prototype, `Xpopcountl` fallback + `Ones`.
- **Dependencies:** X11 base headers, optional XDMCP/XDMAUTH headers, platform guards (`WIN32`, `HASXDMAUTH`, `XDMCP`).
- **Integration role:** Shared contract between `os/` modules and higher layers (`dix`, auth, transport, scheduler).
- **Risks:** Heavy compile-time branching; API surface must stay stable for modules and platform builds.

## `sources/graphics/xserver/os/osinit.c`
- **Purpose:** One-time OS/runtime initialization and cleanup for the server process.
- **Important symbols/config:** `OsInit()`, `OsCleanup()`, `OsSigHandler`, `OsRegisterSigWrapper`; global resource-limit knobs (`limitDataSpace`, `limitStackSpace`, `limitNoFile`).
- **Dependencies:** signal APIs, optional backtrace/dlopen hooks, `ospoll_create`, `LockServer`, timer/log/scheduler init.
- **Integration role:** Early bootstrap path: installs fatal-signal handlers, initializes poll backend, applies rlimits, lockfile setup, and scheduler/logging setup each generation.
- **Risks:** Signal-handler path must remain async-signal-safe; initialization ordering is critical (`server_poll` must exist before event loop use).

## `sources/graphics/xserver/os/ospoll.c`
- **Purpose:** Cross-platform event demultiplexer abstraction (`ospoll`) with backends for pollset/port/epoll/poll.
- **Important symbols/config:** `struct ospoll`, `struct ospollfd`, `ospoll_add/remove/listen/mute/wait/reset_events/data`, backend selection via compile flags (`HAVE_*`, `EPOLL`, `PORT`, `POLLSET`, fallback `POLL`).
- **Dependencies:** `os/xserver_poll.h`, backend syscalls (`epoll_ctl`, `port_associate`, `pollset_ctl`, `xserver_poll`), list helpers for deferred free.
- **Integration role:** Underpins server fd notification flow (`SetNotifyFd`/main loop) with edge/level trigger support.
- **Risks:** Reentrancy during callbacks can mutate fd arrays; code handles this (`changed` flag in poll backend, deleted list in epoll/port) but this area is subtle and regression-prone.
- **Study notes:** Keeps fd arrays sorted and uses binary search for fast lookup and deterministic behavior.

## `sources/graphics/xserver/os/ospoll.h`
- **Purpose:** Public interface for `ospoll`.
- **Important symbols/config:** `enum ospoll_trigger { edge, level }`, API for lifecycle/event mask/wait/reset/data retrieval.
- **Dependencies:** Relies on `Bool` and X event flags (`X_NOTIFY_*`) from broader server headers.
- **Integration role:** Stable abstraction boundary so higher code need not know kernel polling primitive.
- **Risks:** Caller must respect edge-trigger contract (`ospoll_reset_events` after draining fd).

## `sources/graphics/xserver/os/reallocarray.c`
- **Purpose:** Overflow-safe `reallocarray` implementation when libc lacks one.
- **Important symbols/config:** `MUL_NO_OVERFLOW` threshold and explicit `SIZE_MAX / nmemb < size` check.
- **Dependencies:** stdlib/errno/stdint and `os.h`.
- **Integration role:** Used by dynamic-array growth paths (notably `ospoll`, tokenization) to prevent integer-overflow allocations.
- **Risks:** Correctly sets `errno=ENOMEM`; callers still must handle `NULL`.

## `sources/graphics/xserver/os/strcasecmp.c`
- **Purpose:** Compatibility implementations for case-insensitive string compare functions.
- **Important symbols/config:** `xstrcasecmp`, `xstrncasecmp`, enabled only if `HAVE_STRCASECMP` / `HAVE_STRNCASECMP` are absent.
- **Dependencies:** `ctype.h`, `dix.h` (`u_char`).
- **Integration role:** Portability fallback for systems lacking these libc calls.
- **Risks:** `tolower` semantics depend on unsigned conversion; code uses `u_char*` to avoid signed-char UB in common cases.

## `sources/graphics/xserver/os/strcasestr.c`
- **Purpose:** Compatibility `xstrcasestr` implementation.
- **Important symbols/config:** Simple first-character scan + `strncasecmp` verification; compiled when `HAVE_STRCASESTR` is missing.
- **Dependencies:** `ctype.h`, `string.h`, `os.h`.
- **Integration role:** Case-insensitive substring search utility used in option/config parsing paths.
- **Risks:** Locale-sensitive `tolower` behavior may differ by environment.

## `sources/graphics/xserver/os/strlcat.c`
- **Purpose:** BSD `strlcat` implementation for safe bounded concatenation.
- **Important symbols/config:** Returns attempted total length (`dlen + strlen(src)`), enabling truncation detection.
- **Dependencies:** `string.h`, `os.h`.
- **Integration role:** Safer string assembly in portability-sensitive code.
- **Risks:** Always NUL-terminates only if destination has room (`siz > strlen(dst)`), matching BSD semantics.

## `sources/graphics/xserver/os/strlcpy.c`
- **Purpose:** BSD `strlcpy` fallback when missing in libc.
- **Important symbols/config:** Returns source length; truncation iff return `>= siz`.
- **Dependencies:** `string.h`, `os.h`.
- **Integration role:** Common safer copy primitive for config/path handling.
- **Risks:** Caller must still check return value for truncation.

## `sources/graphics/xserver/os/strndup.c`
- **Purpose:** Local `strndup` implementation.
- **Important symbols/config:** Bounded length scan, `malloc(len+1)`, explicit NUL termination.
- **Dependencies:** stdlib/string headers + `os.h`.
- **Integration role:** Portable bounded duplication helper.
- **Risks:** No compile guard shown here; build system must avoid duplicate symbol with libc-provided `strndup`.

## `sources/graphics/xserver/os/timingsafe_memcmp.c`
- **Purpose:** Constant-time-ish lexicographic compare for secret material.
- **Important symbols/config:** `timingsafe_memcmp` accumulates first-difference sign without early exit.
- **Dependencies:** `limits.h`, `string.h`, `Xfuncproto`, `os.h`.
- **Integration role:** Security-sensitive auth/cookie comparisons.
- **Risks:** Designed to reduce timing leakage, but compiler optimizations/platform behavior still matter; audit flags/toolchain settings are relevant.

## `sources/graphics/xserver/os/utils.c`
- **Purpose:** Large OS utility hub: server lockfile logic, signal helpers, time functions, command-line parsing, privilege checks, safe alloc wrappers, subprocess wrappers, scheduler signal/timer plumbing, misc formatting utilities.
- **Important symbols/config:** `LockServer/UnlockServer`, `ProcessCommandLine`, `UseMsg`, `CheckUserParameters`, `PrivsElevated`, `System/Popen/Pclose`, `GetTimeInMillis/Micros`, `XNF*` alloc APIs, `SmartSchedule*`, `OsBlockSignals/OsReleaseSignals`.
- **Dependencies:** Many core subsystems (`input`, `extension`, `xkb`, `picture`, `Xtrans`, auth, timers) and broad platform headers.
- **Integration role:** Core glue between CLI/runtime environment and the rest of X server behavior.
- **Risks:** Very high blast radius; combines security-sensitive paths (setuid/env sanitization, lockfiles), signal handling, and startup parsing. Regressions here can break startup or weaken hardening.
- **Study notes:** `ProcessCommandLine` is effectively policy control-plane; many globals toggled here determine extension/network/scheduler behavior.

## `sources/graphics/xserver/os/xdmauth.c`
- **Purpose:** Implements XDM auth protocols (`XDM-AUTHENTICATION-1`, `XDM-AUTHORIZATION-1`) when `HASXDMAUTH` is enabled.
- **Important symbols/config:** `XdmAuthenticationInit`, cookie add/check/remove/reset functions, replay/time-window checks (`TwentyMinutes`/`TwentyFiveMinutes`), per-client nonce/time tracking.
- **Dependencies:** `Xdmcp` crypto helpers (`XdmcpWrap/Unwrap`, key compare/generate), transport peer-address lookup, auth registry APIs.
- **Integration role:** Authentication backend used by XDMCP/session setup and client auth verification.
- **Risks:** Legacy crypto/auth scheme; strict length/address/time checks mitigate replay but protocol is old and security assumptions are dated.

## `sources/graphics/xserver/os/xdmcp.c`
- **Purpose:** XDMCP client-side state machine and wire protocol handling for display manager discovery/session management.
- **Important symbols/config:** State transitions (`XDM_*`), socket/timer callbacks (`XdmcpSocketNotify`, `XdmcpTimerNotify`), CLI options (`-query/-broadcast/-indirect/-multicast/-from/-once/-cookie`), auth registration/selection.
- **Dependencies:** Xdmcp serialization helpers, `osdep` auth hooks, `Xtrans` networking, timers, dispatch exception flags.
- **Integration role:** Enables network-managed X login/session lifecycle; drives query/request/manage/keepalive message flow.
- **Risks:** Complex asynchronous state machine with retransmission/backoff and dual-stack networking; easy to introduce state bugs or timeout regressions.

## `sources/graphics/xserver/os/xprintf.c`
- **Purpose:** Portable formatted-string allocation and bounded snprintf helpers (`Xasprintf`, `Xvasprintf`, `XNF*`, `Xscnprintf`).
- **Important symbols/config:** Fallback path when `vasprintf` missing (size probe via `vsnprintf(NULL,0,...)`), fatal-on-OOM variants.
- **Dependencies:** stdarg/stdio/errno/string, `os.h`.
- **Integration role:** Shared formatting helpers across server code with consistent OOM behavior.
- **Risks:** Fallback assumes C99 `vsnprintf` semantics; if not honored, sizing bugs are possible on nonconforming libc.

## `sources/graphics/xserver/os/xserver_poll.c`
- **Purpose:** `select()`-based emulation of `poll()` for platforms lacking native `poll`.
- **Important symbols/config:** `xserver_poll`, mapping helpers (`map_poll_spec`, `map_timeout`, `map_select_results`), `pollfd` semantics translation.
- **Dependencies:** `select`/fd_set APIs and local `xserver_poll.h`.
- **Integration role:** Backend for `ospoll` fallback mode.
- **Risks:** `select()` fd-set limits (`FD_SETSIZE`) and O(n) scanning; functional fallback but less scalable.

## `sources/graphics/xserver/os/xserver_poll.h`
- **Purpose:** Poll abstraction header.
- **Important symbols/config:** Uses native `<poll.h>` when present; otherwise defines `pollfd`/constants and `xserver_poll` prototype.
- **Dependencies:** Requires `dix-config.h` include order.
- **Integration role:** Compile-time portability bridge consumed by `ospoll.c`.
- **Risks:** Build-order requirement (`#error` if missing `dix-config.h`) can break ad-hoc includes.

## `sources/graphics/xserver/os/xsha1.c`
- **Purpose:** Unified SHA-1 wrapper (`x_sha1_init/update/final`) across many crypto providers.
- **Important symbols/config:** Backend selected by compile-time macros (`HAVE_SHA1_IN_*`), including libmd/libc/CommonCrypto/CryptoAPI/nettle/libgcrypt/libsha1/OpenSSL(EVP or legacy SHA_CTX).
- **Dependencies:** Provider-specific crypto headers/libs and `os/xsha1.h`.
- **Integration role:** Gives higher layers a stable hash API independent of platform crypto stack.
- **Risks:** SHA-1 is cryptographically weak for collision resistance; acceptable only where protocol compatibility requires it. Backend-specific error handling differs slightly (e.g., OpenSSL update failure frees context).

## `sources/graphics/xserver/os/xsha1.h`
- **Purpose:** Public API for SHA-1 wrapper.
- **Important symbols/config:** `x_sha1_init`, `x_sha1_update`, `x_sha1_final`.
- **Dependencies:** None beyond C types.
- **Integration role:** Header contract used by authentication/session code needing SHA-1.
- **Risks:** Interface uses `void *` and mutable `void *data`; type safety is minimal by design.

## `sources/graphics/xserver/os/xstrans.c`
- **Purpose:** Compiles in Xtrans transport implementation with server-specific preprocessor mode.
- **Important symbols/config:** Defines `TRANS_REOPEN`, `TRANS_SERVER`, `XSERV_t` then includes `<X11/Xtrans/transport.c>`.
- **Dependencies:** Xtrans source inclusion model; `ErrorF` availability.
- **Integration role:** Pulls transport layer into server build with correct behavior flags.
- **Risks:** Inclusion-based compilation is macro-sensitive; mismatched defines can alter transport behavior unexpectedly.

