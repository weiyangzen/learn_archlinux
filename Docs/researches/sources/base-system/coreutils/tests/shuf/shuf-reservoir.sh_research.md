# Research: sources/base-system/coreutils/tests/shuf/shuf-reservoir.sh

Source group: `group-001221-bc60860930e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/shuf/shuf-reservoir.sh`

- **Purpose**
  - Stress-test `shuf` reservoir-sampling paths for memory behavior and allocation boundaries, not statistical randomness.
  - Detect segfaults/leaks across many input/output-size combinations.

- **Important symbols / configuration**
  - `expensive_`, `require_valgrind_`: marks as costly test and requires Valgrind availability.
  - `leaklevel`: set to `full` only when `#define lint 1` is present in `"$CONFIG_HEADER"`, otherwise `summary`.
  - `run_shuf_n INPUT_LINES OUTPUT_LINES`: core helper running `seq | valgrind shuf -n ... -o ...`, then validating line count and uniqueness.
  - `TEST_LINES="0 1 5 1023 1024 1025 3071 3072 3073"`: targets allocator batch edges (1024-related boundaries).
  - Final loop runs full cross-product of `IN_N x OUT_N`; sets `fail=1` on any failing pair.

- **Dependencies**
  - Harness helpers from `tests/init.sh` (`path_prepend_`, `print_ver_`, `framework_failure_`, `Exit`).
  - External tools: `valgrind`, `seq`, `grep`, `sort`, `wc`, shell utilities.

- **Integration role**
  - Memory-safety regression coverage for `shuf` reservoir mode, complementing functional/randomness tests.
  - Especially useful for catching size-sensitive allocation bugs that normal correctness tests may miss.

- **Risks / limitations**
  - Explicitly does **not** validate randomness quality.
  - Relies on Valgrind behavior and runtime environment; may be slow/flaky on constrained systems.
  - Numeric-line validation (`grep/sort -un`) assumes expected numeric output format only.

- **Study notes**
  - Key historical intent is around allocation chunk transitions (`1023/1024/1025`, `3071/3072/3073`).
  - Good file to inspect when debugging `shuf -n` crashes/leaks with large or mismatched input/output counts.

---

### `sources/base-system/coreutils/tests/shuf/shuf.sh`

- **Purpose**
  - Broad behavioral/regression test suite for `shuf`: permutation properties, option semantics, error handling, resource limits, and historical crash/infloop regressions.

- **Important symbols / configuration**
  - Harness setup: `getlimits_`, `uses_strace_`, `print_ver_`.
  - `strace ... inject=getrandom:error=ENOSYS`: verifies graceful fallback when `getrandom` is unavailable.
  - `shuf_rand() { setarch -R shuf -i 1-$UINTMAX_MAX -n 1; }`: checks randomness is not ASLR-only.
  - Stress/edge checks:
    - `timeout 10 shuf -i1-$SIZE_MAX -n2` for efficient small-`n` behavior.
    - `ulimit -v` memory-exhaustion exit-path checks.
    - `--zero-terminated`, `-r -n 0`, closed stdin (`<&-`), unreadable file with `-n0`.
    - Repeated-option semantics (`-n` smallest wins; multiple `-o`/`--random-source` rejected).
  - Regression markers in comments for older coreutils versions (core dumps, infinite loop, NUL terminator bug, stdin-closed issue).

- **Dependencies**
  - `tests/init.sh` helpers (`compare`, `returns_`, `framework_failure_`, `get_min_ulimit_v_`, `Exit`, etc.).
  - External tools: `strace`, `setarch`, `seq`, `sort`, `fmt`, `cmp`, `timeout`, `head`, `paste`, `sed`, `cut`, `wc`, `printf`, `chmod`, `touch`.

- **Integration role**
  - Primary end-to-end test for `shuf` CLI contract and robustness.
  - Acts as a guardrail against regressions in parsing, output invariants, repeat mode, and failure-mode exit codes.

- **Risks / limitations**
  - Several checks are probabilistic (randomness/permutation sanity), so tiny false-fail probability remains.
  - Environment-sensitive pieces (`strace`, `setarch`, limits, permissions) can affect portability.
  - Not a formal RNG-quality test; mostly functional and regression-oriented.

- **Study notes**
  - Useful map of `shuf` feature surface: `-i`, `-e`, `-n`, `-r/--repeat`, `--random-source`, `--zero-terminated`, `-o`.
  - Commented historical bug references make this file a quick index of previously fragile behaviors.

