# Research: sources/base-system/glibc/posix/bits/getopt_posix.h

Source group: `group-002552-925b7b681c92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/posix/bits/cpu-set.h`
- **Purpose:** Internal `sched.h` backing for CPU affinity bitsets (`cpu_set_t`) and set operations.
- **Important symbols/config:** `__CPU_SETSIZE` (1024), `__NCPUBITS`, `__cpu_mask`, `cpu_set_t`, bit/index helpers (`__CPUELT`, `__CPUMASK`), mutation/query macros (`__CPU_SET_S`, `__CPU_CLR_S`, `__CPU_ISSET_S`, `__CPU_ZERO_S`, `__CPU_EQUAL_S`, `__CPU_OP_S`), dynamic helpers (`__CPU_ALLOC_SIZE`, `__CPU_ALLOC`, `__CPU_FREE`), externs `__sched_cpucount/__sched_cpualloc/__sched_cpufree`.
- **Dependencies:** Requires `_SCHED_H`; relies on `__CPU_MASK_TYPE`, GCC builtins/extensions, libc symbol implementations for `__sched_*`.
- **Integration role:** Low-level implementation used by public `CPU_*` APIs and affinity-related interfaces.
- **Risks:** Fixed default set size can be insufficient for very large CPU counts unless `_S`/alloc APIs are used; out-of-range operations are silent no-ops; heavy GNU C extensions reduce portability.
- **Study notes:** Distinguish fixed-size `cpu_set_t` from dynamically sized sets; `_S` variants are the safe path for variable CPU counts.

## FILE: `sources/base-system/glibc/posix/bits/getopt_core.h`
- **Purpose:** Core `getopt` declarations and shared parser state.
- **Important symbols/config:** Globals `optarg`, `optind`, `opterr`, `optopt`; `getopt(...)` prototype; GNU/POSIX behavior documented via `shortopts` prefixes and `--`.
- **Dependencies:** Intended via `getopt.h`/`unistd.h`; uses libc declaration macros (`__BEGIN_DECLS`, `__THROW`, `__nonnull`).
- **Integration role:** ABI surface for short-option parsing across libc and user programs.
- **Risks:** Global mutable state is not reentrant/thread-friendly; argument permutation means `argv` array may be modified despite `char *const *` type.
- **Study notes:** `optind==0` is treated as initialization trigger in glibc behavior notes.

## FILE: `sources/base-system/glibc/posix/bits/getopt_ext.h`
- **Purpose:** GNU long-option extensions for `getopt`.
- **Important symbols/config:** `struct option` (`name`, `has_arg`, `flag`, `val`), `no_argument/required_argument/optional_argument`, `getopt_long`, `getopt_long_only`.
- **Dependencies:** Included through `getopt.h`; uses `__getopt_argv_const` and libc decl macros.
- **Integration role:** Enables long-name CLI option parsing while sharing core getopt state.
- **Risks:** `getopt_long_only` can introduce ambiguous parsing; `flag` pointer side effects can obscure control flow.
- **Study notes:** Long option table must be sentinel-terminated (`name == 0`).

## FILE: `sources/base-system/glibc/posix/bits/getopt_posix.h`
- **Purpose:** POSIX-conformance shim that can redirect `getopt` to stricter `__posix_getopt`.
- **Important symbols/config:** Feature-macro gate (`__USE_POSIX2`, `!__USE_GNU`, etc.); redirect via `__REDIRECT_NTH` or `#define getopt __posix_getopt`.
- **Dependencies:** Must come via `unistd.h`/`stdio.h`; includes `bits/getopt_core.h`.
- **Integration role:** Controls whether GNU extensions are exposed under strict POSIX compilation modes.
- **Risks:** Behavior depends on feature-test macros and include order (`_GETOPT_H` presence).
- **Study notes:** This is a policy layer, not parser logic.

## FILE: `sources/base-system/glibc/posix/bits/posix1_lim.h`
- **Purpose:** POSIX.1 minimum limit constants and selected implementation defaults for `<limits.h>`.
- **Important symbols/config:** Many `_POSIX_*` minima (`_POSIX_ARG_MAX`, `_POSIX_OPEN_MAX`, etc.); conditional values by `__USE_XOPEN2K`; includes `<bits/local_lim.h>`; defines `SSIZE_MAX` and fallback `NGROUPS_MAX`.
- **Dependencies:** `bits/wordsize.h`, `bits/local_lim.h`, feature macros.
- **Integration role:** Baseline compile-time limits and compatibility constants used across libc/user code.
- **Risks:** These are minima/guarantees, not necessarily runtime maxima; misuse can under/over-estimate capacity if `sysconf` is ignored.
- **Study notes:** Distinguish `_POSIX_*` guaranteed minimums from actual platform limits.

## FILE: `sources/base-system/glibc/posix/bits/posix2_lim.h`
- **Purpose:** POSIX.2 utility-related limit constants for `<limits.h>`.
- **Important symbols/config:** `_POSIX2_*` values (`BC_*`, `LINE_MAX`, `EXPR_NEST_MAX`, etc.), fallback public macros (`BC_BASE_MAX`, ...), `RE_DUP_MAX`.
- **Dependencies:** Header-only constants; no external includes here.
- **Integration role:** Defines parser/utility-related bounds expected by standards-oriented software.
- **Risks:** Some public macros are implementation defaults and may not reflect runtime tunables; `RE_DUP_MAX` differs from `_POSIX2_RE_DUP_MAX`.
- **Study notes:** Keep `_POSIX2_*` (standard minima) separate from non-prefixed implementation values.

## FILE: `sources/base-system/glibc/posix/bits/types.h`
- **Purpose:** Core internal typedef layer for libc/system types (`__*_t`) used to build public `*_t`.
- **Important symbols/config:** Fixed-width base typedefs (`__intN_t`), least types, quad/intmax types, machine-type macros (`__S16_TYPE`, `__SWORD_TYPE`, etc.), `__STD_TYPE`, inclusion of `<bits/typesizes.h>` and `<bits/time64.h>`, large set of OS typedefs (`__dev_t`, `__off_t`, `__ssize_t`, etc.), conditional `__time64_t`.
- **Dependencies:** `features.h`, `bits/wordsize.h`, `bits/timesize.h`, machine-specific `bits/typesizes.h`, time64 config.
- **Integration role:** ABI-critical foundation for headers like `<sys/types.h>`, `<unistd.h>`, filesystem/time/socket interfaces.
- **Risks:** Extremely ABI-sensitive; word-size and time-size assumptions must match architecture config; internal-only header should not be consumed directly.
- **Study notes:** Comments explain why `long` vs `long long` mappings are chosen for printf/scanf portability and warning-free typedef usage.

## FILE: `sources/base-system/glibc/posix/bits/unistd-decl.h`
- **Purpose:** Fortify declaration layer for checked `unistd`-family calls.
- **Important symbols/config:** `__*_chk`, `__*_alias`, `__*_chk_warn` triplets for `read/pread/readlink/getcwd/confstr/getgroups/ttyname_r/getlogin_r/gethostname/getdomainname`; extensive `__attr_access` and `__warnattr`; feature gates (`__USE_UNIX98`, `__USE_ATFILE`, etc.).
- **Dependencies:** Requires `_UNISTD_H`; uses fortified redirect macros (`__REDIRECT_FORTIFY`, `__REDIRECT_NTH`), type aliases (`__off_t`, `__gid_t`).
- **Integration role:** Declaration backend consumed by inline wrappers in `bits/unistd.h` and linked libc fortified symbols.
- **Risks:** Protection depends on compiler object-size knowledge and enabled fortify level; API exposure varies with feature-test macros.
- **Study notes:** Pattern is consistent: checked symbol + alias + compile-time warning redirect.

## FILE: `sources/base-system/glibc/posix/bits/unistd.h`
- **Purpose:** Inline fortify wrappers that enforce buffer-size checks around `unistd` calls.
- **Important symbols/config:** `__fortify_function`, `__attribute_overloadable__`, `__glibc_fortify`, `__glibc_objsize/__glibc_objsize0`, clang warning helpers, wrappers for `read`, `pread/pread64`, `readlink/readlinkat`, `getcwd/getwd`, `confstr`, `getgroups`, `ttyname_r`, `getlogin_r`, `gethostname`, `getdomainname`.
- **Dependencies:** Includes `bits/unistd-decl.h`; relies on libc fortify macro framework and feature macros (`__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, etc.).
- **Integration role:** Frontline header logic that transparently routes user calls to checked or alias implementations.
- **Risks:** Behavior depends on fortify settings and compiler capabilities; different offset-size modes alter wrapper target (`pread` vs `pread64`).
- **Study notes:** This file is implementation glue, not syscall logic; checking paths are selected via object-size inference at compile time.

