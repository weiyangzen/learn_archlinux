# Research: sources/base-system/sudo/include/compat/getaddrinfo.h

Source group: `group-008249-8ea3d2c36f90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/include/compat/charclass.h`
- Purpose: Defines POSIX character-class lookup data used by compat `fnmatch()`/`glob()` parsing (`[:alpha:]`, `[:digit:]`, etc.).
- Important symbols/config: `struct cclass { name, isctype }`, `cclasses[]` table, `NCCLASSES` as `nitems(cclasses) - 1`.
- Dependencies: C ctype predicates (`isalnum`, `isalpha`, ...), and `nitems()` macro from project headers.
- Integration role: Shared mapping layer so pattern engines can resolve class names to runtime predicates.
- Risks: ctype funcs are locale-sensitive; passing negative `char` (without unsigned cast) is UB in C; header-level `static` table duplicates per translation unit (not link-conflict, but extra copies).
- Study notes: Trace where `cclasses` is iterated in compat `fnmatch`/`glob` implementation to confirm class parsing behavior and locale handling.

## `sources/base-system/sudo/include/compat/endian.h`
- Purpose: Provides fallback endianness macros when platform headers do not define `BYTE_ORDER`.
- Important symbols/config: `LITTLE_ENDIAN`, `BIG_ENDIAN`, `UNKNOWN_ENDIAN`, computed `BYTE_ORDER` via compiler/arch preprocessor checks.
- Dependencies: Compiler predefined macros (`__BYTE_ORDER__`, arch defines like `__i386`, `__sparc__`, etc.).
- Integration role: Central compatibility shim for byte-order dependent code paths.
- Risks: Heuristic arch detection can be stale/wrong on niche or bi-endian targets; `UNKNOWN_ENDIAN` path may break callers if not handled.
- Study notes: Check call sites for explicit handling of `UNKNOWN_ENDIAN` and whether modern platform headers could replace this branchy detection.

## `sources/base-system/sudo/include/compat/fnmatch.h`
- Purpose: Declares compat `fnmatch` API and flags.
- Important symbols/config: `FNM_*` flags, `FNM_NOMATCH`, `sudo_fnmatch(...)`, macro remap `fnmatch(...) -> sudo_fnmatch(...)`.
- Dependencies: `sudo_dso_public` visibility macro and compat implementation object.
- Integration role: Ensures consistent wildcard matching semantics even when libc `fnmatch` is missing/different.
- Risks: Macro remap can surprise code taking function pointers or expecting libc-specific behavior.
- Study notes: Compare compat semantics vs system `fnmatch` for `FNM_CASEFOLD`/`FNM_LEADING_DIR` portability.

## `sources/base-system/sudo/include/compat/getaddrinfo.h`
- Purpose: RFC3493-style fallback for systems lacking `getaddrinfo` (IPv4-only per file header).
- Important symbols/config: `#ifndef HAVE_GETADDRINFO` gate; local `struct addrinfo`; `AI_*`/`EAI_*` constants; `sudo_getaddrinfo/freeaddrinfo/gai_strerror`; macro remaps.
- Dependencies: `config.h`, `<sys/types.h>`, `<sys/socket.h>`.
- Integration role: Lets higher-level code call `getaddrinfo`-family APIs uniformly across old platforms.
- Risks: No IPv6 in fallback; potential behavioral mismatch from native implementations; compatibility constants may diverge on edge platforms.
- Study notes: Verify compile-time detection for `HAVE_GETADDRINFO` is robust, and callers don’t assume IPv6 when compat path is active.

## `sources/base-system/sudo/include/compat/getopt.h`
- Purpose: Declares GNU-like `getopt_long`/`getopt_long_only` compat interfaces with BSD `optreset`.
- Important symbols/config: `struct option`, `no_argument/required_argument/optional_argument`, `sudo_getopt_long*` prototypes, macro remaps, extern globals (`optarg`, `optind`, etc.).
- Dependencies: `sudo_dso_public`; runtime implementation providing parser state globals.
- Integration role: Stable CLI option parsing across libc differences.
- Risks: Global parser state is not thread-safe; macro remap can conflict with mixed system headers or third-party code assumptions.
- Study notes: Inspect implementation for GNU/BSD edge-case behavior parity and `optreset` handling.

## `sources/base-system/sudo/include/compat/glob.h`
- Purpose: Defines compat `glob(3)` API types, flags, and errors.
- Important symbols/config: `glob_t`, `GLOB_*` flags (POSIX + extensions), error codes (`GLOB_NOSPACE`, etc.), `sudo_glob`, `sudo_globfree`, macro remaps.
- Dependencies: `size_t`, forward `struct stat`, C `restrict` support, `sudo_dso_public`.
- Integration role: Filesystem pattern expansion portability layer used by code expecting BSD-style glob behavior.
- Risks: Expansion can be resource-heavy; `GLOB_LIMIT` behavior is implementation-sensitive; macro remap can mask libc differences.
- Study notes: Review compat implementation limits/sorting/error-callback semantics against expected sudo behavior.

## `sources/base-system/sudo/include/compat/nss_dbdefs.h`
- Purpose: Provides missing NSS db definitions (notably for HP-UX/Solaris-like APIs) needed to implement `getgrouplist(3)` via `nss_search(3)`.
- Important symbols/config: `nss_status_t`, `nss_db_params_t`, `nss_groupsbymem`, `nss_XbyY_buf_t`, `nss_db_root_t`, `NSS_DB_ROOT_INIT`, `NSS_DBOP_GROUP_BYMEMBER`, parse status codes, HP-UX underscore remaps.
- Dependencies: Optional `<synch.h>` under `NEED_HPUX_MUTEX`; `gid_t`; external NSS funcs (`nss_search`, `_nss_XbyY_buf_alloc/free`).
- Integration role: ABI shim enabling NSS-backed group lookup where vendor headers are absent.
- Risks: Any struct/signature mismatch with real NSS ABI is high-impact; platform-conditional mutex behavior may be fragile.
- Study notes: Validate against target platform headers/libs during build to catch ABI drift early.

## `sources/base-system/sudo/include/compat/sha2.h`
- Purpose: Declares internal SHA-224/256/384/512 context and API.
- Important symbols/config: block/digest length macros, `SHA2_CTX` union state + counters, `sudo_SHA*` init/update/final/transform/pad prototypes, macro aliases to non-prefixed names.
- Dependencies: fixed-width integer types and `size_t`; `sudo_dso_public`.
- Integration role: Namespaced cryptographic primitive compatibility layer for builds lacking suitable system SHA2 APIs.
- Risks: Macro aliasing to common names can collide with other crypto headers if include order is bad; correctness/perf/security depend entirely on implementation quality.
- Study notes: Inspect implementation for constant-time concerns where relevant, endian conversions, and test-vector coverage.

## `sources/base-system/sudo/include/compat/stdbool.h`
- Purpose: Compatibility `stdbool` replacement for non-C99 or constrained toolchains.
- Important symbols/config: defines/typedefs for `_Bool`, `bool`, `true`, `false`, and `__bool_true_false_are_defined`; C vs C++ branches.
- Dependencies: `HAVE__BOOL` and possibly `lint` preprocessor conditions from build config.
- Integration role: Lets project code use boolean types uniformly without relying on system `<stdbool.h>`.
- Risks: Macro/type redefinition conflicts if mixed with system `stdbool.h` in inconsistent include order; legacy-compiler corner cases.
- Study notes: Check include strategy to ensure this header is used only when needed and does not clash with modern toolchains.

