# Research: sources/base-system/coreutils/tests/pwd/pwd-option.sh

Source group: `group-001214-c0cfd4f3cdaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/pwd/argument.sh`

**Purpose**
- Verifies `pwd` behavior when passed a non-option argument, specifically that output stays correct and a warning is emitted.

**Important symbols / configuration**
- `init.sh` harness setup via `. "${srcdir=.}/tests/init.sh"`.
- `path_prepend_ ./src` forces testing the just-built `pwd`.
- `base=$(env pwd)` captures starting absolute directory.
- Expected stderr: `pwd: ignoring non-option arguments`.
- Expected stdout: `$base/a/b/c`.
- `compare exp-out out` and `compare exp-err err` enforce exact output matching.

**Dependencies**
- Coreutils test harness functions: `print_ver_`, `getlimits_`, `framework_failure_`, `compare`, `Exit`.
- Shell utilities: `env`, `mkdir`, `cd`, redirection.

**Integration role**
- Regression/compatibility test for CLI argument parsing policy in `pwd`.
- Ensures warning text and success path remain stable across refactors.

**Risks**
- Brittle against localized/changed diagnostic text (`exp-err` exact string match).
- Assumes stderr wording is canonical and unchanged.

**Study notes**
- This test encodes the GNU behavior “ignore non-option args with warning” rather than treating extra args as hard failure.
- `env pwd` avoids shell built-in `pwd` interference.

---

### `sources/base-system/coreutils/tests/pwd/pwd-long.sh`

**Purpose**
- Stress-tests `pwd` in extremely deep paths (path length beyond typical `PATH_MAX`) and exercises fallback logic when `getcwd` syscall is unavailable.

**Important symbols / configuration**
- `uses_strace_`, `require_readable_root_`, `require_perl_` gate environment prerequisites.
- `no_sys_getcwd()` uses `strace ... -e fault=all:error=ENOSYS` to force `getcwd` syscall failure when possible.
- Embedded Perl (`-Tw`) does main logic:
  - Builds depth `n=256` using segment name `'z' x 31`.
  - Computes expected relative path of repeated segments.
  - Executes built binary directly: `$abs_top_builddir/src/pwd`.
  - `normalize_to_cwd_relative($actual, $dev, $ino)` resolves bind-mount ambiguity by mapping absolute output to current-CWD-relative suffix via inode/device checks.
- Sanitizes environment (`IFS`, `PATH`) for taint mode safety.

**Dependencies**
- Test harness plus `strace`, Perl, filesystem permissions for deep tree creation.
- `CuSkip` Perl module from test tree (`-I"$abs_srcdir/tests" -MCuSkip`).
- `abs_top_builddir` env var set by harness.

**Integration role**
- High-value robustness test for `pwd` path reconstruction internals under syscall fallback and extreme depth.
- Protects against regressions in physical path traversal, especially in complex mount scenarios.

**Risks**
- Environment-sensitive: can skip on filesystem/path constraints or unusual build dir naming.
- Heavy runtime and deep directory creation may be flaky on constrained CI/filesystems.
- Relies on `strace` fault injection semantics; behavior can vary across platforms.

**Study notes**
- Key insight: expected value comparison is done relative to original CWD identity, not raw absolute string, to avoid false failures in bind-mounted trees.
- Explicitly avoids `CuTmpdir` due to deep-tree cleanup limitations.

---

### `sources/base-system/coreutils/tests/pwd/pwd-option.sh`

**Purpose**
- Validates `pwd` option semantics (`-L`, `-P`, long options), defaults, `POSIXLY_CORRECT`, and fallback behavior when `PWD` is invalid.

**Important symbols / configuration**
- Creates `a/b` and symlink `c -> a/b` to separate logical vs physical paths.
- `base=$(env -- pwd -P)` anchors physical base directory.
- Preconditions:
  - `cd "$base"` and assert `PWD == base`.
  - `cd c` and assert logical `PWD == $base/c`; otherwise `skip_`.
- Output sequence checks:
  - `pwd -L` => logical (`$base/c`).
  - `pwd --logical -P` => physical (`$base/a/b`) showing last option wins.
  - `pwd --physical` => physical.
  - default `pwd` => physical unless `POSIXLY_CORRECT=1`, then logical.
  - invalid/bogus/non-canonical `PWD` with `-L` must silently fall back to physical.

**Dependencies**
- Harness helpers (`framework_failure_`, `skip_`, `compare`, `Exit`) and standard shell/link utilities.
- Behavior of shell-maintained `PWD` variable.

**Integration role**
- Core specification/compatibility coverage for option precedence and env-sensitive defaulting.
- Guards security/correctness path: distrust malformed `PWD` even under `-L`.

**Risks**
- Dependent on shell correctly updating `PWD`; test explicitly skips if shell is non-conforming.
- Symlink behavior and `PWD` semantics can differ on exotic platforms/shells.

**Study notes**
- This test codifies GNU default (`-P`) vs POSIX mode override (`-L` when `POSIXLY_CORRECT`).
- Invalid `PWD` fallback checks are important hardening cases, not just correctness cases.

