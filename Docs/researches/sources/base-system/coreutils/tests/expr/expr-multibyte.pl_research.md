# Research: sources/base-system/coreutils/tests/expr/expr-multibyte.pl

Source group: `group-001188-1c64dfb112e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/tests/expr/expr-multibyte.pl`

**Purpose**
- Focused regression/behavior test suite for `expr` under multibyte vs single-byte handling, especially UTF-8 edge cases.
- Validates `length`, `index`, `substr`, and `match` semantics across locale-dependent code paths.

**Important Symbols / Configuration**
- `LOCALE_FR_UTF8`: required locale gate; test skips entirely if missing or `none`.
- `$expression`: Greek multibyte sample string used for character-count verification.
- Test naming convention:
- `mb-*`: run in UTF-8 locale (`LC_ALL=$locale` injected).
- `st-*`: run as single-byte comparison baseline.
- `ERR_SUBST`: normalizes UTF-8 smart quotes in diagnostics to ASCII `'` for stable expected-error matching.
- `run_tests(...)`: shared harness entrypoint executing vectorized test definitions.

**Dependencies**
- Coreutils Perl test harness environment (`run_tests`, `CuSkip::skip`, `getlimits` expected to be provided by harness includes/startup).
- Locale availability in runtime environment (`fr_FR.UTF-8` style locale via `LOCALE_FR_UTF8` env var).
- `expr` binary available as `$prog = 'expr'`.

**Integration Role**
- Acts as a targeted locale-sensitive complement to generic `expr` tests.
- Provides paired `mb`/`st` cases to prove character-vs-byte behavior differences and invalid-sequence handling.
- Protects POSIX-sensitive exit code behavior (`0` vs `1` vs `2`) for failed matches and errors.

**Risks**
- Locale fragility: false skips or inconsistent behavior if CI locale provisioning is incomplete.
- Diagnostic normalization only addresses specific UTF-8 quote bytes; other locale-specific message variations may still break expectations.
- `getlimits()->{UINTMAX_OFLOW}` is read but unused in this file, which can mislead maintainers about intended overflow coverage.

**Study Notes**
- Good map of intended semantics:
- UTF-8 locale: operations count characters where valid, treat malformed units carefully.
- C locale: operations are byte-oriented and can match partial UTF-8 octets.
- Comments explicitly document expected POSIX behavior for invalid multibyte regex/search input; useful for implementation audits.

---

## FILE: `sources/base-system/coreutils/tests/expr/expr.pl`

**Purpose**
- Main baseline test suite for `expr` arithmetic, logic, regex/BRE parsing, syntax diagnostics, short-circuit behavior, and big-integer operations.
- Captures many historical regressions via version-annotated test comments.

**Important Symbols / Configuration**
- `@ENV{LANGUAGE, LANG, LC_ALL} = ('C') x 3`: forces deterministic English diagnostics for expected `ERR` strings.
- `LOCALE_FR_UTF8` handling:
- defaults to `C` if absent/`none`;
- when present, duplicates most tests with `-mb` suffix and `LC_ALL=$mb_locale` to exercise multibyte code paths.
- Large-number fixtures: `$big`, `$big_p1`, `$big_sum`, `$big_prod` for bignum arithmetic correctness.
- Test vectors encode expected `OUT`, `ERR`, `EXIT`, optional `ERR_SUBST`.
- Syntax-error tests `se*` intentionally excluded from multibyte duplication due to locale-quote variance.

**Dependencies**
- Coreutils Perl harness (`run_tests` and surrounding test framework context).
- `expr` executable on PATH.
- Optional multibyte locale from test environment.

**Integration Role**
- Serves as canonical broad-coverage `expr` correctness suite in coreutils tests.
- Validates parser/operator precedence, BRE behavior, edge-case regex errors, and exit-status contracts.
- Multibyte duplication extends baseline coverage without rewriting every test manually.

**Risks**
- Heavy reliance on exact diagnostic strings can be brittle across libc/regex implementations.
- BRE tests include platform-specific accommodations (e.g., AIX diagnostic substitution), indicating portability variance risk.
- Multibyte duplication skips `se*` tests, leaving locale-specific syntax-message behavior less covered by design.

**Study Notes**
- Exit status semantics are central:
- `0`: true/non-empty result,
- `1`: false/empty/no match,
- `2`: syntax/runtime error.
- Historical comments are valuable breadcrumbs for understanding why odd-looking cases exist.
- `\(`, `\)`, `\{m,n\}` BRE escaping cases here are a dense reference for parser/regex conformance checks.

