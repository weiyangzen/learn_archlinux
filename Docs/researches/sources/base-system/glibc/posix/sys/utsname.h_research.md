# Research: sources/base-system/glibc/posix/sys/utsname.h

Source group: `group-002555-62516ac8b9f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/posix/sys/times.h`
- **Purpose:** POSIX `<sys/times.h>` interface for process CPU accounting (`times()` + `struct tms`).
- **Important symbols/configuration:** `struct tms` fields (`tms_utime`, `tms_stime`, `tms_cutime`, `tms_cstime`); `clock_t times(struct tms *) __THROW`; guarded by `_SYS_TIMES_H`; C++ compatibility via `__BEGIN_DECLS`/`__END_DECLS`.
- **Dependencies:** `<features.h>`, `<bits/types/clock_t.h>`.
- **Integration role:** Public libc header mapping POSIX API to glibc type system; consumed by user programs and other headers needing process timing.
- **Risks/edge points:** Time units documented as `CLK_TCK` ticks, so callers must convert carefully; `times()` returns `(clock_t)-1` on error and can overflow/wrap on narrow `clock_t` platforms.
- **Study notes:** Pair with `sysconf(_SC_CLK_TCK)` and implementation of `times()` in glibc/syscall layer to understand tick source and conversion behavior.

### `sources/base-system/glibc/posix/sys/types.h`
- **Purpose:** Central POSIX/BSD/XOPEN type export header (`pid_t`, `off_t`, `size_t`-adjacent types, filesystem counters, pthread types, legacy aliases).
- **Important symbols/configuration:** Heavy feature-test gating (`__USE_MISC`, `__USE_XOPEN`, `__USE_XOPEN2K8`, `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_POSIX199506`, `__USE_UNIX98`); one-time typedef guards (`__foo_t_defined`); 32/64-bit type switching for `ino_t`, `off_t`, block/fs counters; defines `u_int*_t`, `register_t`, `__BIT_TYPES_DEFINED__`.
- **Dependencies:** `<features.h>`, `<bits/types.h>`, `<bits/types/*>`, `<stddef.h>`, `<bits/stdint-intn.h>`, optional `<endian.h>`, `<sys/select.h>`, `<bits/pthreadtypes.h>`.
- **Integration role:** Foundational ABI/type contract for almost all libc and application code; coordinates namespace exposure and LFS/time/thread portability.
- **Risks/edge points:** Behavior changes significantly with feature macros and compile flags; including order and macro state can alter visible typedef set; large-file mode can silently change ABI-relevant types (`off_t`, `ino_t`).
- **Study notes:** Track how `features.h` sets `__USE_*`; compare with architecture-specific `bits/types*.h` to understand actual underlying widths.

### `sources/base-system/glibc/posix/sys/unistd.h`
- **Purpose:** Compatibility forwarding header for `<sys/unistd.h>`.
- **Important symbols/configuration:** Only `#include <unistd.h>`.
- **Dependencies:** Directly depends on top-level `<unistd.h>`.
- **Integration role:** Preserves historical include path while centralizing declarations in canonical header.
- **Risks/edge points:** Minimal local logic; any behavior differences come from `<unistd.h>` feature-test handling, not this wrapper.
- **Study notes:** Useful as an example of glibc compatibility shims in `posix/sys/*`.

### `sources/base-system/glibc/posix/sys/utsname.h`
- **Purpose:** POSIX system identification API (`struct utsname`, `uname()`).
- **Important symbols/configuration:** Field-length macros `_UTSNAME_*_LENGTH` defaulting to `_UTSNAME_LENGTH`; optional domain field controlled by `_UTSNAME_DOMAIN_LENGTH`; GNU-visible `domainname` vs non-GNU `__domainname`; `SYS_NMLN` under `__USE_MISC`; `int uname(struct utsname *) __THROW`.
- **Dependencies:** `<features.h>`, `<bits/utsname.h>`.
- **Integration role:** Public ABI surface for kernel/system identity exposure through libc.
- **Risks/edge points:** Structure layout varies by feature macros/domain-length config; code depending on `domainname` name is GNU-specific; fixed-size buffers require cautious string handling.
- **Study notes:** Check `bits/utsname.h` per architecture for actual lengths and whether domain field is present.

### `sources/base-system/glibc/posix/sys/wait.h`
- **Purpose:** Process wait/status APIs and macros (`wait`, `waitpid`, `waitid`, `wait3`, `wait4`) plus status decoding macros.
- **Important symbols/configuration:** Exports `pid_t`/`id_t` conditionally; status macros mapped from `__W*`; `WAIT_ANY`, `WAIT_MYPGRP` (`__USE_MISC`); cancellation-point note on core wait calls (no `__THROW`); time64 redirect logic (`__USE_TIME64_REDIRECTS`, `__REDIRECT_NTHNL`, `__wait3_time64`, `__wait4_time64`).
- **Dependencies:** `<features.h>`, `<bits/types.h>`, optional `<signal.h>`, `<bits/types/struct_rusage.h>`, `<bits/waitflags.h>`, `<bits/waitstatus.h>`, `<bits/types/idtype_t.h>`, `<bits/types/siginfo_t.h>`.
- **Integration role:** Core parent/child lifecycle control API, bridging POSIX/XSI/BSD variants and glibc’s ABI-redirection machinery.
- **Risks/edge points:** API surface changes with feature macros; misuse of wait status macros is common; cancellation behavior matters in threaded code; time64 redirects can affect symbol resolution and compatibility assumptions.
- **Study notes:** Study alongside `<bits/waitstatus.h>` for exact bit encodings and alongside NPTL cancellation semantics for wait-family interruption behavior.

