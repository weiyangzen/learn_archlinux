# Research: sources/base-system/glibc/posix/glob64-lstat-compat.c

Source group: `group-002546-d93a1c5b423e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/posix/fnmatch.c`
- **Purpose:** Public `fnmatch` entrypoint plus multibyte/wide-char dispatch for pattern matching.
- **Key symbols/config:** `fnmatch`, `fnmatch_convert_to_wide`, `NO_LEADING_PERIOD`, `FNM_CASEFOLD`; dual inclusion of `fnmatch_loop.c` with macro remapping (byte and wide variants).
- **Dependencies/integration:** Uses locale internals (`localeinfo.h`, collation tables) under `_LIBC`, `scratch_buffer`, and symbol versioning (`versioned_symbol`, `compat_symbol`).
- **Risks/study notes:** Global `posixly_correct` state is process-wide; conversion fallback behavior is nuanced (`-2` ENOMEM vs fallback to byte path). Good file to trace ABI + locale-sensitive behavior.

### `sources/base-system/glibc/posix/fnmatch.h`
- **Purpose:** Public API/flags for `fnmatch`.
- **Key symbols/config:** `FNM_PATHNAME`, `FNM_NOESCAPE`, `FNM_PERIOD`, GNU extras (`FNM_LEADING_DIR`, `FNM_CASEFOLD`, `FNM_EXTMATCH`), `FNM_NOMATCH`.
- **Dependencies/integration:** Consumed by `fnmatch.c`, `glob.c`, and callers across libc/userspace.
- **Risks/study notes:** Feature-test macros gate GNU extensions; callers must not assume GNU flags exist in strict POSIX mode.

### `sources/base-system/glibc/posix/fnmatch_loop.c`
- **Purpose:** Core matching engine template used for narrow and wide chars.
- **Key symbols/config:** `FCT` matcher, `EXT` extended pattern handler (`@( )`, `*( )`, etc.), `END`, bracket/collation/class parsing, `PATTERN_PREFIX` dynarray.
- **Dependencies/integration:** Relies on macros injected by `fnmatch.c`; heavy locale-collation integration under `_LIBC`.
- **Risks/study notes:** Complex control flow and recursion/backtracking hotspots; malformed bracket/ext patterns handled conservatively. Primary correctness risk area for wildcard semantics.

### `sources/base-system/glibc/posix/fork.c`
- **Purpose:** `__libc_fork` wrapper around `_Fork` with atfork handlers and lock choreography.
- **Key symbols/config:** `multiple_threads`, `__run_prefork_handlers`, `__run_postfork_handlers`, malloc/stdio/NSS lock prepare/unlock paths.
- **Dependencies/integration:** Integrates loader locks, malloc, libio, NSS, unwind state, and thread stack reclaim.
- **Risks/study notes:** Fork-in-multithreaded-process safety is subtle; ordering of locks/unlocks is intentional and fragile to refactors.

### `sources/base-system/glibc/posix/fpathconf.c`
- **Purpose:** Stub `__fpathconf` fallback.
- **Key symbols/config:** Validates `fd` and known `_PC_*` names; returns `ENOSYS` for supported-name queries.
- **Dependencies/integration:** Called by `pathconf` stub.
- **Risks/study notes:** Platform ports must replace this or `pathconf/getconf` path-variable queries stay nonfunctional.

### `sources/base-system/glibc/posix/gai.conf`
- **Purpose:** Default documentation/config template for `getaddrinfo` address sorting rules.
- **Key symbols/config:** `reload`, `label`, `precedence`, `scopev4` directives (RFC 3484/6724 context).
- **Dependencies/integration:** Parsed by resolver path (not in this file).
- **Risks/study notes:** Misconfiguration can bias IPv4/IPv6 selection and create latency/path issues.

### `sources/base-system/glibc/posix/gai_strerror.c`
- **Purpose:** `gai_strerror` implementation.
- **Key symbols/config:** Returns formatted `"Unknown error (%d)"` from static buffer.
- **Dependencies/integration:** Uses `snprintf`; exported as hidden libc symbol.
- **Risks/study notes:** Static buffer implies non-thread-safe overwrite behavior between calls.

### `sources/base-system/glibc/posix/get_child_max.c`
- **Purpose:** Stub for runtime `{CHILD_MAX}` query.
- **Key symbols/config:** `__get_child_max` returns `-1` when `CHILD_MAX` macro absent.
- **Dependencies/integration:** Used indirectly by sysconf plumbing.
- **Risks/study notes:** Semantics are “no limit known”; consumers must handle `-1` carefully.

### `sources/base-system/glibc/posix/getconf-speclist.c`
- **Purpose:** Build-time emission of known POSIX environment specs.
- **Key symbols/config:** Macro pass over `posix-envs.def`; `KNOWN_PRESENT_ENVIRONMENT` emits `@@@PRESENT_*` markers.
- **Dependencies/integration:** Used by `getconf` build/process tooling.
- **Risks/study notes:** Pure preprocessor-generation artifact; correctness depends on `posix-envs.def` + config macros.

### `sources/base-system/glibc/posix/getconf.c`
- **Purpose:** `getconf` utility implementation.
- **Key symbols/config:** Large `vars[]` mapping to `SYSCONF/CONFSTR/PATHCONF/LIMITS_H`; `-a`, `-v`, spec-dispatch logic, environment selection.
- **Dependencies/integration:** Calls `sysconf`, `pathconf`, `confstr`; uses generated spec arrays from `posix-conf-vars.h`.
- **Risks/study notes:** Significant compatibility matrix; behavior differs when all environments are compile-time known vs runtime dispatch via external per-spec binaries.

### `sources/base-system/glibc/posix/getegid.c`
- **Purpose:** Stub `__getegid`.
- **Key symbols/config:** Sets `ENOSYS`, returns `-1`, `stub_warning`, weak alias `getegid`.
- **Dependencies/integration:** Placeholder for non-implemented ports.
- **Risks/study notes:** Any runtime using this stub breaks basic identity APIs.

### `sources/base-system/glibc/posix/geteuid.c`
- **Purpose:** Stub `__geteuid`.
- **Key symbols/config:** `ENOSYS`, `stub_warning`, weak alias.
- **Dependencies/integration:** Same stub pattern as other uid/gid files.
- **Risks/study notes:** Must be overridden by sysdeps implementation.

### `sources/base-system/glibc/posix/getgid.c`
- **Purpose:** Stub `__getgid`.
- **Key symbols/config:** Returns `-1`/`ENOSYS`; weak alias `getgid`.
- **Dependencies/integration:** Generic fallback.
- **Risks/study notes:** Identity-sensitive code will fail if unresolved on target.

### `sources/base-system/glibc/posix/getgroups.c`
- **Purpose:** Stub `__getgroups` with special-case no-supplementary-groups systems.
- **Key symbols/config:** Compile-time `NGROUPS_MAX==0` returns `0`; else `ENOSYS`.
- **Dependencies/integration:** Used by `group_member.c`.
- **Risks/study notes:** `group_member` depends on correct semantics; stub can propagate failures silently in membership checks.

### `sources/base-system/glibc/posix/getopt.c`
- **Purpose:** Core GNU/POSIX getopt parser (short + optional long handling core).
- **Key symbols/config:** Globals `optarg/optind/opterr/optopt`; `_getopt_internal(_r)`, `process_long_option`, permutation `exchange`, ordering modes.
- **Dependencies/integration:** Shared with gnulib; glibc-specific I/O/error translation paths under `_LIBC`.
- **Risks/study notes:** Mutates `argv` for permutation; ambiguous long-option resolution and POSIXLY_CORRECT behavior are major compatibility points.

### `sources/base-system/glibc/posix/getopt.h`
- **Purpose:** Public getopt declarations wrapper.
- **Key symbols/config:** `__getopt_argv_const`; includes `bits/getopt_core.h` and `bits/getopt_ext.h`.
- **Dependencies/integration:** Public header consumed by libc users and internal parser files.
- **Risks/study notes:** LSB compatibility requires `char *const *` signature despite internal mutation.

### `sources/base-system/glibc/posix/getopt1.c`
- **Purpose:** `getopt_long` and `getopt_long_only` frontends (+ reentrant variants).
- **Key symbols/config:** `getopt_long`, `getopt_long_only`, `_getopt_long_r`, `_getopt_long_only_r`.
- **Dependencies/integration:** Thin wrappers over `_getopt_internal(_r)` from `getopt.c`.
- **Risks/study notes:** Semantics primarily inherited from core parser; this file is ABI surface.

### `sources/base-system/glibc/posix/getopt_int.h`
- **Purpose:** Internal getopt interfaces and parser state struct.
- **Key symbols/config:** `struct _getopt_data`, ordering enum (`REQUIRE_ORDER`, `PERMUTE`, `RETURN_IN_ORDER`), internal function prototypes.
- **Dependencies/integration:** Used by `getopt.c/getopt1.c`.
- **Risks/study notes:** Reentrant behavior correctness depends on callers fully initializing `_getopt_data`.

### `sources/base-system/glibc/posix/getpgid.c`
- **Purpose:** Stub-like `__getpgid` implementation.
- **Key symbols/config:** Returns input `pid` directly; marked `stub_warning`.
- **Dependencies/integration:** Used by `getpgrp`.
- **Risks/study notes:** Placeholder semantics are not real syscall behavior.

### `sources/base-system/glibc/posix/getpgrp.c`
- **Purpose:** `getpgrp` wrapper.
- **Key symbols/config:** Calls `__getpgid(0)`.
- **Dependencies/integration:** Depends on real `__getpgid` implementation in target sysdeps.
- **Risks/study notes:** If paired with stub `getpgid.c`, returns synthetic value.

### `sources/base-system/glibc/posix/getpid.c`
- **Purpose:** Stub `__getpid`.
- **Key symbols/config:** `ENOSYS`, weak/hidden aliases.
- **Dependencies/integration:** Fundamental process API fallback.
- **Risks/study notes:** Nonfunctional unless overridden.

### `sources/base-system/glibc/posix/getppid.c`
- **Purpose:** Stub `__getppid`.
- **Key symbols/config:** `ENOSYS`, weak alias.
- **Dependencies/integration:** Placeholder.
- **Risks/study notes:** Same portability risk as `getpid`.

### `sources/base-system/glibc/posix/getresgid.c`
- **Purpose:** Stub `__getresgid`.
- **Key symbols/config:** Returns `-1`, sets `ENOSYS`, hidden def + weak alias.
- **Dependencies/integration:** Identity API fallback.
- **Risks/study notes:** Breaks privilege/accounting flows if unresolved.

### `sources/base-system/glibc/posix/getresuid.c`
- **Purpose:** Stub `__getresuid`.
- **Key symbols/config:** `ENOSYS`, hidden def + weak alias.
- **Dependencies/integration:** Same as `getresgid`.
- **Risks/study notes:** Must be replaced per-port.

### `sources/base-system/glibc/posix/getsid.c`
- **Purpose:** Stub `getsid`.
- **Key symbols/config:** Returns `-1` with `ENOSYS`, hidden def.
- **Dependencies/integration:** Session API fallback.
- **Risks/study notes:** Jobs/session control not usable with this stub.

### `sources/base-system/glibc/posix/getuid.c`
- **Purpose:** Stub `__getuid`.
- **Key symbols/config:** `ENOSYS`, weak alias.
- **Dependencies/integration:** User identity base API.
- **Risks/study notes:** Critical syscall must be provided by sysdeps.

### `sources/base-system/glibc/posix/glob-lstat-compat.c`
- **Purpose:** Compatibility `glob` symbol for old ABI that avoids `gl_lstat` under `GLOB_ALTDIRFUNC`.
- **Key symbols/config:** Macro-redirects `__glob` to `__glob_lstat_compat`; overrides `GLOB_LSTAT` to `gl_stat`.
- **Dependencies/integration:** Includes shared `posix/glob.c`; exports compat symbol `glob@GLIBC_2.0`.
- **Risks/study notes:** ABI-preservation shim; behavior intentionally diverges from newer semantics.

### `sources/base-system/glibc/posix/glob.c`
- **Purpose:** Full globbing engine (`__glob`) with brace, tilde, directory recursion, filtering, sorting.
- **Key symbols/config:** `glob_lstat`, `glob_in_dir`, `prefix_array`, `next_brace_sub`, `GLOB_*` flag handling, `__glob_pattern_type`.
- **Dependencies/integration:** Uses `fnmatch`, dirent/stat APIs, optional `GLOB_ALTDIRFUNC` hooks, scratch buffers, symbol versioning.
- **Risks/study notes:** High-complexity memory/error paths; many feature interactions (`GLOB_BRACE` + escapes + recursive glob) and compatibility semantics.

### `sources/base-system/glibc/posix/glob.h`
- **Purpose:** Public glob API/types/flags.
- **Key symbols/config:** `GLOB_*` flags/errors, `glob_t`/`glob64_t`, redirect logic for largefile/time64, `glob_pattern_p`.
- **Dependencies/integration:** ABI-facing header coordinating feature-test macros and redirects.
- **Risks/study notes:** Struct layout and redirect macros are ABI-critical.

### `sources/base-system/glibc/posix/glob64-lstat-compat.c`
- **Purpose:** `glob64` compatibility shim analogous to `glob-lstat-compat.c`.
- **Key symbols/config:** Redirects `glob` macro to `__glob64_lstat_compat`; `GLOB_LSTAT` override.
- **Dependencies/integration:** Reuses `posix/glob64.c`; exports `glob64@GLIBC_2.0`.
- **Risks/study notes:** Compatibility-only behavior; maintain alongside glob ABI changes.

### `sources/base-system/glibc/posix/glob64-time64.c`
- **Purpose:** Stub for `__glob64_time64` when `__TIMESIZE != 64`.
- **Key symbols/config:** Validates args then returns `GLOB_NOSYS` with `ENOSYS`.
- **Dependencies/integration:** Time64 transition path.
- **Risks/study notes:** Indicates missing implementation on non-64-bit-time configurations.

### `sources/base-system/glibc/posix/glob64.c`
- **Purpose:** Stub `glob64` fallback.
- **Key symbols/config:** Arg validation; returns `GLOB_NOSYS`/`ENOSYS`; `stub_warning`.
- **Dependencies/integration:** Large-file API placeholder.
- **Risks/study notes:** Must be replaced by arch/sysdeps implementation for real LFS glob.

### `sources/base-system/glibc/posix/glob_internal.h`
- **Purpose:** Shared metacharacter classification helper.
- **Key symbols/config:** `GLOBPAT_*` bitmask enum; inline `__glob_pattern_type`.
- **Dependencies/integration:** Used by `glob.c` and `glob_pattern_p.c`.
- **Risks/study notes:** Unterminated bracket treated via `GLOBPAT_BRACKET` bit; callers must interpret correctly.

### `sources/base-system/glibc/posix/glob_pattern_p.c`
- **Purpose:** Public/internal helper to detect if a pattern is “special”.
- **Key symbols/config:** `__glob_pattern_p` returns true iff `__glob_pattern_type == GLOBPAT_SPECIAL`.
- **Dependencies/integration:** Thin wrapper over `glob_internal.h`.
- **Risks/study notes:** Does not treat all malformed/bracket states as “special”; by design.

### `sources/base-system/glibc/posix/globfree.c`
- **Purpose:** Frees allocations produced by `glob`.
- **Key symbols/config:** Iterates `gl_pathc`, respects `gl_offs`, frees `gl_pathv`.
- **Dependencies/integration:** Paired with `glob.c` allocation contract.
- **Risks/study notes:** Caller must pass initialized `glob_t`; function nulls `gl_pathv` only.

### `sources/base-system/glibc/posix/globfree64-time64.c`
- **Purpose:** Stub `__globfree64_time64`.
- **Key symbols/config:** Empty function body under `__TIMESIZE != 64`.
- **Dependencies/integration:** Time64 compatibility symbol surface.
- **Risks/study notes:** No cleanup occurs; consistent only if paired producer allocates nothing (as in current stub).

### `sources/base-system/glibc/posix/globfree64.c`
- **Purpose:** Stub `globfree64`.
- **Key symbols/config:** Empty body.
- **Dependencies/integration:** Complements stub `glob64`.
- **Risks/study notes:** If non-stub producer allocates, this would leak; requires coherent implementation set.

### `sources/base-system/glibc/posix/globtest.c`
- **Purpose:** CLI test driver for glob behavior.
- **Key symbols/config:** Maps short options to `GLOB_*` flags; runs multiple patterns with `GLOB_APPEND`; prints results.
- **Dependencies/integration:** Used by `globtest.sh`.
- **Risks/study notes:** Minimal diagnostics; intended for scripted golden-output validation.

### `sources/base-system/glibc/posix/globtest.sh`
- **Purpose:** End-to-end regression script for glob features.
- **Key symbols/config:** Builds temporary tree, runs many cases (brace/tilde/escape/subdir/errors/offset/append), compares against expected output.
- **Dependencies/integration:** Invokes `globtest` binary and test harness env prefixes.
- **Risks/study notes:** Locale-sensitive sorting guarded via `LC_ALL=C`; root/non-root behavior diverges for unreadable-dir tests.

### `sources/base-system/glibc/posix/group_member.c`
- **Purpose:** Checks whether current process belongs to a given supplementary group.
- **Key symbols/config:** `__group_member`, iterative `__getgroups` growth loop, stack allocation via `__alloca`.
- **Dependencies/integration:** Depends on `__getgroups` semantics.
- **Risks/study notes:** Unbounded alloca growth risk if kernel/libc returns pathological counts repeatedly.

### `sources/base-system/glibc/posix/init-posix.c`
- **Purpose:** Placeholder translation unit (“Nothing to do.”).
- **Key symbols/config:** None.
- **Dependencies/integration:** Likely ensures build/link structure for posix subsystem.
- **Risks/study notes:** No runtime behavior.

### `sources/base-system/glibc/posix/nanosleep.c`
- **Purpose:** `__nanosleep` wrapper implemented via `__clock_nanosleep`.
- **Key symbols/config:** Calls `CLOCK_REALTIME`, maps nonzero return code to `errno`.
- **Dependencies/integration:** Bridges POSIX `nanosleep` to clock API.
- **Risks/study notes:** Correctly treats `__clock_nanosleep` return as error number, not `-1`.

### `sources/base-system/glibc/posix/pathconf.c`
- **Purpose:** Stub `__pathconf`.
- **Key symbols/config:** Validates `path != NULL`, then delegates to `__fpathconf(0, name)`.
- **Dependencies/integration:** Tied directly to `fpathconf` stub.
- **Risks/study notes:** Uses fd `0` as placeholder; nonfunctional except error signaling.

### `sources/base-system/glibc/posix/pause.c`
- **Purpose:** Stub `pause`.
- **Key symbols/config:** Returns `-1`/`ENOSYS`.
- **Dependencies/integration:** Placeholder.
- **Risks/study notes:** Diverges from expected EINTR behavior; unusable until overridden.

### `sources/base-system/glibc/posix/posix-conf-vars.h`
- **Purpose:** Macro API for checking whether POSIX config vars are defined/set/unset.
- **Key symbols/config:** `CONF_IS_UNDEFINED`, `CONF_IS_DEFINED`, `CONF_IS_DEFINED_SET`, `CONF_IS_DEFINED_UNSET`; includes generated `posix-conf-vars-def.h`.
- **Dependencies/integration:** Consumed by `posix-envs.def` and related generation/build logic.
- **Risks/study notes:** Build-generated header dependency is critical; stale generation breaks environment classification.

### `sources/base-system/glibc/posix/posix-conf-vars.list`
- **Purpose:** Source-of-truth list for POSIX getconf variables/spec groups used by generator scripts.
- **Key symbols/config:** Sectioned by `SPEC`/`SYSCONF` with prefixes (`POSIX`, `XBS5`).
- **Dependencies/integration:** Feeds `gen-posix-conf-vars.awk` -> `posix-conf-vars-def.h`.
- **Risks/study notes:** Editing this list changes generated macro presence semantics across libc/getconf.

### `sources/base-system/glibc/posix/posix-envs.def`
- **Purpose:** Macro-driven classification of POSIX compilation environments (present/absent/unknown).
- **Key symbols/config:** Calls `KNOWN_PRESENT_ENVIRONMENT`, `KNOWN_ABSENT_ENVIRONMENT`, `UNKNOWN_ENVIRONMENT` for V5/V6/V7 families.
- **Dependencies/integration:** Includes `posix-conf-vars.h`; reused by multiple generators/consumers (including `getconf-speclist.c`).
- **Risks/study notes:** Central decision table; mismatched macro definitions in includers can silently produce wrong outputs.

### `sources/base-system/glibc/posix/posix_madvise.c`
- **Purpose:** Stub `posix_madvise`.
- **Key symbols/config:** Returns `ENOSYS` as function result (per `posix_madvise` convention, not `-1`).
- **Dependencies/integration:** Placeholder for memory advice API.
- **Risks/study notes:** Return-value convention differs from errno-setting syscall wrappers; easy to misuse by callers.

### `sources/base-system/glibc/posix/pread.c`
- **Purpose:** Stub `pread` with argument validation.
- **Key symbols/config:** Checks `nbytes==0`, `fd<0` => `EBADF`, null `buf`/negative `offset` => `EINVAL`, else `ENOSYS`.
- **Dependencies/integration:** Exports `__pread`/`pread` aliases.
- **Risks/study notes:** Validation behavior may be relied on in tests even when syscall absent.

### `sources/base-system/glibc/posix/pread64.c`
- **Purpose:** Stub `pread64` analog.
- **Key symbols/config:** Same validation logic with `off64_t`; hidden def for `__pread64`.
- **Dependencies/integration:** Large-file API surface.
- **Risks/study notes:** Same stub caveats; must align with `pread` semantics.

### `sources/base-system/glibc/posix/pwrite.c`
- **Purpose:** Stub `pwrite` with input validation.
- **Key symbols/config:** Mirrors `pread` checks; returns `ENOSYS` for unimplemented backend.
- **Dependencies/integration:** Exports `__pwrite`/`pwrite`.
- **Risks/study notes:** Same consistency concerns as `pread`.

### `sources/base-system/glibc/posix/pwrite64.c`
- **Purpose:** Stub `pwrite64`.
- **Key symbols/config:** `off64_t` version; hidden def for `__pwrite64`.
- **Dependencies/integration:** LFS write API placeholder.
- **Risks/study notes:** Must be replaced with real sysdeps implementation.

### `sources/base-system/glibc/posix/re_comp.h`
- **Purpose:** Compatibility wrapper header for historical `re_comp.h` name.
- **Key symbols/config:** Simply includes `<regex.h>`.
- **Dependencies/integration:** XPG compatibility surface.
- **Risks/study notes:** No logic; only naming compatibility.

