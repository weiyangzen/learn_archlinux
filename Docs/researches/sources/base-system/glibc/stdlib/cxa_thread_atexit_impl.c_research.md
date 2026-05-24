# Research: sources/base-system/glibc/stdlib/cxa_thread_atexit_impl.c

Source group: `group-002599-270928b3e5ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdlib/Depend`
- **Purpose:** Declares build-order dependency on `localedata`.
- **Integration role:** Ensures locale data is available before stdlib pieces/tests that need locale-sensitive parsing/formatting.
- **Risk/study note:** Missing/incorrect dependency would mostly surface as locale test flakiness.

### `sources/base-system/glibc/stdlib/Makefile`
- **Purpose:** Central build/test manifest for glibc `stdlib` subdir.
- **Important symbols/config:** `headers`, `routines`, `static-only-routines` (`atexit`, `at_quick_exit`), `tests*` groups, `mpn-routines`, conditional additions via `build-shared`, `run-built-tests`, `have-GLIBC_2.42`, `have-cxx-thread_local`.
- **Dependencies:** Pulls `../Makeconfig`, `../Rules`, `../gen-locales.mk`; links tests with `$(shared-thread-library)`, `$(libm)`, and helper modules.
- **Integration role:** Wires exported APIs, hidden/internal objects, generated artifacts (`isomac`, `tst-putenvmod.so`), locale-driven test prerequisites, and per-file CFLAGS behavior.
- **Risks/study notes:** Large conditional matrix; symbol/version-gated tests and locale generation are common breakpoints across targets.

### `sources/base-system/glibc/stdlib/Versions`
- **Purpose:** Symbol version script for `libc` stdlib exports.
- **Important symbols/config:** Version blocks from `GLIBC_2.0` through `GLIBC_2.43`, `GLIBC_PRIVATE`, optional `FLOAT128_VERSION`; includes recent stdc bit APIs and new abs variants.
- **Dependencies:** Tied to ABI policy and `float128-abi.h`.
- **Integration role:** Preserves backward compatibility while adding newer interfaces (`arc4random*`, C23 `__isoc23_*`, `uabs` family).
- **Risks/study notes:** Version-tag mistakes are ABI breaks; private symbol leaks/renames can break loader/libstdc++ interactions.

### `sources/base-system/glibc/stdlib/a64l.c`
- **Purpose:** Implements `a64l` base-64-like string-to-long conversion (up to 6 chars).
- **Important symbols/config:** `a64l_table`, `TABLE_BASE`, `TABLE_SIZE`, sentinel `XX`, 6-bit packing loop.
- **Dependencies:** Only `stdlib.h`.
- **Integration role:** Legacy conversion API paired with `l64a`.
- **Risks/study notes:** Stops at first invalid char; behavior for non-table chars is early termination, not error reporting.

### `sources/base-system/glibc/stdlib/abort.c`
- **Purpose:** Implements robust process abort path.
- **Important symbols/config:** `__abort_msg`, AS-safe rwlock helpers (`__abort_lock_*`), fallback `ABORT_INSTRUCTION`, re-raise logic with `SIG_DFL`.
- **Dependencies:** signal internals, pthread internals, lock primitives, `_exit`.
- **Integration role:** Guarantees termination even when `SIGABRT` is ignored/handled/blocked; used by fatal paths.
- **Risks/study notes:** Signal/thread races are carefully managed; changes here are high-risk for deadlock or non-terminating aborts.

### `sources/base-system/glibc/stdlib/abs.c`
- **Purpose:** Implements `abs(int)`.
- **Important symbols/config:** `#undef abs` then branch `i < 0 ? -i : i`.
- **Dependencies:** `stdlib.h`.
- **Integration role:** Canonical C API definition backing headers/macros.
- **Risks/study notes:** `INT_MIN` overflow semantics remain per C integer overflow rules.

### `sources/base-system/glibc/stdlib/add_n.c`
- **Purpose:** GMP `mpn_add_n` limb-wise addition with carry.
- **Important symbols/config:** Negative-index loop trick; returns final carry.
- **Dependencies:** `gmp.h`, `gmp-impl.h`.
- **Integration role:** Core primitive used by multi-precision arithmetic in strtod/printf conversion paths.
- **Risks/study notes:** Pointer arithmetic and carry math are performance-critical and fragile.

### `sources/base-system/glibc/stdlib/addmul_1.c`
- **Purpose:** GMP `mpn_addmul_1`: multiply vector by one limb and accumulate.
- **Important symbols/config:** `umul_ppmm`, carry propagation, negative-index loop.
- **Dependencies:** GMP internals/macros.
- **Integration role:** Building block for division/multiplication in mpn decimal/binary conversion support.
- **Risks/study notes:** Overflow/carry correctness is critical; arch macro behavior matters.

### `sources/base-system/glibc/stdlib/alloca.h`
- **Purpose:** Public declaration/wrapper for stack allocation API.
- **Important symbols/config:** `alloca(size_t)` declaration, GCC macro to `__builtin_alloca`.
- **Dependencies:** `features.h`, `stddef.h`.
- **Integration role:** Header exported by stdlib headers list.
- **Risks/study notes:** `alloca` lifetime is caller-frame bound; misuse can cause stack exhaustion.

### `sources/base-system/glibc/stdlib/arc4random.c`
- **Purpose:** Implements `arc4random_buf` and `arc4random`.
- **Important symbols/config:** Primary entropy via `__getrandom_nocancel`; ENOSYS fallback to `/dev/random` readiness + `/dev/urandom`; fatal-on-failure policy.
- **Dependencies:** nocancel I/O/syscall helpers, poll/open/read/close, atomics.
- **Integration role:** glibc’s modern non-deterministic RNG API backend.
- **Risks/study notes:** Hard failure (`__libc_fatal`) on entropy path errors; behavior depends on kernel/syscall availability.

### `sources/base-system/glibc/stdlib/arc4random_uniform.c`
- **Purpose:** Bias-free bounded random generation.
- **Important symbols/config:** Fast power-of-two mask path; mask/rejection with entropy reuse from same 32-bit sample.
- **Dependencies:** `__arc4random`, `powerof2`, bit builtins.
- **Integration role:** High-level convenience API over `arc4random`.
- **Risks/study notes:** Correctness depends on rejection logic; avoids division/mod for performance.

### `sources/base-system/glibc/stdlib/at_quick_exit.c`
- **Purpose:** User-facing `at_quick_exit` wrapper.
- **Important symbols/config:** Delegates to `__cxa_at_quick_exit(func, __dso_handle)`.
- **Dependencies:** `exit.h`, DSO handle plumbing.
- **Integration role:** Registers quick-exit handlers with DSO ownership.
- **Risks/study notes:** Ordering/visibility governed by shared exit machinery.

### `sources/base-system/glibc/stdlib/atexit.c`
- **Purpose:** User-facing `atexit` wrapper.
- **Important symbols/config:** Calls `__cxa_atexit(func, NULL, __dso_handle)`.
- **Dependencies:** `exit.h`, DSO handle.
- **Integration role:** C API maps onto C++-ABI-compatible handler registry.
- **Risks/study notes:** Behavior tightly coupled to `__run_exit_handlers` concurrency semantics.

### `sources/base-system/glibc/stdlib/atof.c`
- **Purpose:** Implements `atof` via `strtod`.
- **Important symbols/config:** `strtod(nptr, NULL)`.
- **Dependencies:** `stdlib.h`.
- **Integration role:** Thin legacy convenience API.
- **Risks/study notes:** No error reporting beyond `strtod` side effects.

### `sources/base-system/glibc/stdlib/atoi.c`
- **Purpose:** Implements `atoi` via `strtol`.
- **Important symbols/config:** Cast from `strtol(...,10)`; `libc_hidden_def (atoi)`.
- **Dependencies:** `stdlib.h`.
- **Integration role:** Legacy integer parser.
- **Risks/study notes:** Truncation/overflow behavior is lossy vs `strtol` diagnostics.

### `sources/base-system/glibc/stdlib/atol.c`
- **Purpose:** Implements `atol` via `strtol`.
- **Important symbols/config:** Base-10 conversion with no endptr.
- **Dependencies:** `stdlib.h`.
- **Integration role:** Legacy API alias pattern.
- **Risks/study notes:** No robust error channel.

### `sources/base-system/glibc/stdlib/atoll.c`
- **Purpose:** Implements `atoll` via `strtoll`.
- **Important symbols/config:** Base-10 conversion with ignored tail.
- **Dependencies:** `stdlib.h`.
- **Integration role:** Legacy convenience API.
- **Risks/study notes:** Same silent-failure characteristics as `atoi` family.

### `sources/base-system/glibc/stdlib/bsearch.c`
- **Purpose:** Emits out-of-line `bsearch` definition from inline header template.
- **Important symbols/config:** Undefines `__extern_inline`, includes `<bits/stdlib-bsearch.h>`.
- **Dependencies:** stdlib bits header.
- **Integration role:** Ensures a real symbol exists even when inline forms are used in headers.
- **Risks/study notes:** Comparator contract violations remain caller risk.

### `sources/base-system/glibc/stdlib/bug-fmtmsg1.c`
- **Purpose:** Regression test for `fmtmsg` + `addseverity` behavior.
- **Important symbols/config:** Redirects `stderr` to `stdout`; exercises standard and custom severities.
- **Dependencies:** `fmtmsg.h`, test skeleton.
- **Integration role:** Validates formatting/severity registration paths.
- **Risks/study notes:** Output side effects suppressed intentionally for deterministic test harness behavior.

### `sources/base-system/glibc/stdlib/bug-getcontext.c`
- **Purpose:** Regression test (BZ 12420) for FP exception mask preservation across `getcontext`.
- **Important symbols/config:** `feenableexcept`, `fegetexcept`, `ucontext_t`.
- **Dependencies:** fenv, ucontext, test skeleton.
- **Integration role:** Ensures context save doesn’t clobber exception state.
- **Risks/study notes:** Skips when FP exception support absent.

### `sources/base-system/glibc/stdlib/bug-strtod.c`
- **Purpose:** Stress test for decimal parsing forms like `x000...000.000e-n`.
- **Important symbols/config:** Macro-generated tests over multiple `strto*` variants via `tst-strtod.h`.
- **Dependencies:** stdio/stdlib/string, shared test macros.
- **Integration role:** Guards against precision/regression bugs in parser normalization logic.
- **Risks/study notes:** Verbose output; uses equality checks that are sensitive to parsing corner cases.

### `sources/base-system/glibc/stdlib/bug-strtod2.c`
- **Purpose:** Tests case-insensitive `inf`/`infinity` parsing, especially Turkish locale behavior.
- **Important symbols/config:** Locale set to `tr_TR.UTF-8`; checks `endp` consumption and `isinf`.
- **Dependencies:** locale/math/test macros.
- **Integration role:** Protects locale/casing logic in floating parser.
- **Risks/study notes:** Locale availability required; test gracefully skips if locale missing.

### `sources/base-system/glibc/stdlib/canonicalize.c`
- **Purpose:** Implements `realpath`/`canonicalize_file_name` with symlink resolution and path normalization.
- **Important symbols/config:** `realpath_stk`, `scratch_buffer`, `MIN_ELOOP_THRESHOLD`, `suffix_requires_dir_check`, compat symbol `__old_realpath`.
- **Dependencies:** filesystem syscalls, gnulib portability macros, shlib compatibility layer.
- **Integration role:** Core pathname canonicalization used by stdlib API and compatibility ABIs.
- **Risks/study notes:** Complex buffer/symlink/state handling; high risk for subtle ENAMETOOLONG/ELOOP/ENOENT behavior regressions.

### `sources/base-system/glibc/stdlib/cmp.c`
- **Purpose:** GMP `mpn_cmp` limb-vector comparator.
- **Important symbols/config:** Reverse scan from most significant limb; returns {-1,0,1}.
- **Dependencies:** GMP internals.
- **Integration role:** Primitive used by division and conversion routines.
- **Risks/study notes:** Signed-overflow-avoidance comment is key; maintain branch semantics.

### `sources/base-system/glibc/stdlib/cxa_at_quick_exit.c`
- **Purpose:** Registers quick-exit handlers in C++ ABI form.
- **Important symbols/config:** `initial_quick`, `__quick_exit_funcs`, `__internal_atexit`.
- **Dependencies:** `exit.h`.
- **Integration role:** Backend for `at_quick_exit` and ABI symbol.
- **Risks/study notes:** Shared registry lock discipline must match `exit.c`/`cxa_finalize.c`.

### `sources/base-system/glibc/stdlib/cxa_atexit.c`
- **Purpose:** Implements `__cxa_atexit` and shared exit-function allocator.
- **Important symbols/config:** `__exit_funcs_lock`, `__new_exitfn`, pointer mangling, `__new_exitfn_called`.
- **Dependencies:** locks, `exit.h`, `pointer_guard.h`, `calloc`.
- **Integration role:** Central registration path for C atexit and C++ destructors.
- **Risks/study notes:** Concurrency/ABA assumptions and list reuse are subtle; null-handler assert is QoI safeguard.

### `sources/base-system/glibc/stdlib/cxa_finalize.c`
- **Purpose:** Executes/removes `__cxa_atexit` handlers, optionally filtered by DSO.
- **Important symbols/config:** reverse-order scan, `ef_free` marking, restart on `__new_exitfn_called` change, quick-exit handler cleanup, `UNREGISTER_ATFORK`.
- **Dependencies:** exit registry, loader/fork registration APIs, pointer demangling.
- **Integration role:** Called by runtime and dynamic loader during `dlclose`/termination.
- **Risks/study notes:** Heavy concurrency caveats documented; correctness depends on lock/unlock sequencing and flavor transitions.

### `sources/base-system/glibc/stdlib/cxa_thread_atexit_impl.c`
- **Purpose:** Registers and invokes thread-local C++ destructor callbacks.
- **Important symbols/config:** per-thread `dtor_list`, `lm_cache`, `l_tls_dtor_count` atomic inc/dec, detailed memory-ordering notes.
- **Dependencies:** loader internals (`ldsodefs.h`), pointer guard, TLS, allocator.
- **Integration role:** Bridges C++ `thread_local` destructors with loader unload safety.
- **Risks/study notes:** One of the most concurrency-sensitive files; MO choices (`relaxed`, `release`) are intentional for dlclose race safety.

### `sources/base-system/glibc/stdlib/dbl2mpn.c`
- **Purpose:** Declares `__mpn_extract_double` interface for float-to-mpn extraction.
- **Important symbols/config:** Placeholder `#error` for unsupported FP format.
- **Dependencies:** GMP internals.
- **Integration role:** Must be provided by format/arch-specific implementation elsewhere.
- **Risks/study notes:** If fallback compiles unexpectedly, build fails by design; indicates missing platform specialization.

### `sources/base-system/glibc/stdlib/div.c`
- **Purpose:** Implements standard `div`.
- **Important symbols/config:** Computes `quot` and `rem` via `/` and `%`.
- **Dependencies:** `stdlib.h`.
- **Integration role:** Basic arithmetic API.
- **Risks/study notes:** Division-by-zero/overflow semantics follow C/target behavior.

### `sources/base-system/glibc/stdlib/divmod_1.c`
- **Purpose:** GMP single-limb divisor division (`mpn_divmod_1`).
- **Important symbols/config:** Optional pre-inversion path based on `UDIV_TIME`/`UMUL_TIME`; normalization with `stdc_leading_zeros`; `udiv_qrnnd(_preinv)` usage.
- **Dependencies:** `stdbit.h`, GMP low-level macros.
- **Integration role:** Core backend for multi-precision division used by parser/formatter mpn code.
- **Risks/study notes:** Several architecture-tuned branches; incorrect normalization/preinverse logic can silently corrupt results.

### `sources/base-system/glibc/stdlib/divrem.c`
- **Purpose:** GMP multi-limb division with quotient+remainder (`mpn_divrem`).
- **Important symbols/config:** Special cases for divisor size 1/2, general Knuth-style loop for larger divisors, overlap precondition notes.
- **Dependencies:** `mpn_cmp`, `mpn_sub_n`, `mpn_add_n`, `mpn_submul_1`, low-level divide/multiply macros.
- **Integration role:** High-level mpn division primitive used by decimal conversion routines.
- **Risks/study notes:** Strict preconditions (normalized divisor, overlap constraints); hard to audit without test coverage.

### `sources/base-system/glibc/stdlib/drand48-iter.c`
- **Purpose:** Core LCG step for 48-bit `drand48` state.
- **Important symbols/config:** Global `__libc_drand48_data`, init constants `a=0x5deece66d`, `c=0xb`, 48-bit state packing.
- **Dependencies:** stdint/types.
- **Integration role:** Shared backend for reentrant/non-reentrant drand48 family.
- **Risks/study notes:** Not cryptographically secure; global state makes non-`_r` APIs non-thread-safe by design.

### `sources/base-system/glibc/stdlib/drand48.c`
- **Purpose:** Non-reentrant `drand48` wrapper.
- **Important symbols/config:** Uses global state and `__erand48_r`.
- **Dependencies:** `stdlib.h`, iterator backend.
- **Integration role:** Public legacy RNG API.
- **Risks/study notes:** Shared global state causes data races if unsynchronized across threads.

### `sources/base-system/glibc/stdlib/drand48_r.c`
- **Purpose:** Reentrant `drand48_r`.
- **Important symbols/config:** Forwards to `__erand48_r(buffer->__x, buffer, result)`.
- **Dependencies:** math/stdlib headers.
- **Integration role:** Thread-safe variant when caller manages state.
- **Risks/study notes:** Caller must initialize and preserve `struct drand48_data`.

### `sources/base-system/glibc/stdlib/erand48.c`
- **Purpose:** Non-reentrant `erand48` wrapper around reentrant backend.
- **Important symbols/config:** Uses caller state `xsubi` plus global parameter block.
- **Dependencies:** `stdlib.h`.
- **Integration role:** Legacy API compatibility.
- **Risks/study notes:** Uses global multiplier/increment state; not purely isolated.

### `sources/base-system/glibc/stdlib/erand48_r.c`
- **Purpose:** Reentrant floating conversion from 48-bit LCG state.
- **Important symbols/config:** Calls `__drand48_iterate`; assembles IEEE754 double fraction bits via `union ieee754_double`; returns `[0,1)`.
- **Dependencies:** ieee754 layout header and iterator.
- **Integration role:** Core numeric output path for drand48 family.
- **Risks/study notes:** Assumes specific double bitfield definitions from glibc internal headers.

### `sources/base-system/glibc/stdlib/errno.h`
- **Purpose:** Public `<errno.h>` API wrapper.
- **Important symbols/config:** `errno` macro via `__errno_location`, GNU extras `program_invocation_*`, `error_t`.
- **Dependencies:** `bits/errno.h`, feature macros.
- **Integration role:** Core error-reporting interface exported by stdlib headers list.
- **Risks/study notes:** Thread-local semantics hidden behind accessor; assembler include path intentionally minimal.

### `sources/base-system/glibc/stdlib/exit.c`
- **Purpose:** Implements `exit` and shared handler runner.
- **Important symbols/config:** `__run_exit_handlers`, recursive `__exit_lock`, `__exit_funcs_done`, handler flavors (`ef_on/ef_at/ef_cxa`), TLS destructor and stdio cleanup sequencing.
- **Dependencies:** `exit.h`, locks, pointer guard demangling, `_IO_cleanup`, `_exit`.
- **Integration role:** Central process termination path for C/C++ handlers.
- **Risks/study notes:** Recursion/concurrency handling is delicate; reorderings can break LIFO or cause double-calls.

### `sources/base-system/glibc/stdlib/exit.h`
- **Purpose:** Internal contract for exit/atexit infrastructure.
- **Important symbols/config:** `exit_function` union/flavor enum, list node size (`fns[32]`), globals (`__exit_funcs`, `__quick_exit_funcs`, locks/counters), prototypes.
- **Dependencies:** libc lock framework, stdint/bool.
- **Integration role:** Shared ABI between `atexit`, `cxa_*`, `exit`, `quick_exit` internals.
- **Risks/study notes:** Flavor value `ef_free == 0` is required; changing structure/layout impacts multiple core files.

### `sources/base-system/glibc/stdlib/fmtmsg.c`
- **Purpose:** Implements `fmtmsg`, severity registration, and cleanup.
- **Important symbols/config:** Global severity linked list, `MSGVERB`/`SEV_LEVEL` parsing in `init`, lock + cancellation-state handling, weak alias `addseverity`.
- **Dependencies:** stdio/syslog/wchar/locks/pthread cancellation internals.
- **Integration role:** POSIX message formatting API with runtime-configurable fields/severity strings.
- **Risks/study notes:** Global mutable list requires strict locking; env parsing accepts malformed input by falling back to “print all”.

### `sources/base-system/glibc/stdlib/fmtmsg.h`
- **Purpose:** Public declarations/constants for message classification and severity APIs.
- **Important symbols/config:** `MM_*` enums/macros, null argument macros, return code macros, `fmtmsg`/`addseverity` prototypes.
- **Dependencies:** `features.h`.
- **Integration role:** User-facing contract consumed by `fmtmsg.c` and tests.
- **Risks/study notes:** Dual enum+macro names preserve historical source compatibility.

### `sources/base-system/glibc/stdlib/fpioconst.c`
- **Purpose:** Stores precomputed multiprecision powers-of-10 constants.
- **Important symbols/config:** `__tens[]` tables for 32/64-bit limbs; optional extended range blocks; `_fpioconst_pow10` metadata.
- **Dependencies:** `fpioconst.h`, `gmp-mparam.h` limb geometry.
- **Integration role:** Accelerates and bounds strtod/strtof/strtold and `__printf_fp` conversions.
- **Risks/study notes:** Generated data correctness is critical; architecture-conditional tables must stay synchronized with generator and limb config.

### `sources/base-system/glibc/stdlib/fpioconst.h`
- **Purpose:** Defines conversion-constant interfaces and sizing policy.
- **Important symbols/config:** `*_MAX_10_EXP_LOG`, `FPIOCONST_HAVE_EXTENDED_RANGE`, `FPIOCONST_POW10_ARRAY_SIZE`, `struct mp_power`, `_FPIO_CONST_OFFSET`.
- **Dependencies:** float/math/gmp headers and float128 feature macros.
- **Integration role:** Shared compile-time policy for parser/formatter modules consuming pow10 tables.
- **Risks/study notes:** Comments note some values are overflow-detection critical (not just optimization hints).

### `sources/base-system/glibc/stdlib/gen-fpioconst.c`
- **Purpose:** Offline generator for `fpioconst.c` data fragments.
- **Important symbols/config:** Uses GMP `mpz_ui_pow_ui`, exports to 32/64-bit arrays, writes table metadata files.
- **Dependencies:** libgmp at generation time.
- **Integration role:** Maintains reproducible source constants rather than runtime computation.
- **Risks/study notes:** Tool output must be reviewed for deterministic formatting and ABI-neutral values.

### `sources/base-system/glibc/stdlib/gen-tst-strtod-round.c`
- **Purpose:** Generates `tst-strtod-round` expected data using MPFR high-precision rounding.
- **Important symbols/config:** `string_to_fp`, per-format rounding across multiple FP formats, overflow/underflow flag modeling, IBM long double special handling.
- **Dependencies:** MPFR and GNU extensions (`getline`, `basename`).
- **Integration role:** Produces authoritative test vectors for parser rounding correctness.
- **Risks/study notes:** Contains MPFR workaround logic; generator/runtime MPFR mismatch can affect golden outputs.

### `sources/base-system/glibc/stdlib/getcontext.c`
- **Purpose:** Stub fallback implementation.
- **Important symbols/config:** Always sets `errno=ENOSYS` and returns `-1`; `stub_warning`.
- **Dependencies:** `ucontext.h`, errno helper.
- **Integration role:** Placeholder when no arch-specific `getcontext` exists.
- **Risks/study notes:** Callers must handle ENOSYS portability path.

### `sources/base-system/glibc/stdlib/getentropy.c`
- **Purpose:** Stub fallback for `getentropy`.
- **Important symbols/config:** Returns `-1` with `ENOSYS`; `stub_warning`.
- **Dependencies:** `sys/random.h`.
- **Integration role:** Weak base when syscall/platform support is absent.
- **Risks/study notes:** Consumers expecting entropy must detect failure and fallback.

### `sources/base-system/glibc/stdlib/getenv.c`
- **Purpose:** Lock-free-ish `getenv` with concurrency tolerance against `unsetenv`.
- **Important symbols/config:** sequence counter `__environ_counter`, relaxed loads of `__environ` entries, retry logic with acquire fences and seqlock-style reasoning.
- **Dependencies:** atomics, `setenv.h`, string ops.
- **Integration role:** Hot-path environment lookup optimized for read-mostly access.
- **Risks/study notes:** Correctness argument is subtle and documented inline; `putenv` mutability is explicitly caller-synchronization-dependent.

### `sources/base-system/glibc/stdlib/getrandom.c`
- **Purpose:** Stub fallback for `getrandom`.
- **Important symbols/config:** `__getrandom` returns `-1/ENOSYS`, `weak_alias(getrandom)`, hidden def.
- **Dependencies:** `sys/random.h`.
- **Integration role:** Base symbol for platforms without syscall backend.
- **Risks/study notes:** Callers should expect partial/unsupported behavior depending on sysdeps override.

### `sources/base-system/glibc/stdlib/getsubopt.c`
- **Purpose:** Parses comma-separated suboptions with optional `key=value`.
- **Important symbols/config:** token matching loop, in-place NUL termination, returns token index or `-1`.
- **Dependencies:** string/memory helpers (`__strchrnul`, `memchr`, `strncmp`).
- **Integration role:** Utility API used by option parsers.
- **Risks/study notes:** Mutates input string; callers must pass writable buffer.

### `sources/base-system/glibc/stdlib/gmp-impl.h`
- **Purpose:** Internal GMP support header used by bundled mpn routines.
- **Important symbols/config:** temporary allocation macros (`TMP_ALLOC`), limb/vector macros (`MPN_COPY`, `MPN_ZERO`, normalize), low-level division helpers (`udiv_qrnnd_preinv*`), type/macro plumbing.
- **Dependencies:** `gmp-mparam.h`, arch config, allocator hooks, optional stack allocator.
- **Integration role:** Shared portability/performance substrate for mpn arithmetic used in stdlib float parsing/formatting.
- **Risks/study notes:** Macro-heavy and architecture-sensitive; small changes can have broad arithmetic correctness/perf impact.

