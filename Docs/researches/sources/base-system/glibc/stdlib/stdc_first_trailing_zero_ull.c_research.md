# Research: sources/base-system/glibc/stdlib/stdc_first_trailing_zero_ull.c

Source group: `group-002600-c5def3f5cbef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdlib/gmp.h`
- **Purpose:** Core GMP public header embedded in glibc `stdlib`: defines multiprecision integer/rational/float types and declares `mpz/mpq/mpf/mpn` APIs.
- **Important symbols/config:** `mp_limb_t` width switches (`_SHORT_LIMB`, `_LONG_LONG_LIMB`), ABI structs (`__mpz_struct`, `__mpq_struct`, `__mpf_struct`), compatibility/prototype macros (`_PROTO`, `__MPN`), GCC optimizations (`mpz_cmp_ui` macro rewrites), version macros (`__GNU_MP_VERSION`).
- **Dependencies/integration:** Includes `<features.h>`, optional stdio-dependent declarations, glibc visibility via `_ATTRIBUTE_HIDDEN`; consumed by GMP-style low-level source (`mul.c`, `mod_1.c`, shifts, etc.).
- **Risks/study notes:** Heavy macro indirection and inline routines can affect symbol resolution/debugging; low-level `mpn_*` have strict overlap/size preconditions; compatibility aliases preserve old API semantics.

### `sources/base-system/glibc/stdlib/grouping.c`
- **Purpose:** Implements grouped-number prefix validation for locale-aware numeric parsing/formatting.
- **Important symbols/config:** `__correctly_grouped_prefixmb` / `__correctly_grouped_prefixwc`, `USE_WIDE_CHAR` dual build path, grouping rule handling including `CHAR_MAX` “no further separators”.
- **Dependencies/integration:** Uses `grouping.h`, `memcmp`/`strlen` or wide-char comparison; reused by callers needing maximal valid numeric prefix.
- **Risks/study notes:** Pointer arithmetic is subtle; behavior depends on locale grouping bytes and separator length; easy place for off-by-one mistakes when modifying.

### `sources/base-system/glibc/stdlib/grouping.h`
- **Purpose:** Internal declarations for grouping prefix validators.
- **Important symbols/config:** Hidden prototypes for MB and WC variants with `attribute_hidden`.
- **Dependencies/integration:** Shared by narrow/wide implementations and internal consumers.
- **Risks/study notes:** Internal ABI only; signature changes ripple into locale parsing code.

### `sources/base-system/glibc/stdlib/groupingwc.c`
- **Purpose:** Builds wide-char specialization of `grouping.c`.
- **Important symbols/config:** `#define USE_WIDE_CHAR 1` then includes shared C source.
- **Dependencies/integration:** Compile-time template instantiation approach.
- **Risks/study notes:** Shared-source pattern requires careful macro hygiene.

### `sources/base-system/glibc/stdlib/inlines.c`
- **Purpose:** Forces emission of GMP inline routines as real functions.
- **Important symbols/config:** `_FORCE_INLINES`, empty `_EXTERN_INLINE`, include `<gmp.h>`.
- **Dependencies/integration:** Ensures linkable out-of-line symbols for inline `mpn_*`.
- **Risks/study notes:** Sensitive to compiler inline semantics and macro ordering.

### `sources/base-system/glibc/stdlib/inttypes.h`
- **Purpose:** glibc `<inttypes.h>` implementation: format/scan macros and `intmax` conversion APIs.
- **Important symbols/config:** `PRI*`/`SCN*` families, C23 binary format additions (`PRIb*`, `SCNb*`), `imaxdiv_t`, redirects to `__isoc23_*` when `C23_STRTOL`.
- **Dependencies/integration:** Includes `<stdint.h>`, `<features.h>`, optional locale/wchar paths; used by user code and libc itself.
- **Risks/study notes:** ABI/API behavior changes by feature-test macros; width-prefix logic tied to `__WORDSIZE`.

### `sources/base-system/glibc/stdlib/isomac.c`
- **Purpose:** Test utility to detect non-ISO macro pollution in headers.
- **Important symbols/config:** Header allow-lists (`header`, `prefix`, `suffix`, `macros`), compiler invocation template with `-dM`.
- **Dependencies/integration:** Uses shell/system calls, temp file, parses preprocessor output; test-suite style tool, not runtime libc.
- **Risks/study notes:** Heuristic and legacy; false positives/negatives possible; command-string construction assumes trusted inputs.

### `sources/base-system/glibc/stdlib/jrand48.c`
- **Purpose:** Non-reentrant `jrand48` wrapper.
- **Important symbols/config:** Calls `__jrand48_r` with global `__libc_drand48_data`.
- **Dependencies/integration:** Part of `drand48` family API surface.
- **Risks/study notes:** Uses shared global state (thread contention semantics depend on underlying implementation).

### `sources/base-system/glibc/stdlib/jrand48_r.c`
- **Purpose:** Reentrant signed 31-bit/32-bit `jrand48_r` computation.
- **Important symbols/config:** `__jrand48_r`, `__drand48_iterate`, composition from `xsubi[2:1]`, `weak_alias`.
- **Dependencies/integration:** Core worker for both `jrand48_r` and wrapper `jrand48`.
- **Risks/study notes:** Depends on `unsigned short` width assumptions and iterator correctness.

### `sources/base-system/glibc/stdlib/l64a.c`
- **Purpose:** Encodes low 32 bits of integer into historical base-64 text (`l64a`).
- **Important symbols/config:** `conv_table[64]`, static return buffer `result[7]`.
- **Dependencies/integration:** Standalone stdlib conversion function.
- **Risks/study notes:** Not thread-safe due to static buffer; returns empty string for zero by spec.

### `sources/base-system/glibc/stdlib/labs.c`
- **Purpose:** `labs` absolute value implementation.
- **Important symbols/config:** Simple ternary on `long int`.
- **Dependencies/integration:** Standard C math/stdlib primitive.
- **Risks/study notes:** `LONG_MIN` negation overflow is UB in C semantics.

### `sources/base-system/glibc/stdlib/lcong48.c`
- **Purpose:** Non-reentrant `lcong48` wrapper.
- **Important symbols/config:** Delegates to `__lcong48_r` and global state.
- **Dependencies/integration:** `drand48` parameter configuration API.
- **Risks/study notes:** Global state mutation affects all non-`_r` callers.

### `sources/base-system/glibc/stdlib/lcong48_r.c`
- **Purpose:** Reentrant `lcong48_r` parameter install.
- **Important symbols/config:** Copies `param[0..2]` into state, builds 48-bit multiplier `__a` from `param[3..5]`, sets increment `__c`.
- **Dependencies/integration:** Used by wrappers and custom PRNG setup.
- **Risks/study notes:** No validation of parameter quality; caller can select poor generator constants.

### `sources/base-system/glibc/stdlib/ldbl2mpn.c`
- **Purpose:** Placeholder source.
- **Important symbols/config:** Empty comment only.
- **Dependencies/integration:** Built only when long-double support path needs it.
- **Risks/study notes:** Indicates architecture/config split; functionality elsewhere.

### `sources/base-system/glibc/stdlib/ldiv.c`
- **Purpose:** `ldiv` quotient/remainder pair.
- **Important symbols/config:** Populates `ldiv_t` with `/` and `%`.
- **Dependencies/integration:** Standard stdlib numeric helper.
- **Risks/study notes:** Division-by-zero behavior delegated to C runtime/CPU trap semantics.

### `sources/base-system/glibc/stdlib/llabs.c`
- **Purpose:** `llabs` absolute value.
- **Important symbols/config:** Ternary for `long long`.
- **Dependencies/integration:** C99 integer utility.
- **Risks/study notes:** `LLONG_MIN` negation overflow UB.

### `sources/base-system/glibc/stdlib/lldiv.c`
- **Purpose:** `lldiv` quotient/remainder for `long long`.
- **Important symbols/config:** Returns `lldiv_t`.
- **Dependencies/integration:** Standard C99 API.
- **Risks/study notes:** Division-by-zero not checked.

### `sources/base-system/glibc/stdlib/lrand48.c`
- **Purpose:** Non-reentrant positive `lrand48`.
- **Important symbols/config:** Calls `__nrand48_r` on global state.
- **Dependencies/integration:** `drand48` family top-level API.
- **Risks/study notes:** Shared mutable state.

### `sources/base-system/glibc/stdlib/lrand48_r.c`
- **Purpose:** Reentrant `lrand48_r`.
- **Important symbols/config:** Null-checks `buffer`, dispatches to `__nrand48_r`, hidden def.
- **Dependencies/integration:** Thread-friendly API entry.
- **Risks/study notes:** Returns `-1` for invalid args; no `errno` set here.

### `sources/base-system/glibc/stdlib/lshift.c`
- **Purpose:** GMP low-level left shift (`mpn_lshift`) over limb arrays.
- **Important symbols/config:** Requires `0 < cnt < BITS_PER_MP_LIMB`; returns carry-out bits.
- **Dependencies/integration:** Uses GMP internals (`gmp-impl.h` macros/types).
- **Risks/study notes:** Overlap allowed only for `wp >= up`; loop/index arithmetic is performance-critical.

### `sources/base-system/glibc/stdlib/makecontext.c`
- **Purpose:** Stub `makecontext` implementation in this build.
- **Important symbols/config:** Sets `errno=ENOSYS`, emits `stub_warning`.
- **Dependencies/integration:** Placeholder for platforms lacking ucontext backend.
- **Risks/study notes:** Runtime callers get unimplemented behavior; portability trap.

### `sources/base-system/glibc/stdlib/mblen.c`
- **Purpose:** Legacy `mblen` wrapper around restartable conversion.
- **Important symbols/config:** Static `mbstate_t state`; `s==NULL` checks stateful encoding via `gconv`.
- **Dependencies/integration:** Uses `__mbrtowc`, locale conversion tables.
- **Risks/study notes:** Legacy semantics fold `-1/-2` to `-1`; shared static state means thread/interop caveats.

### `sources/base-system/glibc/stdlib/mbstowcs.c`
- **Purpose:** Converts multibyte string to wide string.
- **Important symbols/config:** Local zeroed `mbstate_t`, calls `__mbsrtowcs`.
- **Dependencies/integration:** Thin standardized wrapper.
- **Risks/study notes:** Locale-dependent; `(size_t)-1` on invalid sequences.

### `sources/base-system/glibc/stdlib/mbtowc.c`
- **Purpose:** Legacy non-restartable multibyte-to-wide conversion.
- **Important symbols/config:** Static conversion state; stateful-encoding query on `s==NULL`.
- **Dependencies/integration:** Built atop `__mbrtowc` and gconv metadata.
- **Risks/study notes:** Interface explicitly discouraged in source comment; shared state is fragile in threaded code.

### `sources/base-system/glibc/stdlib/memalignment.c`
- **Purpose:** Returns lowest set bit of pointer value (alignment factor).
- **Important symbols/config:** `return i & -i`.
- **Dependencies/integration:** Small utility in stdlib internals.
- **Risks/study notes:** For null pointer input returns 0; assumes two’s-complement arithmetic.

### `sources/base-system/glibc/stdlib/mod_1.c`
- **Purpose:** GMP `mpn_mod_1` single-limb remainder for large dividend.
- **Important symbols/config:** Chooses pre-inversion vs direct division path via `UMUL_TIME/UDIV_TIME`; normalization with `stdc_leading_zeros`.
- **Dependencies/integration:** Heavy use of `gmp-impl.h` division macros (`udiv_qrnnd`, `_preinv`).
- **Risks/study notes:** Highly architecture-sensitive; correctness depends on macro contracts and limb normalization.

### `sources/base-system/glibc/stdlib/monetary.h`
- **Purpose:** Public declarations for monetary formatting (`strfmon`).
- **Important symbols/config:** `strfmon`, `strfmon_l`, access/format attributes, long-double compatibility include.
- **Dependencies/integration:** Locale APIs and `features.h` gating (`__USE_XOPEN2K8`).
- **Risks/study notes:** Variadic format function; misuse can cause runtime formatting faults.

### `sources/base-system/glibc/stdlib/mpn2dbl.c`
- **Purpose:** Placeholder for constructing `double` from mpn fraction/exponent.
- **Important symbols/config:** `__mpn_construct_double` with `#error` unimplemented.
- **Dependencies/integration:** Requires arch-specific implementation elsewhere.
- **Risks/study notes:** Build must supply alternate file for active target.

### `sources/base-system/glibc/stdlib/mpn2flt.c`
- **Purpose:** Placeholder for constructing `float` from mpn data.
- **Important symbols/config:** `__mpn_construct_float` with `#error`.
- **Dependencies/integration:** Same architecture hook pattern as `mpn2dbl.c`.
- **Risks/study notes:** Missing implementation is a hard compile-time failure.

### `sources/base-system/glibc/stdlib/mpn2ldbl.c`
- **Purpose:** Placeholder for long-double mpn conversion.
- **Important symbols/config:** Empty.
- **Dependencies/integration:** Enabled only on ldbl-support configurations.
- **Risks/study notes:** Indicates split per floating ABI.

### `sources/base-system/glibc/stdlib/mrand48.c`
- **Purpose:** Non-reentrant signed `mrand48`.
- **Important symbols/config:** Calls `__jrand48_r` with global state.
- **Dependencies/integration:** `drand48` wrapper.
- **Risks/study notes:** Global state mutation/sharedness.

### `sources/base-system/glibc/stdlib/mrand48_r.c`
- **Purpose:** Reentrant `mrand48_r`.
- **Important symbols/config:** Validates `buffer`, calls `__jrand48_r`.
- **Dependencies/integration:** `_r` API front end.
- **Risks/study notes:** Minimal validation only.

### `sources/base-system/glibc/stdlib/mul.c`
- **Purpose:** GMP `mpn_mul` for unequal-size limb multiplication.
- **Important symbols/config:** Basecase schoolbook path, `KARATSUBA_THRESHOLD`, recursive `MPN_MUL_N_RECURSE`, temp alloc macros.
- **Dependencies/integration:** Core arithmetic primitive used broadly in big-int operations.
- **Risks/study notes:** Destination/input overlap forbidden; threshold tuning impacts performance significantly.

### `sources/base-system/glibc/stdlib/mul_1.c`
- **Purpose:** GMP multiply limb vector by one limb.
- **Important symbols/config:** `umul_ppmm`, negative-index loop optimization.
- **Dependencies/integration:** Fundamental helper called by higher-level multiply routines.
- **Risks/study notes:** Tight loop correctness and carry handling are critical.

### `sources/base-system/glibc/stdlib/mul_n.c`
- **Purpose:** GMP equal-size multiplication/squaring (`mpn_mul_n`) with Karatsuba recursion plus basecases.
- **Important symbols/config:** `impn_mul_n_basecase`, `impn_mul_n`, `impn_sqr_n`, `KARATSUBA_THRESHOLD`, recursive macros.
- **Dependencies/integration:** Key engine for big multiplication and square optimizations.
- **Risks/study notes:** Complex carry/alias logic; odd-size handling is special-cased and easy to regress.

### `sources/base-system/glibc/stdlib/nrand48.c`
- **Purpose:** Non-reentrant positive `nrand48`.
- **Important symbols/config:** Calls `__nrand48_r` with global drand48 state.
- **Dependencies/integration:** Legacy PRNG API.
- **Risks/study notes:** Global-state behavior.

### `sources/base-system/glibc/stdlib/nrand48_r.c`
- **Purpose:** Reentrant `nrand48_r` state step and result extraction.
- **Important symbols/config:** Uses `__drand48_iterate`; result extraction depends on `sizeof(unsigned short)==2`.
- **Dependencies/integration:** Shared worker for `lrand48`/`nrand48`.
- **Risks/study notes:** Portability branch for unusual short widths.

### `sources/base-system/glibc/stdlib/old_atexit.c`
- **Purpose:** Compatibility wrapper exporting old `atexit` symbol version.
- **Important symbols/config:** `SHLIB_COMPAT`, includes `atexit.c` under renamed symbol, `compat_symbol`.
- **Dependencies/integration:** Symbol-versioning layer for ABI continuity.
- **Risks/study notes:** Version-script/symbol handling must stay aligned with release ABI policy.

### `sources/base-system/glibc/stdlib/on_exit.c`
- **Purpose:** Registers `on_exit` handlers.
- **Important symbols/config:** `__on_exit`, lock on `__exit_funcs_lock`, `PTR_MANGLE` for stored function pointer, `weak_alias`.
- **Dependencies/integration:** Integrates with internal exit handler list in `exit.h`.
- **Risks/study notes:** Security hardening relies on pointer mangling; registration failure returns `-1`.

### `sources/base-system/glibc/stdlib/putenv.c`
- **Purpose:** Implements `putenv` using provided `"NAME=VALUE"` buffer directly.
- **Important symbols/config:** Splits name at `'='`, uses `__add_to_environ(name,NULL,string,1)`, unsets variable when no `'='`.
- **Dependencies/integration:** Works with `setenv.c` environment backend.
- **Risks/study notes:** Caller-owned string lifetime matters; non-libc branch allocates temp name buffer.

### `sources/base-system/glibc/stdlib/qsort.c`
- **Purpose:** Main sorting implementation for `qsort`/`qsort_r`.
- **Important symbols/config:** Hybrid strategy: mergesort (stack/heap temp buffer), indirect sort for large element size, heapsort fallback on malloc failure; optimized swap paths (`SWAP_WORDS_32/64`).
- **Dependencies/integration:** Uses `__compar_d_fn_t`, `pthread_cleanup_*`, `__memswap`.
- **Risks/study notes:** Comparator misbehavior (non-transitive) still undefined territory; allocation fallback guarantees progress but may change stability/perf characteristics.

### `sources/base-system/glibc/stdlib/quick_exit.c`
- **Purpose:** Implements `quick_exit` with versioned behavior.
- **Important symbols/config:** `__new_quick_exit` (no TLS destructors, GLIBC_2.24), compat `__old_quick_exit` (runs TLS destructors).
- **Dependencies/integration:** Calls `__run_exit_handlers` with `__quick_exit_funcs`.
- **Risks/study notes:** Symbol-version differences can affect legacy binaries’ shutdown semantics.

### `sources/base-system/glibc/stdlib/rand.c`
- **Purpose:** `rand` wrapper.
- **Important symbols/config:** Returns `(int)__random()`.
- **Dependencies/integration:** Bridges ISO `rand` to BSD/glibc random core.
- **Risks/study notes:** Not cryptographic; quality tracks `random()` implementation.

### `sources/base-system/glibc/stdlib/rand_r.c`
- **Purpose:** POSIX reentrant `rand_r` LCG.
- **Important symbols/config:** Triple-step LCG with constants `1103515245`, `12345`, bit extraction.
- **Dependencies/integration:** Independent from `random_r`; state is caller-provided seed.
- **Risks/study notes:** Weak statistical quality and predictable output.

### `sources/base-system/glibc/stdlib/random.c`
- **Purpose:** Global-state `random`/`srandom`/`initstate`/`setstate` front-end with locking.
- **Important symbols/config:** Preinitialized TYPE_3 state (`randtbl`), `unsafe_state`, `__libc_lock`, `SINGLE_THREAD_P` fast path.
- **Dependencies/integration:** Delegates algorithmic work to `_r` variants in `random_r.c`.
- **Risks/study notes:** Global shared state; lock correctness critical for thread safety.

### `sources/base-system/glibc/stdlib/random_r.c`
- **Purpose:** Reentrant random-state engine and state management.
- **Important symbols/config:** RNG types `TYPE_0..TYPE_4`, polynomial metadata, `__srandom_r`, `__initstate_r`, `__setstate_r`, `__random_r`, safe `read_state/write_state` via `memcpy`.
- **Dependencies/integration:** Backend for both reentrant APIs and global wrappers.
- **Risks/study notes:** State format encoding (`state[-1]`) is ABI-sensitive; invalid args set `EINVAL`.

### `sources/base-system/glibc/stdlib/rpmatch.c`
- **Purpose:** Locale-aware yes/no response matcher.
- **Important symbols/config:** Caches compiled regex for `YESEXPR` and `NOEXPR`, helper `try`.
- **Dependencies/integration:** Uses `nl_langinfo`, regex engine (`__regcomp`, `__regexec`, `__regfree`).
- **Risks/study notes:** Static cached regex/state not explicitly synchronized; depends on locale object/pattern pointer stability.

### `sources/base-system/glibc/stdlib/rshift.c`
- **Purpose:** GMP right-shift (`mpn_rshift`) on limb arrays.
- **Important symbols/config:** Returns bits shifted out, asserts nonzero `usize/cnt`.
- **Dependencies/integration:** GMP low-level arithmetic helper.
- **Risks/study notes:** Overlap contract opposite of lshift (`wp <= up`); shift/loop indexing must remain exact.

### `sources/base-system/glibc/stdlib/secure-getenv.c`
- **Purpose:** Safe getenv variant for privileged contexts.
- **Important symbols/config:** `__libc_secure_getenv` returns `NULL` when `__libc_enable_secure`.
- **Dependencies/integration:** Exported as `secure_getenv`; compatibility alias `__secure_getenv`.
- **Risks/study notes:** Security-critical gate; misuse of plain `getenv` in privileged code remains risky.

### `sources/base-system/glibc/stdlib/seed48.c`
- **Purpose:** Non-reentrant `seed48` wrapper.
- **Important symbols/config:** Calls `__seed48_r`; returns previous seed `__old_x`.
- **Dependencies/integration:** Part of 48-bit PRNG API.
- **Risks/study notes:** Global state interaction.

### `sources/base-system/glibc/stdlib/seed48_r.c`
- **Purpose:** Reentrant seed replacement for `drand48` state.
- **Important symbols/config:** Saves old seed, sets new seed and default LCG params (`a=0x5deece66d`, `c=0xb`), marks initialized.
- **Dependencies/integration:** Core used by both `_r` and non-`_r` forms.
- **Risks/study notes:** Predictable LCG state; not secure randomness.

### `sources/base-system/glibc/stdlib/setcontext.c`
- **Purpose:** Stub `setcontext`.
- **Important symbols/config:** `errno=ENOSYS`, returns `-1`, `stub_warning`.
- **Dependencies/integration:** Placeholder for targets without backend.
- **Risks/study notes:** Runtime unavailability may break software expecting ucontext support.

### `sources/base-system/glibc/stdlib/setenv.c`
- **Purpose:** Environment mutation core (`setenv`, `unsetenv`, `clearenv`, internal add helper).
- **Important symbols/config:** Locking (`envlock`), dynamic managed arrays (`__environ_array_list`), atomic publication (`atomic_store_release`), value dedup tree (`tsearch`) in glibc.
- **Dependencies/integration:** Works with `setenv.h` structures, used by `putenv`/`getenv` ecosystem.
- **Risks/study notes:** Concurrency semantics are subtle and security-sensitive; environment pointer replacement and legacy app behavior (`free(environ)`) are explicitly mitigated but still hazardous.

### `sources/base-system/glibc/stdlib/setenv.h`
- **Purpose:** Internal declarations for environment backend data structures and helpers.
- **Important symbols/config:** `struct environ_array`, `__environ_is_from_array_list`, `environ_counter`, `__add_to_environ`.
- **Dependencies/integration:** Shared by setenv/getenv implementation files.
- **Risks/study notes:** Typo in comment (`combines`) vs impl parameter (`combined`) is documentation-only but worth noting when cross-reading.

### `sources/base-system/glibc/stdlib/srand48.c`
- **Purpose:** Non-reentrant seed initialization for 48-bit PRNG.
- **Important symbols/config:** Wrapper to `__srand48_r` with global state.
- **Dependencies/integration:** API front for `drand48` family.
- **Risks/study notes:** Shared state side effects.

### `sources/base-system/glibc/stdlib/srand48_r.c`
- **Purpose:** Reentrant `srand48_r`.
- **Important symbols/config:** Masks seed to 32 bits on wide `long`, installs default 48-bit LCG parameters.
- **Dependencies/integration:** Base seed routine for `_r` and wrapper call paths.
- **Risks/study notes:** Standards-driven truncation can surprise on LP64; not cryptographically secure.

### `sources/base-system/glibc/stdlib/stdbit.h`
- **Purpose:** C23 `<stdbit.h>` implementation with type-specific and generic bit utilities.
- **Important symbols/config:** Endianness macros, `stdc_*` APIs (leading/trailing counts, first-bit search, popcount-like ops, bit width/floor/ceil), builtin-based fast macros with fallback externs.
- **Dependencies/integration:** Uses compiler builtins, integer-width headers, feature checks; consumed by libc and user code.
- **Risks/study notes:** Macro-heavy and type-generic behavior is compiler/version sensitive; out-of-line wrapper files ensure symbols exist even when macros inline-expand.

### `sources/base-system/glibc/stdlib/stdc_bit_ceil_uc.c`
- **Purpose:** Out-of-line symbol for `stdc_bit_ceil_uc`.
- **Key points:** Parenthesized function name avoids macro recursion in declaration; body forwards to macro/inlined implementation.
- **Integration/risk:** ABI symbol anchor; depends on `<stdbit.h>` macro correctness.

### `sources/base-system/glibc/stdlib/stdc_bit_ceil_ui.c`
- Same pattern as above for `unsigned int` variant.

### `sources/base-system/glibc/stdlib/stdc_bit_ceil_ul.c`
- Same pattern as above for `unsigned long` variant.

### `sources/base-system/glibc/stdlib/stdc_bit_ceil_ull.c`
- Same pattern as above for `unsigned long long` variant.

### `sources/base-system/glibc/stdlib/stdc_bit_ceil_us.c`
- Same pattern as above for `unsigned short` variant.

### `sources/base-system/glibc/stdlib/stdc_bit_floor_uc.c`
- Out-of-line ABI wrapper for `stdc_bit_floor_uc`; forwards to header implementation; depends on macro/builtin path in `<stdbit.h>`.

### `sources/base-system/glibc/stdlib/stdc_bit_floor_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_bit_floor_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_bit_floor_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_bit_floor_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_bit_width_uc.c`
- Out-of-line symbol for `stdc_bit_width_uc`; thin forwarder; ABI stabilization role.

### `sources/base-system/glibc/stdlib/stdc_bit_width_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_bit_width_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_bit_width_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_bit_width_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_count_ones_uc.c`
- Out-of-line wrapper for `stdc_count_ones_uc`; forwards to macro/inlined body from `<stdbit.h>`.

### `sources/base-system/glibc/stdlib/stdc_count_ones_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_count_ones_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_count_ones_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_count_ones_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_count_zeros_uc.c`
- Out-of-line wrapper for `stdc_count_zeros_uc`; ABI symbol provider.

### `sources/base-system/glibc/stdlib/stdc_count_zeros_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_count_zeros_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_count_zeros_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_count_zeros_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_first_leading_one_uc.c`
- Out-of-line wrapper for `stdc_first_leading_one_uc`; forwards to `<stdbit.h>` implementation.

### `sources/base-system/glibc/stdlib/stdc_first_leading_one_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_first_leading_one_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_first_leading_one_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_first_leading_one_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_first_leading_zero_uc.c`
- Out-of-line wrapper for `stdc_first_leading_zero_uc`; ABI-export glue.

### `sources/base-system/glibc/stdlib/stdc_first_leading_zero_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_first_leading_zero_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_first_leading_zero_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_first_leading_zero_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_one_uc.c`
- Out-of-line wrapper for `stdc_first_trailing_one_uc`; delegates to macro/inlined logic.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_one_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_one_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_one_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_one_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_zero_uc.c`
- Out-of-line wrapper for `stdc_first_trailing_zero_uc`; ABI glue.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_zero_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_zero_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_zero_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_first_trailing_zero_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_has_single_bit_uc.c`
- Out-of-line wrapper for `stdc_has_single_bit_uc`; returns `_Bool`; symbol export for C23 API.

### `sources/base-system/glibc/stdlib/stdc_has_single_bit_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_has_single_bit_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_has_single_bit_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_has_single_bit_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_leading_ones_uc.c`
- Out-of-line wrapper for `stdc_leading_ones_uc`; forwards to header path.

### `sources/base-system/glibc/stdlib/stdc_leading_ones_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_leading_ones_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_leading_ones_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_leading_ones_us.c`
- Same wrapper pattern for `unsigned short`.

### `sources/base-system/glibc/stdlib/stdc_leading_zeros_uc.c`
- Out-of-line wrapper for `stdc_leading_zeros_uc`; delegates to macro/inlined implementation.

### `sources/base-system/glibc/stdlib/stdc_leading_zeros_ui.c`
- Same wrapper pattern for `unsigned int`.

### `sources/base-system/glibc/stdlib/stdc_leading_zeros_ul.c`
- Same wrapper pattern for `unsigned long`.

### `sources/base-system/glibc/stdlib/stdc_leading_zeros_ull.c`
- Same wrapper pattern for `unsigned long long`.

### `sources/base-system/glibc/stdlib/stdc_leading_zeros_us.c`
- Same wrapper pattern for `unsigned short`.

**Cross-file study note (for the `stdc_*` wrapper cluster):** these files are intentionally repetitive ABI shims; real behavior is centralized in [`stdbit.h`], so correctness/performance changes should be made there, while wrappers mainly guarantee linkable function symbols under macro-heavy C23 interfaces.

