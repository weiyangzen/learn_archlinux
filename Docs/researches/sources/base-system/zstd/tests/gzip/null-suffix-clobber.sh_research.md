# Research: sources/base-system/zstd/tests/gzip/null-suffix-clobber.sh

Source group: `group-009631-1c7d8f3777e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/gzip/Makefile`
- **Purpose:** Defines the gzip-compat test entrypoint for zstd’s `gzip` shim and selects which tests run by default.
- **Important symbols/config:** `PRGDIR=../../programs`; exports `PATH:=.:$(PATH)` so local `gzip` symlink is preferred; `all` targets enumerate selected regression tests.
- **Dependencies:** Requires `make`, `uname`, `test-driver.sh`, per-test `*.sh`, and a buildable `$(PRGDIR)/zstd`.
- **Integration role:** `zstd` target builds zstd and symlinks `gzip -> ../../programs/zstd`, so scripts exercise zstd’s gzip mode, not system gzip.
- **Risks:** OS-gated `test-%` rule only activates on listed Unix-like kernels; unsupported hosts may silently skip these pattern-driven tests.

### `sources/base-system/zstd/tests/gzip/gzip-env.sh`
- **Purpose:** Validates legacy `GZIP` env var behavior: accepts only a restricted option subset.
- **Important symbols/config:** Uses `GZIP=$badopt`/`GZIP=$goodopt` loops; expected pass/fail controlled through `fail`.
- **Dependencies:** `init.sh` harness (`framework_failure_`, `compare`, `Exit`), `gzip`.
- **Integration role:** Guards compatibility with GNU gzip’s obsolete-but-supported env option parsing.
- **Risks:** Option policy is strict and historical; behavior drift in zstd gzip mode will fail this test quickly.

### `sources/base-system/zstd/tests/gzip/helin-segv.sh`
- **Purpose:** Regression for an old crash case (`gzip -d` segfault on crafted input).
- **Important symbols/config:** Writes specific bytes to `helin.gz`; expects decoded output `\0\0`.
- **Dependencies:** `init.sh`, `gzip -dc`.
- **Integration role:** Ensures malformed/edge compressed streams do not crash decoder.
- **Risks:** Fixture is minimal and narrow; catches one bug shape, not generalized fuzz safety.

### `sources/base-system/zstd/tests/gzip/help-version.sh`
- **Purpose:** Large conformance sweep for `--help`/`--version` and basic successful invocation across many built programs, including gzip helper scripts.
- **Important symbols/config:** Requires `built_programs` and `VERSION`; many `*_setup` functions define per-tool safe args; expected failure status map for `/dev/full` writes.
- **Dependencies:** `init.sh`, shell utilities, many coreutils-like programs, gzip-family wrappers (`zgrep`, `zdiff`, etc.).
- **Integration role:** Cross-program UX/exit-code contract test; also sanity-checks bug-report string presence and version consistency.
- **Risks:** Environment-sensitive (available tools, locale, `/dev/full`, shell quirks); can fail for host reasons unrelated to zstd gzip core.

### `sources/base-system/zstd/tests/gzip/hufts-segv.gz`
- **Purpose:** Binary malformed gzip fixture used to reproduce historical “hufts” invalid-data handling issues.
- **Important symbols/config:** Opaque compressed bytes; consumed by `hufts.sh`.
- **Dependencies:** None standalone; interpreted only through `gzip -dc`.
- **Integration role:** Externalized corpus sample for decoder robustness regression.
- **Risks:** Binary blob is not self-describing; intent depends on accompanying script/comments.

### `sources/base-system/zstd/tests/gzip/hufts.sh`
- **Purpose:** Verifies invalid compressed data yields clean failure and expected diagnostic, not crash/misdecode.
- **Important symbols/config:** Expects stderr normalized to `...: invalid compressed data--format violated`; expects exit code `1`.
- **Dependencies:** `init.sh`, `gzip`, `sed`, `compare`, fixture `hufts-segv.gz`.
- **Integration role:** Checks error-path semantics (output empty, stderr message stable enough after prefix strip).
- **Risks:** Diagnostic text matching is brittle across localization/message wording changes.

### `sources/base-system/zstd/tests/gzip/init.cfg`
- **Purpose:** Pre-init harness override config.
- **Important symbols/config:** `stderr_fileno_=9` for parallel-test diagnostics routing.
- **Dependencies:** Sourced by `init.sh`.
- **Integration role:** Aligns with Automake `TESTS_ENVIRONMENT` fd redirection conventions.
- **Risks:** If fd 9 is not set by runner, warning routing behavior may degrade.

### `sources/base-system/zstd/tests/gzip/init.sh`
- **Purpose:** Full shell test harness: tempdir lifecycle, portability glue, compare helpers, failure/skip APIs, shell re-exec selection.
- **Important symbols/config:** `Exit`, `fail_`, `skip_`, `framework_failure_`, `compare`, `path_prepend_`, `mktempd_`, trap-based cleanup; optional `.exe` shim aliases.
- **Dependencies:** POSIX shell plus `diff/cmp/sed/mkdir/mktemp/dd/tr/gzip` and others; optional alternate shells.
- **Integration role:** Shared foundation all test scripts rely on for deterministic setup and reporting.
- **Risks:** Complex portability logic; small shell differences can affect behavior. Re-exec and tempdir code are critical-path for every test.

### `sources/base-system/zstd/tests/gzip/keep.sh`
- **Purpose:** Tests `--keep` semantics for compress/decompress and checks verbose creation message.
- **Important symbols/config:** Loops over `k in --keep ''`; dynamic operator selection (`op='||'` vs `op='&&'`) to assert retention/removal behavior.
- **Dependencies:** `init.sh`, `gzip`, `compare`.
- **Integration role:** Confirms file lifecycle behavior and user-visible logging compatibility.
- **Risks:** Message substring check (`created in.gz`) can be locale/version sensitive.

### `sources/base-system/zstd/tests/gzip/list.sh`
- **Purpose:** Exercises `gzip -l` listing behavior and pipeline consistency.
- **Important symbols/config:** Ensures `gzip -l` fails on plain file, then compares direct vs piped listing output for `.gz`.
- **Dependencies:** `init.sh`, `gzip`, `cat`, `compare`.
- **Integration role:** Validates metadata listing path and stdout stability under pipe.
- **Risks:** `fail` is never explicitly initialized here; final `Exit $fail` relies on shell behavior when unset.

### `sources/base-system/zstd/tests/gzip/memcpy-abuse.sh`
- **Purpose:** Regression for historical overlap-unsafe `memcpy` behavior during inflate.
- **Important symbols/config:** Generates >32KiB patterned data (`wxy%032767d`) to trigger window-copy edge.
- **Dependencies:** `init.sh`, `tee`, `gzip`, `compare`.
- **Integration role:** Decoder correctness/safety test for overlapping back-reference handling.
- **Risks:** Single crafted pattern; broader overlapping-copy cases still require other tests/fuzzing.

### `sources/base-system/zstd/tests/gzip/mixed.sh`
- **Purpose:** Verifies `gzip -cdf` handling of mixed compressed/uncompressed streams and many size boundaries.
- **Important symbols/config:** Tests several concatenation forms; iterates `sizes` including 32KiB+64 boundary and 128KiB ±1.
- **Dependencies:** `init.sh`, `gzip`, `expr`, `compare`.
- **Integration role:** High-value behavior check for “act like cat when possible” and stream-boundary robustness.
- **Risks:** One known case (plain then compressed) is commented as currently failing/skipped, documenting a known limitation.

### `sources/base-system/zstd/tests/gzip/null-suffix-clobber.sh`
- **Purpose:** Regression for `-S ''` invalid suffix handling that previously clobbered files.
- **Important symbols/config:** Uses `---presume-input-tty` and scripted `yes` input; expects exact `gzip: invalid suffix ''`.
- **Dependencies:** `init.sh`, `gzip`, `compare`.
- **Integration role:** Protects destructive-path safety when suffix parsing fails.
- **Risks:** Exact stderr text match can be fragile across implementations/locales.

### `sources/base-system/zstd/tests/gzip/stdin.sh`
- **Purpose:** Confirms `-` filename is interpreted as stdin repeatedly.
- **Important symbols/config:** `gzip -dc in - in < in` should produce concatenated `aaa`.
- **Dependencies:** `init.sh`, `gzip`, `compare`.
- **Integration role:** Validates argument parsing and stream source semantics.
- **Risks:** Subtle stdin consumption/order bugs would surface here; test is concise and targeted.

### `sources/base-system/zstd/tests/gzip/test-driver.sh`
- **Purpose:** Generic Automake-style test runner producing `.log` and `.trs` plus colored console status.
- **Important symbols/config:** Mandatory options `--test-name`, `--log-file`, `--trs-file`; maps exit codes to PASS/FAIL/SKIP/XFAIL/XPASS/ERROR; `enable_hard_errors` remaps 99→1.
- **Dependencies:** POSIX shell; invoked by `Makefile` for each `test-%`.
- **Integration role:** Normalizes result reporting for gzip test scripts and integrates with harness tooling.
- **Risks:** Strict `set -u` can break if caller omits expected vars/options.

### `sources/base-system/zstd/tests/gzip/trailing-nul.sh`
- **Purpose:** Checks tolerance policy for trailing bytes: one trailing NUL accepted, extra/other trailing byte rejected.
- **Important symbols/config:** Uses files `0.gz`, `00.gz`, `1.gz`; expects exit status equal to loop token (`0`, `00`, `1` interpreted numerically).
- **Dependencies:** `init.sh`, `gzip`, `compare`.
- **Integration role:** Encodes nuanced EOF/trailing-garbage compatibility behavior.
- **Risks:** Exit-status assertion style is compact but non-obvious (`00` equals `0`); easy to misread.

### `sources/base-system/zstd/tests/gzip/unpack-invalid.sh`
- **Purpose:** Ensures invalid “unpack” inputs fail rather than producing garbage output.
- **Important symbols/config:** Two large octal-escaped byte sequences written to `in`; command should fail each time.
- **Dependencies:** `init.sh`, `gzip`.
- **Integration role:** Corrupt-input safety regression for a specific decoder path.
- **Risks:** `fail` is overwritten per iteration; only last case determines final outcome, so earlier-case failure can be masked.

### `sources/base-system/zstd/tests/gzip/z-suffix.sh`
- **Purpose:** Validates custom suffix workflow (`-Sz` for compress/decompress).
- **Important symbols/config:** Expects `F -> Fz` on compress and reverse on decompress, content preserved vs `G`.
- **Dependencies:** `init.sh`, `gzip`, `compare`.
- **Integration role:** Covers non-default suffix option compatibility.
- **Risks:** Likely typo `compare F G || fail\1` (should be `fail=1`) can prevent proper failure accounting.

### `sources/base-system/zstd/tests/gzip/zdiff.sh`
- **Purpose:** Regression for `zdiff` comparing compressed files.
- **Important symbols/config:** Checks non-equal case returns status `1` with expected diff text; equal case returns success with no output.
- **Dependencies:** `init.sh`, `gzip`, `zdiff`, `compare`.
- **Integration role:** Verifies wrapper correctness around decompression + diff plumbing.
- **Risks:** Diff output format is assumed classic (`1c1` block), which may vary with non-GNU diff variants.

### `sources/base-system/zstd/tests/gzip/zgrep-context.sh`
- **Purpose:** Confirms `zgrep -15` context option works like `grep -15`.
- **Important symbols/config:** Local fallback `seq()` function; skips (`77`) if host grep lacks context option support.
- **Dependencies:** `init.sh`, `gzip`, `awk`, `grep`/`$GREP`, `zgrep`.
- **Integration role:** Option-forwarding regression test for zgrep wrapper.
- **Risks:** Host grep feature detection influences skip/pass; test portability handled explicitly.

### `sources/base-system/zstd/tests/gzip/zgrep-f.sh`
- **Purpose:** Ensures `zgrep -f -` pattern-from-stdin behavior matches grep, plus regressions for process substitution and `-e -`.
- **Important symbols/config:** Main check compares output to pattern file; bash-only block tests `<(cat n)`.
- **Dependencies:** `init.sh`, `gzip`, `zgrep`, optional bash non-POSIX mode.
- **Integration role:** Validates tricky option/stdin interaction in zgrep script wrapper.
- **Risks:** Conditional bash path means some regressions are only covered when bash supports that mode.

### `sources/base-system/zstd/tests/gzip/zgrep-signal.sh`
- **Purpose:** Verifies zgrep exits with signal-style status when downstream pipeline is SIGPIPE-terminated.
- **Important symbols/config:** Perl+POSIX helper `write_to_dangling_pipe` creates dangling stdout pipe and default SIGPIPE handling; baseline status learned from `cat`.
- **Dependencies:** `init.sh`, `perl` with POSIX, `gzip`, `zgrep`.
- **Integration role:** Ensures wrapper propagates signal termination behavior correctly.
- **Risks:** Hard dependency on usable Perl module; otherwise test skips.

### `sources/base-system/zstd/tests/gzip/znew-k.sh`
- **Purpose:** Checks `znew -K` works without `compress(1)` by shadowing `compress` with a failing stub.
- **Important symbols/config:** Creates executable `compress` that always fails; uses long basename `123456.Z`; asserts source `.Z` file is kept.
- **Dependencies:** `init.sh`, `gzip`, `znew`, shell file ops.
- **Integration role:** Validates standalone conversion path and `-K` retention semantics.
- **Risks:** Assumes `PATH` precedence via `path_prepend_ .` to intercept `compress`; environment PATH issues could weaken the check.

