# Research: sources/base-system/coreutils/tests/csplit/csplit-suppress-matched.pl

Source group: `group-001180-4619cdc97f17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/csplit/csplit-1000.sh`

**Purpose**
- Regression test for a historical heap overrun in `csplit` filename generation when many output files are created.

**Important symbols/config**
- `seq 1000 | csplit - '/./' '{*}'`: forces many splits from stdin.
- Checks `xx1000` exists and `xx1001` does not, validating exact boundary behavior.
- Comment documents pre-8.7 bug: 1-byte overrun of a 6-byte `filename_space` buffer.

**Dependencies**
- Coreutils test harness: `tests/init.sh`, `path_prepend_`, `print_ver_`, `fail`, `Exit`.
- Runtime tools: `seq`, `test`, `csplit`.

**Integration role**
- Safety regression in `csplit` suite focused on output filename index growth and off-by-one behavior.

**Risks**
- Not memory-instrumented here; it verifies symptom/boundary output rather than directly detecting heap corruption.
- Assumes default output prefix (`xx`) and naming width behavior remain stable.

**Study notes**
- Pair with memory-checking runs (ASan/Valgrind) for stronger coverage of the original class of bug.


## `sources/base-system/coreutils/tests/csplit/csplit-heap.sh`

**Purpose**
- Ensures `csplit` memory usage remains bounded under large streamed input.

**Important symbols/config**
- `vm=$(get_min_ulimit_v_ csplit -z f %n%1)`: discovers baseline minimum virtual memory.
- `ulimit -v $(($vm + 40000))`: applies a constrained memory ceiling.
- Stress input: `yes | head -n2500000; echo n` piped to `csplit -z - %n%1`.

**Dependencies**
- Test harness helpers: `get_min_ulimit_v_`, `skip_`, `framework_failure_`.
- Shell support for `ulimit -v`.
- Coreutils utilities: `yes`, `head`, `csplit`.

**Integration role**
- Non-functional resource regression test guarding against unbounded heap growth for long streams.

**Risks**
- Threshold (`+40000`) may be platform-sensitive.
- Explicitly skipped when `ulimit` unsupported or ASan is enabled, so some environments lose this coverage.

**Study notes**
- Good candidate to compare with allocator/ASan builds to tune headroom and reduce false positives.


## `sources/base-system/coreutils/tests/csplit/csplit-io-err.sh`

**Purpose**
- Verifies `csplit` behavior on write I/O failure (`ENOSPC`) and cleanup semantics.

**Important symbols/config**
- `cp -sf /dev/full xx01`: forces write failures to second output file path.
- Expected stderr line: `csplit: xx01: $ENOSPC`.
- `returns_ 1 csplit - 1`: asserts failure exit code.
- Confirms broken file cleanup (`xx01` removed) but directory with same name is preserved.

**Dependencies**
- Harness: `getlimits_` (for `$ENOSPC`), `returns_`, `compare`, `skip_`.
- Linux-like `/dev/full` availability.

**Integration role**
- Error-path correctness test for output creation, failure reporting, and cleanup policy.

**Risks**
- Portability: systems without `/dev/full` skip.
- Message-format coupling can make test brittle if diagnostics wording changes.

**Study notes**
- Explicitly distinguishes file cleanup from directory non-removal, which documents intended safety behavior.


## `sources/base-system/coreutils/tests/csplit/csplit-suppress-matched.pl`

**Purpose**
- Comprehensive behavioral matrix for `--suppress-matched` across regex and line-number splits, including interactions with `-z`.

**Important symbols/config**
- `@csplit_tests`: declarative cases with `IN_PIPE` and expected per-file `OUTPUTS`.
- Dynamic conversion layer builds Coreutils-compatible `PRE`/`CMP`/`POST` checks:
- `PRE`: `unlink glob "./xx??"` cleanup.
- `CMP`: one expected content assertion per generated `xxNN`.
- `POST`: fails on extraneous next file (`xxNN`).
- Environment forced to `C` locale for stable diagnostics/content behavior.

**Dependencies**
- Perl test framework functions `getlimits`, `run_tests` (provided externally by coreutils Perl harness).
- `csplit` executable and `xxNN` output naming convention.

**Integration role**
- High-value semantic test coverage for subtle splitting rules:
- matched-line inclusion/exclusion,
- offsets (`/re/1`, `/re/-1`),
- repeated matches (`{*}`, `{2}`),
- consecutive delimiters and trailing delimiter cases,
- numeric split points plus empty-file elision.

**Risks**
- Assumes each case hash has one key (`each %$e` usage); malformed multi-key hashes could misbehave.
- Tight coupling to output file naming and exact content/newline semantics can be fragile across major behavior changes.

**Study notes**
- The transformation pattern is reusable for other tools that emit file series and need strict “no extra files” assertions.


## `sources/base-system/coreutils/tests/csplit/csplit.sh`

**Purpose**
- Legacy and regression grab-bag for `csplit` correctness, diagnostics, and historical crash/assertion bugs.

**Important symbols/config**
- Covers multiple known regressions with inline history notes (assertion failure, infinite loop, aborts, freed-buffer reads).
- Validates stdout split-size reports and stderr warnings/errors with `compare`.
- Exercises format string behavior: `-b '%0#6.3x'`.
- Boundary/error cases: `0`, decreasing line numbers, equal line numbers, out-of-range.
- Long-line stress (`8199` chars) ensures buffer-resize safety.
- Newer check: empty input should not create `xx00` (comment references behavior up to `<= 9.5`).

**Dependencies**
- Shell harness (`tests/init.sh`) and helper functions (`compare`, `Exit`, `fail`).
- Core commands: `echo`, `printf`, `cat`, `rm`, `touch`, `cp`, `csplit`.

**Integration role**
- Core smoke/regression suite establishing baseline stability for parsing, splitting semantics, diagnostics, and file emission side effects.

**Risks**
- Monolithic script can obscure which specific historical bug regressed without per-case isolation.
- Error-string exact matches may need adjustment for wording/localization changes (mitigated partly by harness conventions).

**Study notes**
- Useful as chronological bug map; comments identify affected historical versions and expected fixed behavior boundaries.

