# Research: sources/base-system/shadow/tests/unit/test_exit_if_null.c

Source group: `group-007271-16e7f871f12b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/unit/.gitignore`
- Purpose: Keeps unit-test byproducts out of version control.
- Important symbols/configuration: Ignores `*.log`, `*.trs`, and all `test_*` binaries; explicitly unignores `test_*.c`.
- Dependencies: Aligns with Automake test naming and generated test artifacts.
- Integration role: Prevents noisy diffs during `make check` runs while preserving test source visibility.
- Risks: Pattern `test_*` is broad; any non-test file with that prefix could be unintentionally ignored.
- Study notes: Confirms convention that unit executables are named `test_*`.

### FILE: `sources/base-system/shadow/tests/unit/Makefile.am`
- Purpose: Defines unit test build/run targets for Automake under `HAVE_CMOCKA`.
- Important symbols/configuration: `TESTS=$(check_PROGRAMS)`; conditional `ENABLE_LOGIND` test; per-test `*_SOURCES`, `*_CFLAGS`, `*_LDFLAGS`, `*_LDADD`; linker wraps for `exit`, `prefix_getpwnam`, `sd_uid_get_sessions`.
- Dependencies: `cmocka` (`$(CMOCKA_LIBS)`), optional systemd (`$(LIBSYSTEMD)`), project libraries under `../../lib`.
- Integration role: Central test harness wiring, including direct compilation of implementation units into each test executable.
- Risks: Tests may diverge from production link topology since they compile selected `.c` files directly; conditional flags can hide failures if features are disabled.
- Study notes: Good map of which library modules have dedicated unit coverage.

### FILE: `sources/base-system/shadow/tests/unit/test_adds.c`
- Purpose: Verifies saturating addition behavior of `addsl(...)` across normal, underflow, and overflow paths.
- Important symbols/configuration: `addsl`, `LONG_MIN`, `LONG_MAX`, cmocka test cases for 2/3/5-argument calls.
- Dependencies: `adds.h`, `attr.h`, cmocka.
- Integration role: Guards numeric safety semantics expected by callers relying on clamped long arithmetic.
- Risks: Assumes `addsl` variadic contract from call patterns; if ABI/contract changes, test intent may mismatch.
- Study notes: Key invariant is saturation (`LONG_MIN`/`LONG_MAX`) instead of UB or wraparound.

### FILE: `sources/base-system/shadow/tests/unit/test_atoi_strtoi.c`
- Purpose: Tests integer parsing helpers for signed, unsigned, and non-negative unsigned conversions with status reporting.
- Important symbols/configuration: `strtoi_`, `strtou_`, `strtou_noneg`; status checks (`EINVAL`, `ECANCELED`, `ENOTSUP`, `ERANGE`); end-pointer validation.
- Dependencies: `atoi/strtoi/strtoi.h`, `strtou_noneg.h`, `errno`, limits headers, cmocka.
- Integration role: Validates parser edge semantics used by configuration/input parsing paths.
- Risks: Behavior for negative input into unsigned parser (`-40ull`) is accepted here; callers may misinterpret if expecting strict rejection.
- Study notes: Distinguishes parse failure vs trailing-garbage vs range-clamp through status codes.

### FILE: `sources/base-system/shadow/tests/unit/test_chkhash.c`
- Purpose: Validates password-hash format checker across supported algorithms and invalid forms.
- Important symbols/configuration: `is_valid_hash`; positive suites for yescrypt/bcrypt/SHA-512/SHA-256/MD5/DES/special lock markers; negative suites for bad algorithms, lengths, delimiters, salt chars, rounds.
- Dependencies: `chkhash.h`, `config.h`, cmocka.
- Integration role: Enforces account-password field validation rules before acceptance/use.
- Risks: Large set of literal examples may still miss grammar corner cases; comment says “delimeters” (typo) but test intent is delimiter structure.
- Study notes: Explicitly accepts lock-prefix `!` and empty/sentinel values, which is important for account state handling.

### FILE: `sources/base-system/shadow/tests/unit/test_chkname.c`
- Purpose: Tests username validation policy, including allowed punctuation and boundary length.
- Important symbols/configuration: `is_valid_user_name`; Samba-style trailing `$` acceptance; rejects leading `-`, path-like `.`/`..`, numeric-only, spaces/punctuation; length check via `_SC_LOGIN_NAME_MAX`.
- Dependencies: `chkname.h`, `alloc/malloc.h`, `sysconf`, cmocka.
- Integration role: Protects user/group creation/update code from invalid account names.
- Risks: Relies on runtime `sysconf` limit behavior; platform differences could affect the “max vs max-1” boundary test.
- Study notes: Policy is intentionally broader than strict POSIX (e.g., `._-` combinations and terminal `$`).

### FILE: `sources/base-system/shadow/tests/unit/test_exit_if_null.c`
- Purpose: Verifies allocator wrapper behavior on OOM and normal allocations.
- Important symbols/configuration: `xmalloc_T`; linker-wrapped `exit` via `__wrap_exit` + `setjmp/longjmp`; sentinel `EXIT_CALLED`.
- Dependencies: `alloc/malloc.h`, `sizeof.h`, `exit_if_null.c` linkage setup in `Makefile.am`, cmocka.
- Integration role: Confirms fatal-on-null contract without terminating test process.
- Risks: Uses control-flow tricks (`setjmp/longjmp`), which can hide cleanup issues or differ under sanitizers/optimizations.
- Study notes: Also asserts zero-size allocation returns non-NULL per wrapper contract.

### FILE: `sources/base-system/shadow/tests/unit/test_logind.c`
- Purpose: Tests `active_sessions_count` behavior with mocked passwd lookup and systemd session query.
- Important symbols/configuration: Wrappers `__wrap_prefix_getpwnam`, `__wrap_sd_uid_get_sessions`; `will_return` for mocked outcomes.
- Dependencies: `prototypes.h` (declares `active_sessions_count`), cmocka, system/user headers; linker wrap flags set in `Makefile.am`.
- Integration role: Isolates logind-dependent logic from real NSS/systemd during unit tests.
- Risks: Minimal coverage (only success and passwd-lookup failure); no negative `sd_uid_get_sessions` path checks.
- Study notes: Allocated `struct passwd *pw` is not freed in test; trivial leak in test process but indicates limited fixture hygiene.

### FILE: `sources/base-system/shadow/tests/unit/test_stprintf.c`
- Purpose: Tests bounded formatting helper `stprintf_a` for truncation and success cases.
- Important symbols/configuration: Return-value expectations (`<0`/`-1` on truncation), buffer content checks, `countof("foo")` fixed-size buffer.
- Dependencies: `string/sprintf/stprintf.h`, `sizeof.h`, cmocka.
- Integration role: Validates safe formatting utility likely used in fixed-buffer paths.
- Risks: Focused on tiny buffers; broader format-specifier/locale edge cases are not covered here.
- Study notes: Explicitly checks truncation does not return `SIZE_MAX`, indicating a signed error protocol contract.

### FILE: `sources/base-system/shadow/tests/unit/test_strncpy.c`
- Purpose: Tests array-aware copy helper `strncpy_a` semantics for truncation, exact-fit, and zero-padding.
- Important symbols/configuration: Bytewise `memcmp` assertions; source arrays include unterminated and embedded-NUL cases.
- Dependencies: `string/strcpy/strncpy.h`, `sizeof.h`, cmocka.
- Integration role: Ensures deterministic fixed-width copy behavior used in low-level string handling.
- Risks: Only size-3 destination tested; does not probe larger sizes or aliasing behavior.
- Study notes: Confirms helper preserves classic `strncpy`-style padding behavior when source shorter than destination.

### FILE: `sources/base-system/shadow/tests/unit/test_strtcpy.c`
- Purpose: Tests terminating copy helper `strtcpy_a` for truncation signaling and normal copy lengths.
- Important symbols/configuration: `strtcpy_a` returns copied-length on success, negative on truncation; output always NUL-terminated for tested cases.
- Dependencies: `string/strcpy/strtcpy.h`, `sizeof.h`, cmocka.
- Integration role: Validates safer string-copy primitive for bounded text paths.
- Risks: Truncation expectation hardcodes `-1` in one assertion; if API later uses other negative codes, test will fail despite valid behavior.
- Study notes: Contrasts with `strncpy_a`: here semantics emphasize C-string usability after copy.

### FILE: `sources/base-system/shadow/tests/unit/test_typetraits.c`
- Purpose: Verifies compile-time type boundary macros/functions.
- Important symbols/configuration: `type_max(...)`, `type_min(...)` checked against standard limits (`LONG_MAX`, `CHAR_MIN`, etc.).
- Dependencies: `typetraits.h`, `config.h`, cmocka.
- Integration role: Guards generic numeric utilities that depend on correct min/max derivation across signed/unsigned types.
- Risks: Limited type set; does not cover wider/custom integer types.
- Study notes: Good sanity test for macro metaprogramming correctness on target toolchains.

