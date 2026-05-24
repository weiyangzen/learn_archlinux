# Research: sources/base-system/coreutils/tests/tr/tr-case-class.sh

Source group: `group-001232-46a6fbb168f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/tests/tr/tr-case-class.sh`

- **Purpose**: Regression and conformance tests for `tr` case-conversion character classes (`[:lower:]`, `[:upper:]`), especially edge cases that previously caused misalignment errors, non-portable behavior, or aborts.
- **Important symbols/configuration**:
  - Sources test harness: `. "${srcdir=.}/tests/init.sh"`, then `path_prepend_ ./src`, `print_ver_ tr`.
  - Uses `compare`, `returns_`, and `fail` accumulator; exits via `Exit $fail`.
  - Forces locale-specific branch with `export LC_ALL=en_US.ISO-8859-1`; guarded by `locale charmap`.
  - Validates exact diagnostics for invalid mappings (e.g., string2 ending with a class when string1 is longer).
- **Dependencies**:
  - Coreutils shell test framework (`tests/init.sh` helpers).
  - Built `tr` binary in `./src`.
  - System locale tooling (`locale`) and availability of ISO-8859-1 locale data.
- **Integration role**:
  - Acts as targeted safety net for historical `tr` bugs across versions (noted in comments: pre-6.9, pre-8.6, 8.6–8.32).
  - Ensures class-size accounting, mapping extension/truncation behavior, and validation paths remain correct in current `tr` parser/translator logic.
- **Risks**:
  - Locale-dependent block may be skipped on systems without `en_US.ISO-8859-1`, reducing coverage.
  - Exact stderr string matching can fail on message wording changes.
  - Heavy dependence on test harness conventions (`Exit`, `returns_`) means portability outside GNU test infra is low.
- **Study notes**:
  - Focus on how `tr` treats character classes as units in alignment/length logic.
  - Pay attention to interactions between `-t`, class expansion, and trailing literals.
  - Complemented sets with range/class mixtures are explicitly tested for prior abort conditions.

## FILE: `sources/base-system/coreutils/tests/tr/tr.pl`

- **Purpose**: Main Perl-driven functional test matrix for `tr`, covering translation, deletion, squeezing, complements, class handling, repeats, escapes, diagnostics, and historical assertion/abort regressions.
- **Important symbols/configuration**:
  - `use strict;`, `$prog = 'tr'`.
  - Locale-neutral output expectations via `@ENV{qw(LANGUAGE LANG LC_ALL)} = ('C') x 3`.
  - `$map_all_to_1` stores shared expected error text.
  - `@Tests` contains declarative cases: `[id, args..., {IN=>...}, {OUT=>...}, optional {ERR=>...}, {EXIT=>...}]`.
  - `@Tests = triple_test \@Tests;` expands each case variant.
  - Filters to `triple_test`-generated stdin variants only: `grep { $_->[0] =~ /\.[pr]$/ }`.
  - Executes through `run_tests(...)`; exits nonzero on aggregate failures.
- **Dependencies**:
  - Perl test harness functions `triple_test` and `run_tests` (provided by coreutils test infrastructure).
  - `tr` executable under test.
  - Stable C-locale diagnostics for strict error-message matching.
- **Integration role**:
  - Broad regression suite used by coreutils CI/release validation for `tr`.
  - Encodes behavioral contracts for BSD-default and POSIX forms (`[c*]`, `-t`, `-c/-C`, class/equivalence/repetition syntax).
  - Documents bug history inline by preserving reproducer tests.
- **Risks**:
  - Diagnostic-string assertions are brittle to wording changes.
  - Complex quoting/escape-heavy test arguments can be hard to maintain and easy to break during edits.
  - The `.r/.p` suffix filter assumes `triple_test` naming conventions; harness changes could silently alter coverage.
- **Study notes**:
  - Read tests by feature clusters: set-length rules, class semantics, complement-domain constraints, repeat-count parsing, and portability warnings.
  - Compare paired cases that differ only by POSIX/BSD syntax to understand intended compatibility behavior.
  - Historical “would assert/abort” tests mark high-value parser/state-machine guardrails.

