# Research: sources/base-system/coreutils/tests/factor/factor-parallel.sh

Source group: `group-001189-963d84c3db00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/factor/create-test.sh`

- **Purpose**: Generator script that emits concrete `factor` test scripts from `run.sh` template by selecting `(START, END, CKSUM)` triplets keyed by test name (`t00`..`t40`).
- **Important symbols/config**:
  - `test_name`, `template`: input args.
  - `t`: normalized test id (basename, `.sh` removed).
  - Numeric anchors: `p` (prefix of `2^64`), `q` (prefix of `2^96`), `t1/t2`, `bug73474`, `bigprime1/2/3`.
  - `case $t in ...) set lo hi sha1 ;;`: master manifest of ranges/singletons and expected SHA-1.
- **Dependencies**: POSIX shell, `sed`; downstream generated tests rely on `seq`, `factor`, `sha1sum`.
- **Integration role**: Bridges static template (`run.sh`) and per-case expected outputs; likely used during test asset creation/update so large/risky ranges are reproducibly pinned by checksum.
- **Risks**:
  - Fragile substitution if template placeholders drift (`__START__`, `__END__`, `__CKSUM__`, `__TEMPLATE__`).
  - Hardcoded checksums require manual sync when factorization behavior/output formatting changes.
  - Very large literals are split across lines; accidental whitespace/editing breaks values silently.
- **Study notes**:
  - Comments identify historical bug/regression targets (GNU bug 73474, GH issue 65, Pollard-rho > `2^64` paths).
  - Unknown test id fails fast with explicit diagnostic and nonzero exit.

---

### `sources/base-system/coreutils/tests/factor/factor-parallel.sh`

- **Purpose**: Regression test for parallel factoring pipeline behavior, specifically ensuring stable/complete output lines when using `split --filter='factor'`.
- **Important symbols/config**:
  - `odd()`: drops even numbers.
  - `primes()`: strips `N:` prefix from factor output and keeps only single-factor lines (primes).
  - `nprimes=$(seq 1e6 | odd | split -nr/4 --filter='factor' | primes | wc -l)`.
  - Expected count: `78498`.
- **Dependencies**: test harness (`tests/init.sh`, `path_prepend_`, `print_ver_`, `Exit`), `seq`, `sed`, `split`, `factor`, `wc`.
- **Integration role**: Exercises concurrency/batching path (`split -nr/4 --filter`) rather than plain sequential factoring; catches output corruption/interleaving regressions.
- **Risks**:
  - Performance-sensitive; may be slow on constrained systems.
  - Assumes deterministic text format from `factor` (`.*: ` prefix).
  - Locale issues mitigated via `LC_ALL=C` inside filters.
- **Study notes**:
  - Comment documents behavior change around pre-v8.24 and rationale for omitting `split -u` here (batching tradeoff).

---

### `sources/base-system/coreutils/tests/factor/factor.pl`

- **Purpose**: Main functional test matrix for `factor`, covering normal factoring, invalid input handling, option parsing, historical bugs, huge integers, exponent format, and NUL-containing input.
- **Important symbols/config**:
  - `$prog = 'factor'`; locale forced to `C` via `LANGUAGE/LANG/LC_ALL`.
  - `@Tests`: case table with ids, args/input, expected `OUT/ERR/EXIT`, optional `ERR_SUBST`.
  - Preprocessing loop prepends canonical `"arg: ...\n"` to expected `OUT` for non-error exits.
  - `run_tests(...)` executes via shared Perl test framework.
- **Dependencies**: Perl runtime, coreutils test Perl framework (provides `run_tests`), `factor` executable in test path.
- **Integration role**: Broad compatibility/regression net; explicitly codifies known bug fixes (2012/2016 loops, GMP-size values, 128/256-bit boundaries, `--exponents`, malformed input continuity behavior).
- **Risks**:
  - Test output coupling is strict; minor diagnostic wording changes require `ERR_SUBST` or fixture updates.
  - String normalization logic for expected `OUT` is subtle (strips `+`, option-like tokens, NUL tails); easy to break when extending cases.
  - NUL handling coverage is partial (`nul5` commented as unsupported by framework).
- **Study notes**:
  - Good map of edge domains: signed/option-like tokens, huge decimal inputs, repeated factors formatting, mixed valid/invalid token streams.

---

### `sources/base-system/coreutils/tests/factor/run.sh`

- **Purpose**: Template and runtime harness for checksum-based bulk factoring tests over integer ranges.
- **Important symbols/config**:
  - Template placeholders: `START=__START__`, `END=__END__`, `CKSUM=__CKSUM__`.
  - Guard: if placeholders not substituted, test skips as template.
  - Core command: `seq $START $END | factor | sha1sum -c --status exp`.
  - Marked `very_expensive_` (not run by default).
- **Dependencies**: test harness (`init.sh` helpers), `seq`, `factor`, `sha1sum`.
- **Integration role**: Execution side of generated `tNN` scripts from `create-test.sh`; validates whole-range factoring output via digest instead of massive golden files.
- **Risks**:
  - SHA-1 used for regression fingerprinting (practical for tests, but cryptographically weak).
  - Runtime can be heavy for large ranges/special values; intended opt-in only.
  - Depends on exact output formatting stability from `factor`.
- **Study notes**:
  - Design favors compact expected artifacts (single checksum) and reproducibility over per-line diff visibility when failures occur.

