# Research: sources/base-system/glibc/sysdeps/generic/math-use-builtins-nearbyint.h

Source group: `group-002683-3ff647cc0461`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-barriers.h`
- **Purpose:** Compiler ordering barriers for floating-point expression evaluation around fenv-sensitive code.
- **Key symbols:** `math_opt_barrier(x)` (prevents later expression motion before barrier), `math_force_eval(x)` (forces evaluation and prevents motion after barrier).
- **Dependencies/integration:** GNU C statement-expr + inline asm memory operands; used by libm/fenv code paths that depend on precise exception/rounding sequencing.
- **Risks/study notes:** Non-portable GCC/Clang extensions; misuse can hide optimization bugs or fail on compilers without compatible asm semantics.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-nan-payload-double.h`
- **Purpose:** Set NaN payload bits for `double`.
- **Key symbols:** `SET_NAN_PAYLOAD(flt, mant)` writes `mantissa0/1` via `union ieee754_double`, only stores back if mantissa non-zero.
- **Dependencies/integration:** Requires IEEE-layout union definitions from other headers; consumed by type-generic math wrappers.
- **Risks/study notes:** Strictly tied to expected bitfield layout; zero-payload special-casing avoids clobbering signaling/quiet semantics unexpectedly.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-nan-payload-float.h`
- **Purpose:** Set NaN payload bits for `float`.
- **Key symbols:** `SET_NAN_PAYLOAD(flt, mant)` with `union ieee754_float` and `ieee_nan.mantissa`.
- **Dependencies/integration:** Same pattern as double variant; included by float math type macro layer.
- **Risks/study notes:** Layout/endianness assumptions are external; only writes back for non-zero mantissa.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-narrow-alias-float128.h`
- **Purpose:** `_Float128`-specific alias policy for narrowing-family libm symbols.
- **Key symbols:** `libm_alias_float32_float128`, `libm_alias_float64_float128`; behavior switches on `__HAVE_FLOAT64X_LONG_DOUBLE`.
- **Dependencies/integration:** Extends machinery from `math-narrow-alias.h`; emits `weak_alias` compatibility aliases.
- **Risks/study notes:** ABI-sensitive naming; wrong macro condition breaks symbol compatibility (`f64x`/`f128` alias graph).

### FILE: `sources/base-system/glibc/sysdeps/generic/math-narrow-alias.h`
- **Purpose:** Central macro framework for declaring weak aliases among float/double/long double/FloatN narrowing functions.
- **Key symbols:** `libm_alias_*` families, conditional branches on `NO_LONG_DOUBLE`, `__LONG_DOUBLE_MATH_OPTIONAL`, `__HAVE_FLOAT128`, `__HAVE_FLOAT64X_LONG_DOUBLE`.
- **Dependencies/integration:** Includes `<bits/floatn.h>`, `<bits/long-double.h>`, and `math-narrow-alias-float128.h`; used by libm function generators.
- **Risks/study notes:** High ABI risk area; alias mistakes cause missing symbols or wrong symbol version expectations across architectures.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-tests-arch.h`
- **Purpose:** Architecture-test hook defaults for runtime math tests.
- **Key symbols:** `INIT_ARCH_EXT`, `CHECK_ARCH_EXT` defined as no-ops.
- **Dependencies/integration:** Included by test harnesses; arch ports override to gate unsupported ISA paths.
- **Risks/study notes:** Generic defaults run everything; platform-specific tests must override to avoid false failures.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-tests-exceptions.h`
- **Purpose:** Default enablement of exception tests per FP type.
- **Key symbols:** `EXCEPTION_TESTS_{float,double,long_double,float128}` all `1`.
- **Dependencies/integration:** Consumed via `math-tests.h` type-generic dispatch.
- **Risks/study notes:** Ports with partial exception behavior need overrides; otherwise expected failures in CI.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-tests-rounding.h`
- **Purpose:** Default enablement of rounding-mode tests per FP type.
- **Key symbols:** `ROUNDING_TESTS_type(MODE)` all return `1`.
- **Dependencies/integration:** Used by test selection macros in `math-tests.h`.
- **Risks/study notes:** Assumes `fesetround` success is sufficient gate; arch oddities need override.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-tests-snan-cast.h`
- **Purpose:** Controls whether sNaN cast tests run.
- **Key symbols:** `SNAN_TESTS_TYPE_CAST 1`.
- **Dependencies/integration:** Included by generic math test config.
- **Risks/study notes:** Some hardware/toolchains quiet sNaN differently; may need arch override.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-tests-snan-payload.h`
- **Purpose:** Controls tests for preserving sNaN payload on quieting.
- **Key symbols:** `SNAN_TESTS_PRESERVE_PAYLOAD 1`.
- **Dependencies/integration:** Used by sNaN-focused test code.
- **Risks/study notes:** Payload preservation is ABI/ISA nuanced; docs already note zero/high-bit limitations.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-tests-snan.h`
- **Purpose:** Per-type enable flags for sNaN tests.
- **Key symbols:** `SNAN_TESTS_*` all `1`.
- **Dependencies/integration:** Queried through `SNAN_TESTS(x)` in `math-tests.h`.
- **Risks/study notes:** Broad default can over-test targets lacking true signaling semantics.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-tests-trap-force.h`
- **Purpose:** Declares whether explicitly setting exception flags forces traps.
- **Key symbols:** `EXCEPTION_SET_FORCES_TRAP 0`.
- **Dependencies/integration:** Trap tests consult this to skip impossible scenarios.
- **Risks/study notes:** Wrong value can invert pass/fail expectations for trap-enabled environments.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-tests-trap.h`
- **Purpose:** Declares trap enablement support policy.
- **Key symbols:** `EXCEPTION_ENABLE_SUPPORTED(EXCEPT)` defaults to float/double exception-test enablement.
- **Dependencies/integration:** Includes dependence on prior `EXCEPTION_TESTS_*` macros.
- **Risks/study notes:** Coarse generic predicate; real hardware may support subset of trap masks.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-tests.h`
- **Purpose:** Type-generic dispatch layer for math test config.
- **Key symbols:** `MATH_TESTS_TG`, `SNAN_TESTS(x)`, `ROUNDING_TESTS(TYPE,MODE)`, `EXCEPTION_TESTS(TYPE)`.
- **Dependencies/integration:** Pulls floatn feature macros, then includes all test-config headers.
- **Risks/study notes:** Dispatch by `sizeof` plus `_Float128` compatibility check; non-distinct type models can be subtle.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-type-macros-double.h`
- **Purpose:** Parameterization header for generating `double` libm variants.
- **Key symbols:** `M_*` constants/type/function suffix config, alias declaration macros, `__USE_WRAPPER_TEMPLATE`.
- **Dependencies/integration:** Includes `libm-alias-double.h`, `math-nan-payload-double.h`, then `math-type-macros.h`.
- **Risks/study notes:** Tied to SVID compatibility switch (`LIBM_SVID_COMPAT`); wrong setting alters wrapper/error semantics.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-type-macros-float.h`
- **Purpose:** `float` specialization of type-generic libm macro layer.
- **Key symbols:** `M_LIT(c##f)`, `M_SUF(c##f)`, `M_SET_RESTORE_ROUNDF`, float alias macros.
- **Dependencies/integration:** Includes `libm-alias-float.h`, float NaN payload header, then generic macro layer.
- **Risks/study notes:** No narrowing alias declaration by default; symbol exposure differs from double/ldouble variants.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-type-macros-float128.h`
- **Purpose:** `_Float128` specialization for libm generic templates.
- **Key symbols:** `M_LIT(__f128(c))`, `M_SUF(c##f128)`, fallback of `M_SET_RESTORE_ROUND` to `SET_RESTORE_ROUNDL`.
- **Dependencies/integration:** Includes `fenv_private.h`, `libm-alias-float128.h`, `math-nan-payload-float128.h`.
- **Risks/study notes:** Rounding helper availability varies by port; always enables wrapper templates (`__USE_WRAPPER_TEMPLATE 1`).

### FILE: `sources/base-system/glibc/sysdeps/generic/math-type-macros-ldouble.h`
- **Purpose:** `long double` specialization of libm type macro framework.
- **Key symbols:** `M_SUF(c##l)`, `M_SET_RESTORE_ROUNDL`, `declare_mgen_alias_narrow -> libm_alias_ldouble_narrow`.
- **Dependencies/integration:** Includes `libm-alias-ldouble.h`, ldouble NaN payload header, generic macro layer.
- **Risks/study notes:** Long-double ABI variations are large; this generic header expects arch-specific alias headers to handle compatibility.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-type-macros.h`
- **Purpose:** Core contract and shared helpers for generated libm implementations across FP types.
- **Key symbols:** compile-time required macro checks; `M_*` constants; helper function aliases; `declare_mgen_finite_alias*`.
- **Dependencies/integration:** includes `<float.h>` and `libm-alias-finite.h`; consumed by all type-specific headers.
- **Risks/study notes:** Central correctness point; missing macro definitions fail build by design. IBM long-double epsilon special-case is notable.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-ceil.h`
- **Purpose:** Default builtin-use policy for `ceil*`.
- **Key symbols:** `USE_CEIL*_BUILTIN` all `0`.
- **Dependencies/integration:** Included by `math-use-builtins.h`.
- **Risks/study notes:** Generic fallback avoids compiler builtin semantics differences.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-copysign.h`
- **Purpose:** Builtin-use policy for `copysign*`.
- **Key symbols:** float/double/ldouble builtins enabled; `_Float128` gated by `__GNUC_PREREQ(7,0)`.
- **Dependencies/integration:** Used by builtin-selection and alias suppression layer.
- **Risks/study notes:** Compiler-version gating avoids unsupported builtin calls.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-fabs.h`
- **Purpose:** Builtin policy note for `fabs*`.
- **Key symbols:** `USE_FABSL_BUILTIN 1` (others assumed elsewhere).
- **Dependencies/integration:** Read via `math-use-builtins.h`.
- **Risks/study notes:** Comment indicates generic code already assumes builtin support for other types.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-ffs.h`
- **Purpose:** Builtin policy for bit-scan `ffs`.
- **Key symbols:** `USE_FFS_BUILTIN`, `USE_FFSLL_BUILTIN` set `0`.
- **Dependencies/integration:** Included by aggregate builtin policy header.
- **Risks/study notes:** Keeps portable C fallback paths active.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-floor.h`
- **Purpose:** Builtin policy for `floor*`.
- **Key symbols:** all `USE_FLOOR*` set `0`.
- **Dependencies/integration:** Aggregate policy include.
- **Risks/study notes:** Prevents relying on compiler rounding semantics.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-fma.h`
- **Purpose:** Builtin policy for `fma*`.
- **Key symbols:** all `USE_FMA*` set `0`.
- **Dependencies/integration:** Aggregate policy include.
- **Risks/study notes:** FMA correctness/exception semantics vary; generic path prefers libc implementation.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-fmax.h`
- **Purpose:** Builtin policy for `fmax*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Included in aggregate builtin config.
- **Risks/study notes:** Avoids compiler NaN-handling discrepancies.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-fmin.h`
- **Purpose:** Builtin policy for `fmin*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate builtin config.
- **Risks/study notes:** Same NaN/exception consistency rationale as `fmax`.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-llrint.h`
- **Purpose:** Builtin policy for `llrint*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** Integer-conversion exception semantics are compiler-sensitive.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-llround.h`
- **Purpose:** Builtin policy for `llround*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** Keeps libc-defined rounding behavior authoritative.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-logb.h`
- **Purpose:** Builtin policy for `logb*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** `logb` edge-case handling (NaN/zero/inf) may differ across compilers.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-lrint.h`
- **Purpose:** Builtin policy for `lrint*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** Same conversion semantics caution as `llrint`.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-lround.h`
- **Purpose:** Builtin policy for `lround*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** Generic implementation keeps stable behavior across toolchains.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-nearbyint.h`
- **Purpose:** Builtin policy for `nearbyint*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** Rounding-mode and exception flags are sensitive; generic code path preferred.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-rint.h`
- **Purpose:** Builtin policy for `rint*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** Prevents compiler/libm mismatch in FE_INEXACT behavior.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-round.h`
- **Purpose:** Builtin policy for `round*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** Keeps ABI behavior consistent with glibc implementation.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-roundeven.h`
- **Purpose:** Builtin policy for `roundeven*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** Newer function; conservative default avoids compiler support gaps.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-sqrt.h`
- **Purpose:** Builtin policy for `sqrt*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config plus alias-suppression logic.
- **Risks/study notes:** If enabled on some ports, interacts with `NO_sqrt*_BUILTIN` remapping in aggregate header.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins-trunc.h`
- **Purpose:** Builtin policy for `trunc*`.
- **Key symbols:** all `0`.
- **Dependencies/integration:** Aggregate config include.
- **Risks/study notes:** Same portability rationale.

### FILE: `sources/base-system/glibc/sysdeps/generic/math-use-builtins.h`
- **Purpose:** Central include+policy layer selecting compiler builtins vs generic libm implementations.
- **Key symbols:** includes per-function `USE_*_BUILTIN`; defines `NO_*_BUILTIN` names to control internal alias optimization and clang behavior.
- **Dependencies/integration:** depends on `<features.h>` and all `math-use-builtins-*.h`; consumed by math headers/implementations.
- **Risks/study notes:** Wrong toggle can disable intended builtin expansion or break symbol indirection expectations.

### FILE: `sources/base-system/glibc/sysdeps/generic/math_ldbl.h`
- **Purpose:** Stub marker for long-double handling.
- **Key symbols:** empty header with note that distinct `long double` machines must override.
- **Dependencies/integration:** included by `math_private.h`.
- **Risks/study notes:** Ports failing to override may compile with wrong long-double bit operations.

### FILE: `sources/base-system/glibc/sysdeps/generic/math_ldbl_opt.h`
- **Purpose:** Stub compatibility macros for long-double ABI/versioning mode.
- **Key symbols:** `LONG_DOUBLE_COMPAT` false; alias/hidden macros mostly passthrough.
- **Dependencies/integration:** used by math/ieee754 code that conditionally emits compatibility symbols.
- **Risks/study notes:** Ports with historical `-mlong-double-64` ABI must provide non-stub override.

### FILE: `sources/base-system/glibc/sysdeps/generic/math_private.h`
- **Purpose:** Core internal libm bit-manipulation and declaration header (fdlibm heritage).
- **Key symbols:** IEEE double extract/insert macros; endianness-based `ieee_double_shape_type`; `NOINLINE`; inclusion of per-type internal call declarations.
- **Dependencies/integration:** includes endian/types headers, `math_ldbl.h`, and repeatedly includes `math_private_calls.h` for float/double/ldouble/float128.
- **Risks/study notes:** Macro-heavy low-level code; aliasing/endianness correctness is critical and historically bug-prone.

### FILE: `sources/base-system/glibc/sysdeps/generic/math_private_calls.h`
- **Purpose:** Declares internal libm function prototypes for all FP variants via suffix macros.
- **Key symbols:** `__MSUF`, `__MSUF_R` name builders; large set of `__ieee754_*`, kernel trig helpers, gamma/lgamma helpers.
- **Dependencies/integration:** requires `_Mdouble_` and `_MSUF_` predefines from includer; used by `math_private.h`.
- **Risks/study notes:** Conditional declarations differ for float/ldouble/floatn; mismatch causes link or hidden-prototype issues.

### FILE: `sources/base-system/glibc/sysdeps/generic/math_uint128.h`
- **Purpose:** Internal unsigned-128 abstraction with builtin-backed or emulated implementation.
- **Key symbols:** `u128` type, access/construction macros, arithmetic (`u128_add/sub/mul`), shifts; `__MATH_INT128_BUILTIN_TYPE`.
- **Dependencies/integration:** uses compiler feature macros (`__BITINT_MAXWIDTH__`, `__SIZEOF_INT128__`), `stdint.h`, `stdbool.h`.
- **Risks/study notes:** Emulation path uses GCC range-case labels and manual carry logic; correctness for edge shifts/mul is high-value to test.

### FILE: `sources/base-system/glibc/sysdeps/generic/memcopy.h`
- **Purpose:** Generic strategy/macro framework for memcpy/memmove word/byte/page-copy operations.
- **Key symbols:** `BYTE_COPY_FWD/BWD`, `WORD_COPY_FWD/BWD`, `MERGE`, `PAGE_COPY_FWD_MAYBE`, `MEMCPY_OK_FOR_FWD_MEMMOVE`.
- **Dependencies/integration:** includes `string-optype.h`, `string-opthr.h`, `pagecopy.h`; expects `_wordcopy_*` extern helpers.
- **Risks/study notes:** Alignment arithmetic and overlap behavior are delicate; generic sets conservative `MEMCPY_OK_FOR_FWD_MEMMOVE 0`.

### FILE: `sources/base-system/glibc/sysdeps/generic/memswap.h`
- **Purpose:** Inline non-overlap memory block swap helper.
- **Key symbols:** `__memswap(void *p1, void *p2, size_t n)` using 32-byte temp chunks + tail byte swap.
- **Dependencies/integration:** `memcpy`, `__mempcpy`.
- **Risks/study notes:** Explicitly does not handle overlap; callers must guarantee disjoint regions.

### FILE: `sources/base-system/glibc/sysdeps/generic/min-eloop-threshold.h`
- **Purpose:** Defines lower bound for symlink-loop detection threshold.
- **Key symbols:** `MIN_ELOOP_THRESHOLD 40`.
- **Dependencies/integration:** pathname resolution logic uses it as floor against kernel behavior.
- **Risks/study notes:** Too low yields false `ELOOP`; too high delays real-loop detection.

### FILE: `sources/base-system/glibc/sysdeps/generic/mmap_info.h`
- **Purpose:** Computes safe max `mmap64` offset for platforms where syscall truncates large offsets.
- **Key symbols:** `mmap64_maximum_offset(page_shift)`.
- **Dependencies/integration:** relies on `off_t` vs `off64_t` size comparison; used by mmap wrappers.
- **Risks/study notes:** Prevents silent kernel truncation; page-shift assumptions matter.

### FILE: `sources/base-system/glibc/sysdeps/generic/mremap-failure.h`
- **Purpose:** Generic policy for `mremap` failure exit code in tests/utilities.
- **Key symbols:** `mremap_failure_exit(int err)` returns `EXIT_FAILURE`.
- **Dependencies/integration:** hook point for arch/OS-specific failure classification.
- **Risks/study notes:** Generic ignores `err`; specialized ports may need differentiated outcomes.

### FILE: `sources/base-system/glibc/sysdeps/generic/nan-high-order-bit.h`
- **Purpose:** Declares signaling-vs-quiet NaN high-order mantissa-bit convention.
- **Key symbols:** `HIGH_ORDER_BIT_IS_SET_FOR_SNAN 0` (IEEE-preferred: set=quiet).
- **Dependencies/integration:** consumed by NaN/sNaN test and payload logic.
- **Risks/study notes:** Wrong value breaks sNaN tests and payload expectations.

### FILE: `sources/base-system/glibc/sysdeps/generic/not-cancel.h`
- **Purpose:** Default “nocancel” wrappers map directly to normal internal syscalls/functions.
- **Key symbols:** `__open_nocancel`, `__read_nocancel`, `__poll_infinity_nocancel`, etc.
- **Dependencies/integration:** includes fcntl/poll/unistd/time/uio/wait headers.
- **Risks/study notes:** In generic form there is no cancellation suppression; threaded ports override.

### FILE: `sources/base-system/glibc/sysdeps/generic/not-errno.h`
- **Purpose:** Declares syscall-like wrapper that does not set `errno`.
- **Key symbols:** `__kill_noerrno` hidden symbol declaration.
- **Dependencies/integration:** referenced by code paths needing errno-preserving signaling.
- **Risks/study notes:** Definition is elsewhere; declaration mismatch would be subtle ABI bug.

### FILE: `sources/base-system/glibc/sysdeps/generic/nscd-types.h`
- **Purpose:** Generic NSCD size type alias.
- **Key symbols:** `typedef int32_t nscd_ssize_t;`
- **Dependencies/integration:** NSCD protocol/storage structs.
- **Risks/study notes:** Fixed-width choice matters for on-wire/shared-memory compatibility.

### FILE: `sources/base-system/glibc/sysdeps/generic/pagecopy.h`
- **Purpose:** Stub page-copy config for memcpy/memmove optimization.
- **Key symbols:** `PAGE_COPY_THRESHOLD 0`.
- **Dependencies/integration:** used by `memcopy.h` macro `PAGE_COPY_FWD_MAYBE`.
- **Risks/study notes:** No virtual page-copy path in generic; ports can override for VM-assisted copies.

### FILE: `sources/base-system/glibc/sysdeps/generic/paths.h`
- **Purpose:** Canonical `_PATH_*` constants for system utilities/files.
- **Key symbols:** defaults like `_PATH_DEFPATH`, `_PATH_STDPATH`, `/dev`, `/etc`, `/var/*`.
- **Dependencies/integration:** consumed by libc/userland utilities expecting BSD-style path macros.
- **Risks/study notes:** Hardcoded filesystem layout assumptions; distro/OS variants may override.

### FILE: `sources/base-system/glibc/sysdeps/generic/pointer_guard.h`
- **Purpose:** Generic no-op pointer mangling hooks.
- **Key symbols:** `PTR_MANGLE(x)` / `PTR_DEMANGLE(x)` cast-to-void only.
- **Dependencies/integration:** included by code that optionally obfuscates pointers in memory.
- **Risks/study notes:** Provides no hardening; real targets should override for security.

### FILE: `sources/base-system/glibc/sysdeps/generic/profil-counter.h`
- **Purpose:** Generic SIGPROF handler callback for profiling tick accounting.
- **Key symbols:** `__profil_counter` variants for `SA_SIGINFO` and legacy `sigcontext`; calls `profil_count(pc)`.
- **Dependencies/integration:** `sigcontextinfo.h` for PC extraction in modern path.
- **Risks/study notes:** Generic `sigcontext_get_pc` may be stubbed to 0 on unsupported targets.

### FILE: `sources/base-system/glibc/sysdeps/generic/pty-private.h`
- **Purpose:** Internal PTY constants and helper exit codes.
- **Key symbols:** `TTY_GROUP`, `PTY_FILENO`, `_PATH_PT_CHOWN`, enum `FAIL_*`.
- **Dependencies/integration:** PTY grant/chown helper flow.
- **Risks/study notes:** Helper path/security model is system-dependent; overrides common.

### FILE: `sources/base-system/glibc/sysdeps/generic/rtld-lowlevel.h`
- **Purpose:** Build-stop stub indicating missing dynamic-loader low-level primitives.
- **Key symbols:** `#error "Lowlevel primitives for ld.so not implemented"`.
- **Dependencies/integration:** must be replaced by architecture implementation.
- **Risks/study notes:** Any build hitting this file indicates incomplete port.

### FILE: `sources/base-system/glibc/sysdeps/generic/rtld_static_init.h`
- **Purpose:** Generic no-op arch hook for partially initializing rtld in static `dlopen` path.
- **Key symbols:** `__rtld_static_init_arch(map, dl)` empty inline.
- **Dependencies/integration:** called by rtld static init sequence.
- **Risks/study notes:** Archs requiring extra reloc/state setup must override.

### FILE: `sources/base-system/glibc/sysdeps/generic/safe-fatal.h`
- **Purpose:** Minimal “crash now” helper intended to avoid deadlock-prone fatal paths.
- **Key symbols:** `__safe_fatal()` executes `ABORT_INSTRUCTION` or errors at compile-time.
- **Dependencies/integration:** depends on `abort-instr.h` definition.
- **Risks/study notes:** Even abort instruction may raise catchable signal; generic acknowledges not fully deadlock-proof.

### FILE: `sources/base-system/glibc/sysdeps/generic/set-freeres-fp.h`
- **Purpose:** FP-specific free-resources hook stub.
- **Key symbols:** `call_freeres_fp_funcs` macro expands to nothing.
- **Dependencies/integration:** combined by `set-freeres-system.h`.
- **Risks/study notes:** Ports with FP-allocated globals need overrides.

### FILE: `sources/base-system/glibc/sysdeps/generic/set-freeres-os.h`
- **Purpose:** OS-specific free-resources hook stub.
- **Key symbols:** `call_freeres_os_funcs` no-op macro.
- **Dependencies/integration:** used by system free-resources orchestration.
- **Risks/study notes:** Leak-test/mtrace behavior depends on proper platform overrides.

### FILE: `sources/base-system/glibc/sysdeps/generic/set-freeres-system.h`
- **Purpose:** Aggregates OS and FP free-resources hook calls.
- **Key symbols:** `call_freeres_system_funcs` expands to `call_freeres_os_funcs; call_freeres_fp_funcs`.
- **Dependencies/integration:** includes both stub headers.
- **Risks/study notes:** In generic configuration this is effectively no-op.

### FILE: `sources/base-system/glibc/sysdeps/generic/set-hooks-arch.h`
- **Purpose:** Stub for architecture-specific hook set element encoding (`SET_RELHOOK`).
- **Key symbols:** documentation comment only; no macro active.
- **Dependencies/integration:** hook infrastructure can include this for arch customizations.
- **Risks/study notes:** Missing override means only default absolute hook entries.

### FILE: `sources/base-system/glibc/sysdeps/generic/setjmpP.h`
- **Purpose:** Internal wrapper header for setjmp internals.
- **Key symbols:** includes `<setjmp.h>` only.
- **Dependencies/integration:** internal headers reference it for consistent include point.
- **Risks/study notes:** Minimal; platform-specific internals come from other layers.

### FILE: `sources/base-system/glibc/sysdeps/generic/setvmaname.h`
- **Purpose:** Generic stubs for naming anonymous VMAs.
- **Key symbols:** `ANON_VMA_NAME_MAX_LEN 16`, `__is_decorate_maps_enabled() -> false`, `__set_vma_name(...)` no-op.
- **Dependencies/integration:** optional mapping decoration features check these hooks.
- **Risks/study notes:** No /proc maps naming support in generic path.

### FILE: `sources/base-system/glibc/sysdeps/generic/sframe-read.c`
- **Purpose:** Decoder and lookup logic for SFrame unwind metadata.
- **Key symbols:** `__sframe_decode`, `__sframe_find_fre`, FRE offset readers (`__sframe_fre_get_*`), header/FDE/FRE sanity helpers.
- **Dependencies/integration:** `sframe-read.h`/`sframe.h` format macros, `_Unwind_Reason_Code`; feeds stacktrace logic in `sframe.c`.
- **Risks/study notes:** Parses packed variable-size binary records; critical checks include version/flags, sorted-FDE requirement, offset-size/count bounds. No explicit buffer-length boundary checking beyond header fields is a key review point.

### FILE: `sources/base-system/glibc/sysdeps/generic/sframe-read.h`
- **Purpose:** Public-ish internal API and structs for SFrame decode/find operations.
- **Key symbols:** `sframe_decoder_ctx`, `sframe_frame_row_entry`, `MAX_NUM_STACK_OFFSETS`, function prototypes.
- **Dependencies/integration:** includes `sframe.h`, `<unwind.h>`; used by `sframe.c`.
- **Risks/study notes:** API assumes caller-provided buffers are valid and lifetime-stable.

### FILE: `sources/base-system/glibc/sysdeps/generic/sframe.c`
- **Purpose:** SFrame-based stack unwinder/backtrace collector and helpers for current PC/SP.
- **Key symbols:** `__stacktrace_sframe`, `__getPC`, `__getSP`, `_dl_find_object_helper`.
- **Dependencies/integration:** dynamic loader lookup (`dl_find_object`), SFrame decoder, optional signal-frame hooks (`MD_DECODE_SIGNAL_FRAME`), fallback contract with DWARF unwinder.
- **Risks/study notes:** Any decode failure forces fallback (`return 0`). Reads stack memory directly from computed CFA offsets; wrong FRE data can break unwind correctness.

### FILE: `sources/base-system/glibc/sysdeps/generic/sframe.h`
- **Purpose:** Canonical SFrame format specification/types/macros.
- **Key symbols:** format versions/magic/flags, packed structs (`sframe_header`, `sframe_func_desc_entry`, FRE encodings), composition/decomposition macros.
- **Dependencies/integration:** shared by encoder/decoder/unwinder.
- **Risks/study notes:** ABI contract file; bitfield semantics and packed-layout assumptions must stay synchronized with producers.

### FILE: `sources/base-system/glibc/sysdeps/generic/sigcontextinfo.h`
- **Purpose:** Generic sigcontext PC-extraction stub.
- **Key symbols:** `SIGCONTEXT`, `sigcontext_get_pc(...)` returns `0`.
- **Dependencies/integration:** used by profiling signal handler helper.
- **Risks/study notes:** Requires architecture override for meaningful profiling PC capture.

### FILE: `sources/base-system/glibc/sysdeps/generic/siglist-compat-def.h`
- **Purpose:** Macro to define legacy compatibility symbols for signal-name arrays.
- **Key symbols:** `DEFINE_COMPAT_SIGLIST(NUMBERSIG, VERSION)` using `declare_object_symbol_alias` and `compat_symbol`.
- **Dependencies/integration:** relies on `shlib-compat.h`, `limits.h`; consumed where compat symbol sets are emitted.
- **Risks/study notes:** Symbol size/version math must match historical ABI exactly.

### FILE: `sources/base-system/glibc/sysdeps/generic/siglist.h`
- **Purpose:** Canonical signal-name/description mapping list via repeated `init_sig` macro expansion.
- **Key symbols:** mappings for standard and optional signals (`SIGEMT`, `SIGPWR`, etc.).
- **Dependencies/integration:** included multiple times with different `init_sig` definitions to build tables.
- **Risks/study notes:** Conditional guards prevent duplicate aliasing of same signal numbers; correctness depends on platform `SIG*` macro set.

### FILE: `sources/base-system/glibc/sysdeps/generic/sigset-cvt-mask.h`
- **Purpose:** Converts between legacy 32-bit int masks and `sigset_t`.
- **Key symbols:** `sigset_set_old_mask`, `sigset_get_old_mask`.
- **Dependencies/integration:** uses `sigsetops.h` low-level macros.
- **Risks/study notes:** Only covers low signal bits fitting `int`; higher signals are dropped by design for old APIs.

### FILE: `sources/base-system/glibc/sysdeps/generic/sigsetops.h`
- **Purpose:** Generic/bare-metal-style macro operations on `__sigset_t`.
- **Key symbols:** `__sigmask`, `__sigemptyset/fillset`, `__sigandset/orset`, `__sigismember/addset/delset`.
- **Dependencies/integration:** includes `<signal.h>`.
- **Risks/study notes:** No validity checks for signal numbers in `__` variants; callers must validate in higher-level APIs.

### FILE: `sources/base-system/glibc/sysdeps/generic/single-thread.h`
- **Purpose:** Generic single-thread optimization flags for normal libc/rtld contexts.
- **Key symbols:** `SINGLE_THREAD_P (0)`, `RTLD_SINGLE_THREAD_P (0)`.
- **Dependencies/integration:** consulted by lock-fastpath and cancellation-aware code.
- **Risks/study notes:** Conservative default disables single-thread shortcuts.

### FILE: `sources/base-system/glibc/sysdeps/generic/spawn_int_def.h`
- **Purpose:** Internal posix_spawn feature toggles.
- **Key symbols:** `__SPAWN_SUPPORT_CLOSEFROM 0`.
- **Dependencies/integration:** spawn internals use this to gate closefrom optimization.
- **Risks/study notes:** Ports can enable for syscall-backed close-range APIs.

### FILE: `sources/base-system/glibc/sysdeps/generic/stackguard-macros.h`
- **Purpose:** Exposes stack/pointer guard globals as macros for SSP and pointer checks.
- **Key symbols:** `STACK_CHK_GUARD`, `POINTER_CHK_GUARD` (global or local variant).
- **Dependencies/integration:** consumed by stack protector and fortified routines.
- **Risks/study notes:** Correct storage/initialization is external; misuse can leak guard values.

### FILE: `sources/base-system/glibc/sysdeps/generic/stackinfo.h`
- **Purpose:** Default stack growth/protection characteristics.
- **Key symbols:** `_STACK_GROWS_DOWN 1`, `DEFAULT_STACK_PROT_PERMS (PROT_READ|PROT_WRITE)`.
- **Dependencies/integration:** startup/thread code uses these assumptions.
- **Risks/study notes:** Non-downward or executable-stack defaults require arch override.

### FILE: `sources/base-system/glibc/sysdeps/generic/stap-probe-machine.h`
- **Purpose:** Placeholder for machine-specific SystemTap SDT customizations.
- **Key symbols:** none (comment only).
- **Dependencies/integration:** included by probe macro plumbing.
- **Risks/study notes:** Generic leaves default probe argument handling untouched.

### FILE: `sources/base-system/glibc/sysdeps/generic/startup.h`
- **Purpose:** Early-startup fatal helper abstraction for static libc startup.
- **Key symbols:** `_startup_fatal(message) -> __libc_fatal(message)`.
- **Dependencies/integration:** startup paths call macro before full runtime init.
- **Risks/study notes:** Targets needing pre-TLS-safe behavior may override.

### FILE: `sources/base-system/glibc/sysdeps/generic/stdio-lock.h`
- **Purpose:** Defines `_IO_lock_t` and lock/cleanup macros for libio stream locking.
- **Key symbols:** recursive lock typedef/init/lock/unlock macros; `_IO_acquire_lock` RAII-style macro when exceptions enabled.
- **Dependencies/integration:** depends on `libc-lock.h`, `_IO_MTSAFE_IO`, libc cleanup region APIs.
- **Risks/study notes:** Requires recursive mutex support; exception-disabled builds lose `_IO_acquire_lock` macro path.

### FILE: `sources/base-system/glibc/sysdeps/generic/string-bitops.h`
- **Purpose:** Switch for using `stdbit.h` operations in string zero-byte index helpers.
- **Key symbols:** `HAVE_BITOPTS_WORKING 1`.
- **Dependencies/integration:** used by `string-fzi.h`.
- **Risks/study notes:** Ports doing ultra-early startup without libgcc helpers may need override.

### FILE: `sources/base-system/glibc/sysdeps/generic/string-fza.h`
- **Purpose:** Core word-at-a-time byte-test primitives (zero/equality) returning byte masks.
- **Key symbols:** `find_zero_low/all`, `find_eq_low/all`, `find_zero_eq_*`, `find_zero_ne_all`.
- **Dependencies/integration:** uses `op_t` and `repeat_bytes`; foundation for strchr/strcmp-like routines.
- **Risks/study notes:** Bit-hack correctness depends on unsigned wrap semantics and byte-wise independence assumptions.

### FILE: `sources/base-system/glibc/sysdeps/generic/string-fzb.h`
- **Purpose:** Boolean wrappers around mask-producing tests.
- **Key symbols:** `has_zero`, `has_eq`, `has_zero_eq`.
- **Dependencies/integration:** includes `string-fza.h`; used when only presence/absence matters.
- **Risks/study notes:** Simple facade; correctness inherits from fza primitives.

### FILE: `sources/base-system/glibc/sysdeps/generic/string-fzc.h`
- **Purpose:** Converts test masks into first/last byte index results in memory order.
- **Key symbols:** `index_first_zero/eq/zero_eq/zero_ne`, `index_last_zero/eq`.
- **Dependencies/integration:** uses endianness, `string-fza.h`, `string-fzi.h`.
- **Risks/study notes:** Endianness branches are critical for stable memory-order indices.

### FILE: `sources/base-system/glibc/sysdeps/generic/string-fzi.h`
- **Purpose:** Low-level index extraction from bit masks.
- **Key symbols:** `ctzb`, `clzb`, `index_first`, `index_last`; optional `stdbit` vs fallback math.
- **Dependencies/integration:** includes `string-bitops.h`, `stdbit.h`.
- **Risks/study notes:** Fallback constants are architecture-width-specific; wrong widths break indexing.

### FILE: `sources/base-system/glibc/sysdeps/generic/string-misc.h`
- **Purpose:** Misc helpers for word-wise string algorithms.
- **Key symbols:** `extractbyte`, `repeat_bytes`.
- **Dependencies/integration:** depends on endianness and `op_t`.
- **Risks/study notes:** `extractbyte` endian math must match indexing conventions used elsewhere.

### FILE: `sources/base-system/glibc/sysdeps/generic/string-opthr.h`
- **Purpose:** Threshold tuning for entering unrolled word loops.
- **Key symbols:** `OP_T_THRES 16`.
- **Dependencies/integration:** used by generic string/memory routines.
- **Risks/study notes:** Performance tuning knob; correctness unaffected.

### FILE: `sources/base-system/glibc/sysdeps/generic/string-optype.h`
- **Purpose:** Defines word access type for string routines.
- **Key symbols:** `typedef unsigned long int __may_alias__ op_t`.
- **Dependencies/integration:** included across generic string stack.
- **Risks/study notes:** `__may_alias__` is important to avoid strict-aliasing miscompiles.

### FILE: `sources/base-system/glibc/sysdeps/generic/string-shift.h`
- **Purpose:** Helpers to shift/mask byte-test words for unaligned starts/ends.
- **Key symbols:** `shift_find`, `shift_find_last`.
- **Dependencies/integration:** uses endianness, `op_t`, `find_t`.
- **Risks/study notes:** Alignment modulo arithmetic is easy to off-by-one; used in boundary-sensitive routines.

### FILE: `sources/base-system/glibc/sysdeps/generic/struct_stat_time64.h`
- **Purpose:** Generic alias for time64 stat struct naming.
- **Key symbols:** `#define __stat64_t64 stat64`.
- **Dependencies/integration:** internal stat compatibility layers.
- **Risks/study notes:** Minimal stub; ABI specifics handled elsewhere.

### FILE: `sources/base-system/glibc/sysdeps/generic/support-address-diff.c`
- **Purpose:** Test-support helper for pointer difference via libc macro.
- **Key symbols:** `support_address_diff(lhs,rhs)` returns `PTR_DIFF`.
- **Dependencies/integration:** includes `test-pointer.h`, `libc-pointer-arith.h`.
- **Risks/study notes:** Mostly harness utility; validates pointer-arith abstraction behavior.

### FILE: `sources/base-system/glibc/sysdeps/generic/support-use-after-free.c`
- **Purpose:** Test-support helper to model pointer value after free without transformation.
- **Key symbols:** `support_ptr_after_free(void *ptr)` returns input pointer.
- **Dependencies/integration:** test harness for malloc/debug scenarios.
- **Risks/study notes:** Intentionally simplistic; not a sanitizer-aware trap.

### FILE: `sources/base-system/glibc/sysdeps/generic/symbol-hacks.h`
- **Purpose:** Assembly symbol remaps to avoid PLT calls from libc internals and stack-protector edge cases.
- **Key symbols:** `asm("memmove = __GI_memmove")`, many `*_chk` aliases, optional `__stack_chk_fail` to hidden local.
- **Dependencies/integration:** active only for shared libc internal builds (`IS_IN(libc)`, `SHARED`).
- **Risks/study notes:** Toolchain/linker-sensitive; typo or mismatch here can cause symbol resolution regressions.

### FILE: `sources/base-system/glibc/sysdeps/generic/syscall_types.h`
- **Purpose:** Canonical internal syscall argument type/cast helper.
- **Key symbols:** `typedef long int __syscall_arg_t;`, `__SSC(x)`.
- **Dependencies/integration:** used by syscall wrappers to normalize argument widening.
- **Risks/study notes:** Must match kernel ABI expectations on each architecture via overrides if needed.

### FILE: `sources/base-system/glibc/sysdeps/generic/sysdep-cancel.h`
- **Purpose:** Stub cancellation macros for non-threaded/sysdep fallback paths.
- **Key symbols:** `SINGLE_THREAD_P (1)`, `LIBC_CANCEL_ASYNC() 0`, `LIBC_CANCEL_RESET(val)` no-op.
- **Dependencies/integration:** includes `sysdep.h`; used around cancelable syscall wrappers.
- **Risks/study notes:** Different from `single-thread.h` defaults; context-specific include ordering matters.

### FILE: `sources/base-system/glibc/sysdeps/generic/sysdep.h`
- **Purpose:** Generic assembler/CFI macro definitions and symbol-label helpers.
- **Key symbols:** `C_LABEL`, `END`, `JUMPTARGET`, `cfi_*` asm macros and stringified C variants; includes `dwarf2.h`.
- **Dependencies/integration:** shared by many architecture asm stubs and low-level C.
- **Risks/study notes:** Central portability layer; assembler dialect mismatches can break unwind info generation.

### FILE: `sources/base-system/glibc/sysdeps/generic/thread_pointer.h`
- **Purpose:** Generic inline accessor for current thread pointer register.
- **Key symbols:** `__thread_pointer()` uses `__builtin_thread_pointer()`.
- **Dependencies/integration:** TLS internals and low-level threading code.
- **Risks/study notes:** Requires compiler builtin support; arch-specific constraints may need overrides.

### FILE: `sources/base-system/glibc/sysdeps/generic/thread_state.h`
- **Purpose:** Mach-thread-state stub template (not directly usable as-is).
- **Key symbols:** placeholder macros with `<machine>` and `?`; struct template.
- **Dependencies/integration:** intended for Mach-based arch-specific replacement.
- **Risks/study notes:** Contains placeholders; inclusion without override is invalid.

### FILE: `sources/base-system/glibc/sysdeps/generic/time-clockid.h`
- **Purpose:** Default clock source for internal time implementation.
- **Key symbols:** `TIME_CLOCK_GETTIME_CLOCKID CLOCK_REALTIME`.
- **Dependencies/integration:** used by generic time wrappers calling `clock_gettime`.
- **Risks/study notes:** Arch/OS can choose alternative monotonic/raw clocks if needed.

### FILE: `sources/base-system/glibc/sysdeps/generic/time64-compat.h`
- **Purpose:** Marker include used by version scripts for time64 compat symbol generation.
- **Key symbols:** comment-only contract (`TIME64_NON_DEFAULT` expectation).
- **Dependencies/integration:** included by `Versions` processing.
- **Risks/study notes:** No code; behavior entirely from build-system/version-script logic.

### FILE: `sources/base-system/glibc/sysdeps/generic/tininess.h`
- **Purpose:** Declares IEEE-754 tininess detection mode default.
- **Key symbols:** `TININESS_AFTER_ROUNDING 0` (“before rounding”).
- **Dependencies/integration:** affects floating underflow/exception expectation tests.
- **Risks/study notes:** Must match hardware; wrong setting causes `tst-tininess` failures and semantic mismatch.

### FILE: `sources/base-system/glibc/sysdeps/generic/tls-internal-struct.h`
- **Purpose:** Defines per-thread internal libc buffers struct.
- **Key symbols:** `struct tls_internal_t { strsignal_buf; strerror_l_buf; }`.
- **Dependencies/integration:** used by `tls-internal.{h,c}` and string/error APIs.
- **Risks/study notes:** Memory ownership freed via dedicated cleanup function.

### FILE: `sources/base-system/glibc/sysdeps/generic/tls-internal.c`
- **Purpose:** Implements TLS internal storage object and cleanup.
- **Key symbols:** `__thread struct tls_internal_t __tls_internal;`, `__glibc_tls_internal_free()`.
- **Dependencies/integration:** includes `<tls-internal.h>`, frees per-thread allocated buffers.
- **Risks/study notes:** Cleanup must be invoked at thread teardown to avoid leaks.

### FILE: `sources/base-system/glibc/sysdeps/generic/tls-internal.h`
- **Purpose:** Accessor/declarations for internal TLS state.
- **Key symbols:** `__tls_internal` hidden TLS var; `__glibc_tls_internal()` inline accessor; cleanup prototype.
- **Dependencies/integration:** includes `<stdlib.h>` and struct header.
- **Risks/study notes:** Hidden visibility important to avoid exporting internals.

### FILE: `sources/base-system/glibc/sysdeps/generic/tls-setup.h`
- **Purpose:** Hook for architecture-specific TCB-head setup.
- **Key symbols:** `tls_setup_tcbhead(struct pthread *pd)` no-op inline.
- **Dependencies/integration:** called during thread/TLS initialization.
- **Risks/study notes:** Archs needing explicit TP/TCB metadata must override.

### FILE: `sources/base-system/glibc/sysdeps/generic/tls.h`
- **Purpose:** Documentation-only contract for required TLS ABI macros on each architecture.
- **Key symbols:** expected definitions like `TCB_ALIGNMENT`, `TLS_TCB_AT_TP`/`TLS_DTV_AT_TP`, `TLS_INIT_TP`, `THREAD_DTV`.
- **Dependencies/integration:** architecture-specific `tls.h` must provide implementation.
- **Risks/study notes:** Generic file is intentionally incomplete; build/use requires arch override.

### FILE: `sources/base-system/glibc/sysdeps/generic/tst-audit.h`
- **Purpose:** Stub notes for audit test macro mappings.
- **Key symbols:** commented expected defines (`pltenter`, `pltexit`, `La_regs`, etc.).
- **Dependencies/integration:** used by `elf/tst-auditmod1.c` when arch provides mapping.
- **Risks/study notes:** No active definitions in generic version.

### FILE: `sources/base-system/glibc/sysdeps/generic/tst-file-align.h`
- **Purpose:** Generic alignment constant for file-alignment tests.
- **Key symbols:** `ALIGN 0x200000`.
- **Dependencies/integration:** consumed by test code validating mapping/file alignment.
- **Risks/study notes:** Chosen to cover known page sizes; unusual systems may override.

### FILE: `sources/base-system/glibc/sysdeps/generic/tst-stack-align.h`
- **Purpose:** Generic stack alignment test helper macros/functions.
- **Key symbols:** weak `is_aligned`, `TEST_STACK_ALIGN_INIT`, `TEST_STACK_ALIGN()` diagnostic macro.
- **Dependencies/integration:** prints and validates alignment of `double`/`long double` locals.
- **Risks/study notes:** Returns nonzero count of misalignments; architecture-specific init hooks can extend checks.

### FILE: `sources/base-system/glibc/sysdeps/generic/unsecvars.h`
- **Purpose:** List of environment variables stripped in privileged (SUID/SGID) execution.
- **Key symbols:** `UNSECURE_ENVVARS` packed NUL-separated string list (LD_*, malloc tunables, locale/resolver vars, etc.).
- **Dependencies/integration:** dynamic loader/libc startup security sanitization path.
- **Risks/study notes:** Security-critical denylist; omissions are high risk, overreach may break legitimate configs in secure exec mode.

### FILE: `sources/base-system/glibc/sysdeps/generic/unwind-arch.h`
- **Purpose:** Architecture capability flags for dynamically loaded libgcc unwinder integration.
- **Key symbols:** `UNWIND_LINK_GETIP 1`, `UNWIND_LINK_FRAME_STATE_FOR 0`, `UNWIND_LINK_FRAME_ADJUSTMENT 0`.
- **Dependencies/integration:** shapes `struct unwind_link` and function usage in unwind loader.
- **Risks/study notes:** Incorrect flags can break exception unwinding/link-time symbol expectations.

### FILE: `sources/base-system/glibc/sysdeps/generic/unwind-dw2-fde-glibc.c`
- **Purpose:** glibc variant of FDE lookup via `PT_GNU_EH_FRAME` + `dl_iterate_phdr`, with fallback to registered FDEs.
- **Key symbols:** `_Unwind_IteratePhdrCallback`, `base_from_cb_data`, `_Unwind_Find_FDE`.
- **Dependencies/integration:** includes shared implementation (`unwind-dw2-fde.c`) and glibc loader APIs; active for compat symbol range.
- **Risks/study notes:** Parsing `.eh_frame_hdr` encodings/tables is subtle; rejects unsupported layouts and may fall back to linear search.

### FILE: `sources/base-system/glibc/sysdeps/generic/unwind-dw2-fde.c`
- **Purpose:** Core registration, sorting, and lookup engine for DWARF2 FDE unwind metadata.
- **Key symbols:** frame register/deregister APIs, object lists (`seen/unseen`), sort/search helpers, `_Unwind_Find_FDE`.
- **Dependencies/integration:** glibc or libgcc-style environments; uses locking, malloc, DWARF decoding (`unwind-pe.h`).
- **Risks/study notes:** Concurrency and memory-management heavy; encoding diversity (mixed CIE/FDE encodings) and legacy ABI compatibility are key maintenance risks.

### FILE: `sources/base-system/glibc/sysdeps/generic/unwind-dw2-fde.h`
- **Purpose:** Shared type/prototype header for DWARF2 FDE handling.
- **Key symbols:** `struct object`, `struct fde_vector`, `struct dwarf_*`, registration/deregistration prototypes, helper inlines (`get_cie`, `next_fde`, `last_fde`).
- **Dependencies/integration:** included by unwind FDE implementations.
- **Risks/study notes:** `struct object` size/bitfield layout historically constrained by crtbegin/static allocation compatibility.

