# Research: sources/base-system/coreutils/tests/filefrag-extent-compare

Source group: `group-001169-815ad6ba89b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/tests/Coreutils.pm`

- **Purpose:** Core Perl test harness module for many coreutils tests; exports `run_tests`, `triple_test`, `getlimits`.
- **Important symbols/config:**  
  - Test spec types: `IN`, `IN_PIPE`, `OUT`, `ERR`, `AUX`, `CMP`, `EXIT`, `PRE`, `POST`, `OUT_SUBST`, `ERR_SUBST`, `ENV`, `ENV_DEL`.  
  - `run_tests(...)` validates test specs, creates temp/input files, executes command, checks exit/stdout/stderr and file comparisons, supports pre/post hooks and env mutation.  
  - `triple_test(...)` auto-generates stdin/pipe variants from single-`IN` tests.  
  - `getlimits()` parses `getlimits` program output into a hash.
- **Dependencies:** Perl core modules (`FileHandle`, `File::Compare`, `Text::ParseWords`) plus `CuSkip` at runtime (`CuSkip::skip`), external tools (`diff`, `cat`, tested program itself).
- **Integration role:** Primary reusable execution layer for Perl-based test scripts, wired by `local.mk` via `-MCoreutils`.
- **Risks:**  
  - Uses shell command strings (`system $cmd_str`) and `eval` for substitution expressions; malformed specs can be dangerous.  
  - Global temp tracking and cleanup is best-effort; several `FIXME` markers note interrupt/cleanup/refactor gaps.  
  - Some behavior assumes GNU-ish tools/semantics (`diff -c`, quoting patterns, fd behavior).
- **Study notes:** Read `run_tests` control flow first (spec parse → exec → compare → cleanup). Then map how test scripts construct specs and where `@AUX@/@OUT@/@ERR@` token replacement is used.

## FILE: `sources/base-system/coreutils/tests/CuSkip.pm`

- **Purpose:** Standard “skip test” helper; prints diagnostic and exits `77`.
- **Important symbols/config:** `skip($msg)` warns to stderr and duplicates message to hardcoded FD `9`, then `exit 77`.
- **Dependencies:** Perl IO ops; expects harness to have FD `9` open to original stderr.
- **Integration role:** Called by tests/harness (`Coreutils.pm` and scripts) to mark skipped tests in automake semantics.
- **Risks:** Hardcoded fd `9` may drift from harness config (`FIXME` notes this).
- **Study notes:** Keep skip semantics (`77`) consistent across shell/perl helpers.

## FILE: `sources/base-system/coreutils/tests/CuTmpdir.pm`

- **Purpose:** Creates and `chdir`s into per-test temp dir; hardens cleanup, including signal paths.
- **Important symbols/config:**  
  - `import($prefix)` sets up signal handlers (`INT/TERM/HUP`), creates temp dir via `File::Temp::tempdir("$prefix.tmp-XXXX", CLEANUP=>1)`.  
  - `chmod_tree()` recursively chmods directories to `0700` before cleanup to avoid permission-blocked deletion.  
  - `END` block leaves temp dir (`chdir ..`) then performs permission fixup.
- **Dependencies:** `File::Temp`, `File::Find`, optional `Cwd`.
- **Integration role:** Loaded for Perl tests via `local.mk` (`-M"CuTmpdir qw($$f)"`) to isolate each test’s working directory.
- **Risks:** Cleanup behavior depends on process/signal flow; prefix untaint regex is restrictive and may skip unusual path names.
- **Study notes:** Understand interaction of `CLEANUP => 1` with explicit chmod/END safeguards.

## FILE: `sources/base-system/coreutils/tests/GNUmakefile`

- **Purpose:** Compatibility shim for legacy `tests/`-local invocations after non-recursive make migration.
- **Important symbols/config:**  
  - `all` target intentionally errors with guidance.  
  - `check` target re-invokes parent make: `cd .. && $(MAKE) check ... SUBDIRS=.`.  
  - Prefixes provided `TESTS` entries with `tests/`.
- **Dependencies:** Parent makefile structure and non-recursive test targets.
- **Integration role:** Keeps old workflows functional while centralizing real logic at top-level.
- **Risks:** Assumes caller intent around `TESTS`; wrapper behavior can mask confusion when paths are already prefixed.
- **Study notes:** Treat as dispatch glue, not primary test definition.

## FILE: `sources/base-system/coreutils/tests/d_type-check`

- **Purpose:** Python probe for meaningful `dirent.d_type` support in current filesystem/OS.
- **Important symbols/config:**  
  - Uses `ctypes` to call `opendir/readdir` and inspect `d_type`.  
  - Verifies `"."/".."` as `DT_DIR` and a temp file as `DT_REG` (or detects useful non-unknown types).  
  - Exit `0` on useful support, else `1`.
- **Dependencies:** Python, libc ABI assumptions for `struct dirent`, writable current directory.
- **Integration role:** Feature gate for tests that rely on reliable `d_type` behavior (notably ls-related optimizations/tests).
- **Risks:** Broad `except` swallows diagnostics; `dirent` layout assumptions are platform-sensitive.
- **Study notes:** Results are intentionally conservative; failure means “don’t rely on d_type”.

## FILE: `sources/base-system/coreutils/tests/envvar-check`

- **Purpose:** Sanitizes environment by rejecting known variables that perturb test behavior.
- **Important symbols/config:**  
  - Detects usable `unset` implementation (`as_unset`).  
  - Iterates a curated variable list (`LANGUAGE`, `TERM`, block-size vars, `POSIXLY_CORRECT`, etc.), unsets and verifies non-presence.  
  - Exits `1` if any remain set.
- **Dependencies:** POSIX shell behavior; used inside test harness environment setup.
- **Integration role:** Early guard in `TESTS_ENVIRONMENT` to preserve deterministic test outcomes.
- **Risks:** Variable list must be maintained; omissions can allow hidden flakiness.
- **Study notes:** Pair with `lang-default` to understand locale/environment normalization strategy.

## FILE: `sources/base-system/coreutils/tests/filefrag-extent-compare`

- **Purpose:** Compares extent layouts from `filefrag -v` output summaries.
- **Important symbols/config:**  
  - Expects exactly two input lines containing `L_BLK LEN` pairs.  
  - `merge_extents` coalesces adjacent extents before comparison.  
  - Allows last-extent length mismatch (documented XFS/kernel quirk), but requires start block match.
- **Dependencies:** Perl runtime; upstream pipeline must preformat input (awk helper shown in comments).
- **Integration role:** Specialized validator for sparse/reflink/copy extent-sensitive tests.
- **Risks:** Strict input contract; any upstream formatting drift causes hard failure.
- **Study notes:** Key nuance is normalization + tolerated last-extent size variance.

## FILE: `sources/base-system/coreutils/tests/lang-default`

- **Purpose:** Forces deterministic locale behavior for tests.
- **Important symbols/config:** Sets `LC_ALL=C`; unsets `LANGUAGE`, `NLSPATH`, and other locale categories.
- **Dependencies:** Shell env semantics.
- **Integration role:** Sourced first in `TESTS_ENVIRONMENT`.
- **Risks:** Masks locale-specific bugs unless dedicated locale tests override env intentionally.
- **Study notes:** Baseline for all tests unless scripts explicitly set locale vars.

## FILE: `sources/base-system/coreutils/tests/local.mk`

- **Purpose:** Main automake test orchestration file for coreutils test suite.
- **Important symbols/config:**  
  - Defines `TESTS = $(all_tests) $(factor_tests)` and `root_tests`.  
  - Configures compilers/runners for `.sh/.pl`, including Perl fallback (`tests/no-perl`).  
  - `TESTSUITE_PERL_OPTIONS` injects `CuSkip`, `Coreutils`, `CuTmpdir`.  
  - `TESTS_ENVIRONMENT` sources `lang-default` and `envvar-check`, exports build/test metadata, sets `PATH`, opens fd `9>&2`.  
  - Includes massive curated `all_tests`/`all_root_tests`, factor test generation rules, extra distributed fixtures (`pr_data`).
- **Dependencies:** Automake harness conventions, shell, perl availability, built binaries, top-level make vars.
- **Integration role:** Central integration point connecting helper scripts/modules to all test execution.
- **Risks:** High coupling and size increase maintenance risk; environment/export changes can cause suite-wide regressions.
- **Study notes:** For behavior debugging, inspect `TESTS_ENVIRONMENT`, runner selection, and specific test list ordering comments first.

## FILE: `sources/base-system/coreutils/tests/no-perl`

- **Purpose:** Perl-runner fallback script that marks Perl tests as skipped.
- **Important symbols/config:** Emits skip message to fd `9`; exits `77`.
- **Dependencies:** Harness must route fd `9` to user-visible stderr/log stream.
- **Integration role:** Used when `HAVE_PERL` is false (`local.mk` sets `TESTSUITE_PERL` to this script).
- **Risks:** If fd `9` is unavailable, diagnostic visibility degrades.
- **Study notes:** Keeps suite semantics consistent instead of failing hard without Perl.

## FILE: `sources/base-system/coreutils/tests/other-fs-tmpdir`

- **Purpose:** Finds/creates a writable temp dir on a different filesystem than current directory.
- **Important symbols/config:**  
  - Candidate dirs from `CANDIDATE_TMP_DIRS` or default list.  
  - Compares filesystem IDs via `stat -c %d`.  
  - Creates `$d/tmp$$`; sets `other_partition_tmpdir` or calls `skip_` with guidance.
- **Dependencies:** `stat`, writable candidate dirs, `skip_` helper from surrounding test framework (`init.sh` context).
- **Integration role:** Shared setup helper for cross-filesystem behavior tests (rename/mv/cp/etc. semantics).
- **Risks:** Depends on GNU `stat` options and environment topology; may skip often in constrained/container setups.
- **Study notes:** Always source after `init.sh` so `skip_` exists and cleanup helpers are available.

## FILE: `sources/base-system/coreutils/tests/sample-test`

- **Purpose:** Template/skeleton for writing new shell tests.
- **Important symbols/config:** Shows standard pattern: source `tests/init.sh`, `path_prepend_`, `print_ver_`, expected-output file, `compare`, `Exit $fail`.
- **Dependencies:** Test framework helpers from `init.sh`.
- **Integration role:** Documentation-by-example for contributors; not a real test (`FIXME` placeholders).
- **Risks:** If copied without replacing placeholders, creates meaningless tests.
- **Study notes:** Useful for required structure and helper idioms, but verify against modern nearby real tests before cloning.

## FILE: `sources/base-system/coreutils/tests/seek-data-capable`

- **Purpose:** Python capability probe for `lseek(..., SEEK_DATA)` semantics on empty file.
- **Important symbols/config:**  
  - Accepts one file path argument (expected empty file).  
  - Determines `SEEK_DATA` constant with OS fallback (Darwin special-case).  
  - Success condition: `os.lseek(..., SEEK_DATA)` raises `ENXIO` on empty file; exits `0` then.
- **Dependencies:** Python `os/errno/platform`; filesystem/kernel support for sparse seek semantics.
- **Integration role:** Gate for tests requiring reliable `SEEK_DATA` behavior.
- **Risks:** Minimal diagnostics on failure; portability quirks across Python/OS combinations.
- **Study notes:** Interprets capability semantically (correct error behavior), not just constant availability.

