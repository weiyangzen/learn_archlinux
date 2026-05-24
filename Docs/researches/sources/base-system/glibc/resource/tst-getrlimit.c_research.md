# Research: sources/base-system/glibc/resource/tst-getrlimit.c

Source group: `group-002568-62ec2435ce82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/resource/Makefile`
- **Purpose:** Declares the `resource` subdir build inputs for glibc resource-limit/priority APIs and tests.
- **Important symbols/configuration:** `headers`, `routines`, `tests`; includes `../Makeconfig` and `../Rules`.
- **Dependencies:** glibc build system conventions (`subdir`, `routines`, test harness wiring).
- **Integration role:** Controls which source files become libc objects and which tests run in this module.
- **Risks:** If routine/test lists drift from actual files, symbols may be missing or untested.
- **Study notes:** `routines` includes legacy APIs (`vlimit`, `vtimes`, `ulimit`) and 64-bit wrappers.

### `sources/base-system/glibc/resource/Versions`
- **Purpose:** Symbol version script for exported resource-related libc ABI.
- **Important symbols/configuration:** `GLIBC_2.0` exports core APIs; `GLIBC_2.1` adds `getrlimit64/setrlimit64`; `GLIBC_PRIVATE` exposes `__getrlimit` internally.
- **Dependencies:** glibc linker/versioning machinery.
- **Integration role:** Preserves ABI compatibility and controls external vs internal symbol visibility.
- **Risks:** Wrong version tagging breaks runtime compatibility for old binaries.
- **Study notes:** Public `getrlimit64/setrlimit64` are versioned newer than classic `getrlimit/setrlimit`.

### `sources/base-system/glibc/resource/bug-ulimit1.c`
- **Purpose:** Regression test for `ulimit` set/get file-size limit behavior.
- **Important symbols/configuration:** Uses `UL_SETFSIZE`, `UL_GETFSIZE`; expects returned value `10000`.
- **Dependencies:** `<ulimit.h>`, stdio, working `ulimit` implementation.
- **Integration role:** Verifies legacy API semantics in glibc test suite.
- **Risks:** On stub-only targets (`ENOSYS`) this test would fail if not conditionally handled elsewhere.
- **Study notes:** Confirms both setter return value and subsequent getter consistency.

### `sources/base-system/glibc/resource/getpriority.c`
- **Purpose:** Generic stub for `getpriority`.
- **Important symbols/configuration:** `__getpriority`, `weak_alias(..., getpriority)`, `libc_hidden_def`, `stub_warning`.
- **Dependencies:** `<sys/resource.h>`, errno machinery.
- **Integration role:** Fallback implementation when platform/sysdeps do not supply real syscall binding.
- **Risks:** Always returns `-1` with `ENOSYS`; callers must not assume availability.
- **Study notes:** `which/who` contract documented, but not implemented here.

### `sources/base-system/glibc/resource/getrlimit.c`
- **Purpose:** Generic stub for `getrlimit`.
- **Important symbols/configuration:** `__getrlimit` hidden/internal + weak public alias `getrlimit`; `stub_warning`.
- **Dependencies:** `<sys/resource.h>`, `<sys/types.h>`, errno.
- **Integration role:** Baseline symbol provider overridden by sysdeps on supported platforms.
- **Risks:** Returns `ENOSYS`; downstream wrappers depending on it also fail.
- **Study notes:** Private symbol is also referenced in `Versions` as `GLIBC_PRIVATE`.

### `sources/base-system/glibc/resource/getrlimit64.c`
- **Purpose:** 64-bit rlimit wrapper built on `__getrlimit`.
- **Important symbols/configuration:** `__getrlimit64`, `weak_alias(..., getrlimit64)`, `RLIM_INFINITY` ↔ `RLIM64_INFINITY` translation.
- **Dependencies:** `__getrlimit` backend, rlimit type/macros.
- **Integration role:** Provides large-file/64-bit API compatibility even if backend is 32-bit style.
- **Risks:** If backend is stub, wrapper propagates failure; conversion assumes sentinel semantics are correct.
- **Study notes:** Straight passthrough except infinity mapping.

### `sources/base-system/glibc/resource/getrusage.c`
- **Purpose:** Generic stub for `getrusage`.
- **Important symbols/configuration:** `__getrusage`, weak alias `getrusage`, `stub_warning`.
- **Dependencies:** `<sys/resource.h>`, errno.
- **Integration role:** Placeholder when no platform-specific implementation exists.
- **Risks:** Always `ENOSYS`; affects dependent compatibility code (e.g., `vtimes`).
- **Study notes:** No `libc_hidden_def` here, unlike some sibling files.

### `sources/base-system/glibc/resource/nice.c`
- **Purpose:** Generic stub for `nice`.
- **Important symbols/configuration:** Direct public `nice(int incr)` returns `-1`/`ENOSYS`; `stub_warning`.
- **Dependencies:** `<unistd.h>`, errno.
- **Integration role:** Fallback symbol for targets lacking implementation.
- **Risks:** Scheduling-priority adjustments unavailable via this build path.
- **Study notes:** Minimal stub; no internal alias layer in this file.

### `sources/base-system/glibc/resource/setpriority.c`
- **Purpose:** Generic stub for `setpriority`.
- **Important symbols/configuration:** Internal `__setpriority`, public weak alias, hidden def, `stub_warning`.
- **Dependencies:** `<sys/resource.h>`, errno.
- **Integration role:** ABI-preserving placeholder overridden by sysdeps.
- **Risks:** Always fails with `ENOSYS`.
- **Study notes:** Matches pattern used by `getpriority`/`setrlimit`.

### `sources/base-system/glibc/resource/setrlimit.c`
- **Purpose:** Generic stub for `setrlimit`.
- **Important symbols/configuration:** Internal `__setrlimit`, weak alias `setrlimit`, hidden def, `stub_warning`.
- **Dependencies:** `<sys/resource.h>`, `<sys/types.h>`, errno.
- **Integration role:** Core backend that `setrlimit64` wrapper calls.
- **Risks:** If unresolved by sysdeps, all set-limit paths fail with `ENOSYS`.
- **Study notes:** Documentation notes privilege rule (hard-limit increases require superuser), but stub does nothing.

### `sources/base-system/glibc/resource/setrlimit64.c`
- **Purpose:** 64-bit setter wrapper that narrows/normalizes values then calls `__setrlimit`.
- **Important symbols/configuration:** Maps `rlim64` fields to `struct rlimit`; saturates values `>= RLIM_INFINITY` to `RLIM_INFINITY`.
- **Dependencies:** `__setrlimit` backend and rlimit constants/types.
- **Integration role:** Compatibility API bridge for 64-bit limit callers.
- **Risks:** Potential lossy narrowing for finite values above native `rlim_t` capacity; backend stub propagates failure.
- **Study notes:** Unlike `getrlimit64.c`, this file defines `setrlimit64` directly (no internal alias in snippet).

### `sources/base-system/glibc/resource/tst-getrlimit.c`
- **Purpose:** Test matrix for `getrlimit` and `getrlimit64` over required and optional RLIMIT constants.
- **Important symbols/configuration:** `tests[]` with `required` flag; accepts `EINVAL` only for optional limits; uses `TEST_FUNCTION` + `test-skeleton.c`.
- **Dependencies:** errno, stdio, `<sys/resource.h>`, glibc test harness.
- **Integration role:** Validates API presence/behavior consistency for resource constants across platforms.
- **Risks:** Message strings say “expectedly not available” even when failure sets status for required limits (wording odd, logic still flags).
- **Study notes:** Good map of POSIX-required vs extension limits used by glibc expectations.

### `sources/base-system/glibc/resource/ulimit.c`
- **Purpose:** Generic stub for legacy variadic `ulimit`.
- **Important symbols/configuration:** Internal `__ulimit(int cmd, ...)`, weak alias to `ulimit`, `stub_warning`.
- **Dependencies:** `<sys/resource.h>`, errno.
- **Integration role:** ABI placeholder for historical Unix API.
- **Risks:** Returns `ENOSYS`; legacy consumers break unless platform override exists.
- **Study notes:** Comment documents command meanings (`UL_GETFSIZE`, `UL_SETFSIZE`, etc.) aligning with `ulimit.h`.

### `sources/base-system/glibc/resource/ulimit.h`
- **Purpose:** Public declarations/constants for `ulimit`.
- **Important symbols/configuration:** Enum constants `UL_GETFSIZE`, `UL_SETFSIZE`, internal `__UL_GETMAXBRK`, `__UL_GETOPENMAX`; `extern long int ulimit(int, ...)`.
- **Dependencies:** `<features.h>`, glibc declaration macros (`__BEGIN_DECLS`, `__THROW`).
- **Integration role:** User-facing API contract for legacy limit control interface.
- **Risks:** Variadic API and legacy semantics are error-prone/less portable.
- **Study notes:** Only first two constants are macro-exposed for standard use.

### `sources/base-system/glibc/resource/vlimit.c`
- **Purpose:** Compatibility implementation of BSD/SysV-style `vlimit` using rlimit APIs.
- **Important symbols/configuration:** Validates `resource` in `[LIM_CPU, LIM_MAXRSS]`; maps to `enum __rlimit_resource` via `resource - 1`; reads then updates `rlim_cur`.
- **Dependencies:** `<sys/vlimit.h>`, `<sys/resource.h>`, `__getrlimit`, `__setrlimit`.
- **Integration role:** Legacy adapter layered on modern rlimit backend.
- **Risks:** Relies on numeric offset relationship between vlimit and rlimit enums; backend stubs cause total failure.
- **Study notes:** Hard limit untouched; only soft limit modified.

### `sources/base-system/glibc/resource/vtimes.c`
- **Purpose:** Legacy `vtimes` compatibility implementation (only for old ABI range).
- **Important symbols/configuration:** `SHLIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_33)` gate; private `struct vtimes`; `TIMEVAL_TO_VTIMES`; `compat_symbol(..., vtimes, GLIBC_2_0)`.
- **Dependencies:** `<sys/resource.h>`, `__getrusage`, compatibility macros from `<shlib-compat.h>`.
- **Integration role:** Keeps old `vtimes` symbol available for backward compatibility while translating from `getrusage`.
- **Risks:** Data fidelity limitations from legacy units/fields; unavailable if `getrusage` backend is stub.
- **Study notes:** Converts timeval to 60 Hz “tick” units; supports `RUSAGE_SELF` and `RUSAGE_CHILDREN`.

