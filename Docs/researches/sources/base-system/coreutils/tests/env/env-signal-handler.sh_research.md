# Research: sources/base-system/coreutils/tests/env/env-signal-handler.sh

Source group: `group-001186-4a87f06c2c53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/env/env-S-script.sh`
- **Purpose:** Shell-level integration test for `env -S` when used in shebangs, including long/interpreted shebang parsing beyond kernel shebang-length limits.
- **Important symbols/config:** Uses `dir="$abs_top_builddir/src"` to force testing built binaries; creates a helper `./shebang` launcher that manually parses `#!` and `exec`s interpreter + args; test artifacts `env1..env6`, `exp*`, `out*`; `require_perl_` gates Perl-dependent cases.
- **Dependencies:** `tests/init.sh` harness (`path_prepend_`, `compare`, `skip_`, `framework_failure_`), `env`, `printf`, `sed`, `cut`, `perl`.
- **Integration role:** Validates real-world script invocation semantics for `env -S` (argument splitting, quoting, `\_`, comments, envvar-escaping for Perl) complementing unit-style parser tests.
- **Risks:** Heavily path/quoting sensitive; behavior depends on helper parser correctness (`cut -d' '`) and assumes simple shebang tokenization; whitespace in build paths is explicitly handled via pre-check.
- **Study notes:** Good reference for expected `-S` behavior in shebang context: `"#"` comment truncation, `\_` separator behavior, and escaping `\$ARGV` to avoid env-side variable expansion.

## `sources/base-system/coreutils/tests/env/env-S.pl`
- **Purpose:** Comprehensive parser/behavior matrix for `env -S`, including quoting, escapes, envvar expansion, signal-like edge syntax, and error diagnostics.
- **Important symbols/config:** `$env` path sanitization regex; library-path skip guard (`LD_LIBRARY_PATH`, etc.); locale normalization (`LANGUAGE/LANG/LC_ALL='C'`); platform env cleanup (`__CF_USER_TEXT_ENCODING`, `SYSTEMROOT`, `WINDIR`, `LD_ORIGIN_PATH`); `@Tests` table drives all assertions; auto-generates `*-debug` variants with `--debug`.
- **Dependencies:** Perl harness (`run_tests`, `CuSkip::skip`), built `src/env`, shell execution, platform-specific env behavior assumptions.
- **Integration role:** Main conformance suite for `env -S` grammar and diagnostics; acts as regression protection for parser bugs, quoting semantics, and portability behaviors.
- **Risks:** Very sensitive to exact stderr text and exit codes (`125/126/127` semantics); cross-platform differences are partially normalized but still potential flake points; dense escaping is hard to maintain.
- **Study notes:** Treat this file as canonical spec-by-example for `-S`: supported `${VARNAME}` expansion only, `\c` comment semantics, `\_` rules inside/outside quotes, and expected failures for malformed sequences.

## `sources/base-system/coreutils/tests/env/env-null.sh`
- **Purpose:** Verifies NUL-delimited output mode parity between `env -0/--null` and `printenv -0/--null`.
- **Important symbols/config:** Compares program outputs instead of fixed expected full environments; checks invalid usage (`env -0` with command must fail `125`); tests literal envvar names/values containing newline characters via `printf`.
- **Dependencies:** `tests/init.sh` harness, `env`, `printenv`, stable `PATH`, no active loader-path vars.
- **Integration role:** Ensures null-output feature consistency and CLI error behavior, with portability-aware strategy for unordered/augmented environments.
- **Risks:** Environment-dependent behavior (Cygwin/system-injected vars) mitigated but still relevant; byte-exact output checks can be fragile if output formatting changes.
- **Study notes:** Important portability pattern: compare equivalent tool outputs (`env` vs `printenv`) rather than full environment snapshots when system mutates process env.

## `sources/base-system/coreutils/tests/env/env-signal-handler.sh`
- **Purpose:** Tests signal-handling options in `env`: `--default-signal`, `--ignore-signal`, `--block-signal`, `--list-signal-handling`.
- **Important symbols/config:** Requires `bash` shell (`require_bash_as_SHELL_`) and `trap_sigpipe_or_skip_`; helper `env_ignore_delay_` wraps `timeout` behavior and normalizes stderr capture; retries timing-sensitive cases with `retry_delay_`.
- **Dependencies:** `env`, `seq`, `head`, `timeout`, `sed`, bash `kill` support for `RTMIN/RTMAX`.
- **Integration role:** Regression coverage for POSIX-inherited ignored signal semantics (especially SIGPIPE) and env’s ability to reset/ignore signals before executing commands.
- **Risks:** Timing/OS variability (intermittent failures, extra timeout messages) handled via retries and truncating checked stderr lines; real-time signal support is conditional.
- **Study notes:** Demonstrates why `env --default-signal=PIPE` exists: shell cannot reliably “un-ignore” inherited ignored SIGPIPE for children, but `env` can reset at exec boundary.

## `sources/base-system/coreutils/tests/env/env.sh`
- **Purpose:** General behavior test for `env` core options and execution semantics.
- **Important symbols/config:** Covers env clearing (`-`, `-i`), unset (`-u`), status propagation (`125/126/127`), PATH-based exec resolution, option terminator `--`, handling names with `=`, `--chdir/-C`, and `--argv0` verbose diagnostics.
- **Dependencies:** `tests/init.sh` harness; `env`, `pwd`, `nice`, shell; temporary scripts/symlinks (`show_args`, `./-u`, `./--`, `./c=d`, `truetrue`) to emulate edge command names.
- **Integration role:** Baseline functional suite ensuring CLI contract correctness and historical bug coverage (e.g., unsetenv failure patterns, program name parsing rules).
- **Risks:** Relies on nuanced shell/path behavior and shebang handling; some checks are platform-conditional or defensive (e.g., dash behavior for `\c=d`).
- **Study notes:** Key semantic boundary: after options/assignments, first non-assignment token is command; direct invocation of program names containing `=` is intentionally not possible without shell indirection.

