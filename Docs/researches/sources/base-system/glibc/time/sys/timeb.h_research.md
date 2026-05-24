# Research: sources/base-system/glibc/time/sys/timeb.h

Source group: `group-003273-a33df7e2d80c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/time/sys/time.h`

**Purpose**
Defines classic Unix/POSIX time interfaces around `timeval` (microsecond resolution), interval timers, and file timestamp update APIs, with GNU/glibc feature gating and Y2038/time64 redirection support.

**Important symbols and configuration**
- Types/includes:
  - pulls `__suseconds_t` into public `suseconds_t`
  - uses `struct timeval` (`bits/types/struct_timeval.h`)
  - includes `sys/select.h` (shared timeval/select ecosystem)
- Feature-gated macros:
  - `TIMEVAL_TO_TIMESPEC`, `TIMESPEC_TO_TIMEVAL` under `__USE_GNU`
  - timeval arithmetic/comparison helpers (`timeradd`, `timersub`, `timercmp`, etc.) under `__USE_MISC`
- Obsolete compatibility:
  - `struct timezone` under `__USE_MISC` (explicitly marked obsolete)
- Time64 selection:
  - many APIs are either declared normally or redirected/aliased to `__*64` variants when `__USE_TIME64_REDIRECTS` is enabled (`gettimeofday`, `settimeofday`, `adjtime`, `getitimer`, `setitimer`, `utimes`, `lutimes`, `futimes`, `futimesat`)
- Interval timer API:
  - `enum __itimer_which` (`ITIMER_REAL`, `ITIMER_VIRTUAL`, `ITIMER_PROF`)
  - `struct itimerval`
  - `__itimer_which_t` is enum in GNU C mode, `int` otherwise (C++ compatibility reason noted in file)

**Dependencies**
- Internal glibc feature/type plumbing: `features.h`, `bits/types*.h`
- ABI redirect machinery: `__REDIRECT_NTH`, macro alias fallback paths
- C/C++ linkage wrappers: `__BEGIN_DECLS` / `__END_DECLS`

**Integration role**
Acts as the public compatibility and ABI-stable entry point for legacy time-of-day/timer/file-time syscalls, while allowing glibc to switch underlying ABI to 64-bit time transparently.

**Risks / gotchas**
- Multiple interfaces are marked obsolete or semi-obsolete (`gettimeofday` with non-null `tz`, `struct timezone`, `settimeofday` timezone usage, `utimes` family in modern codebases).
- `timercmp` warning: not valid for `>=`/`<=` as documented.
- Macro helpers evaluate arguments directly; unsafe expressions with side effects can misbehave.
- Privileged operations (`settimeofday`, `adjtime`) may fail for non-root/capability-limited contexts.

**Study notes**
- Good file to study glibc’s public-header strategy: feature test macros + time64 redirects + compatibility shims.
- Compare with `clock_gettime`/`utimensat` pathways to see modern replacement trajectory.

---

### `sources/base-system/glibc/time/sys/timeb.h`

**Purpose**
Provides legacy `ftime` interface declaration via `struct timeb`, mainly for backward compatibility.

**Important symbols and configuration**
- Includes `bits/types/struct_timeb.h` for `struct timeb`.
- Declares:
  - `int ftime(struct timeb *__timebuf)`
  - marked `__nonnull((1))`
  - explicitly deprecated with message: use `gettimeofday` or `clock_gettime` instead.

**Dependencies**
- `features.h` and glibc decl wrappers (`__BEGIN_DECLS` / `__END_DECLS`)
- Internal `struct_timeb` type definition header

**Integration role**
A thin legacy shim header: keeps old ABI/API available while steering callers to newer time APIs.

**Risks / gotchas**
- Deprecated API; modern builds may surface warnings/failures under strict warning policies.
- `ftime` precision/semantics are legacy and less suitable than modern clock APIs.

**Study notes**
- Treat as compatibility surface only; not a target for new code.
- Useful example of glibc deprecation messaging directly in declarations.

