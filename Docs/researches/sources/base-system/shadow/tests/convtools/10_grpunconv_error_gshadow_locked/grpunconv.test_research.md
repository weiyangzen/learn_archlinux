# Research: sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/grpunconv.test

Source group: `group-005055-3d1e3287106f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/config.txt`

- **Purpose**: Defines the fixture scenario for this test case: a `group` entry (`foo`) has a password and is intentionally absent from `gshadow`.
- **Important symbols/config**:
  - Literal scenario text: `group foo with a password, not in gshadow`.
  - Likely consumed by shared test setup tooling to generate `config/etc/*` baseline files.
- **Dependencies**:
  - Indirectly depends on the convtools test harness that interprets `config.txt` and builds test config state.
- **Integration role**:
  - Provides precondition data for `grpunconv.test`, ensuring conversion/lock behavior is evaluated under a nontrivial group/gshadow mismatch condition.
- **Risks**:
  - Very terse; semantics depend on external parser conventions, so meaning can be opaque without harness docs.
  - If parser behavior changes, this text fixture may silently stop representing the intended state.
- **Study notes**:
  - Cross-check how `config.txt` is translated into `config/etc/group` and `config/etc/gshadow` in the shared convtools framework.

## FILE: `sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/grpunconv.test`

- **Purpose**: Verifies `grpunconv` fails when `/etc/gshadow` is locked, and that no account database files are modified.
- **Important symbols/configuration**:
  - `set -e`: abort on unexpected command failures.
  - `trap ... 0`: cleanup + failure logging on exit; removes `/etc/gshadow.lock`.
  - `save_config` / `change_config` / `restore_config`: shared harness lifecycle.
  - Lock simulation: `touch /etc/gshadow.lock`.
  - Expected failure code: `test "$status" = "5"`.
  - Error validation: `diff -au data/grpunconv.err tmp/grpunconv.err`.
  - File integrity checks via `../../common/compare_file.pl` for `passwd`, `group`, `shadow`, `gshadow`.
- **Dependencies**:
  - Shared scripts: `../../common/config.sh`, `../../common/log.sh`.
  - Tools/binaries: `grpunconv`, `diff`, `compare_file.pl`.
  - Fixture files under `config/etc/*` and expected stderr file `data/grpunconv.err`.
  - Requires permission to create/remove `/etc/gshadow.lock` and read/write `/etc/*` test copies (typically in isolated test env).
- **Integration role**:
  - Negative-path regression test in Shadow’s conversion tools suite, specifically lock-handling correctness and non-destructive failure behavior.
- **Risks**:
  - Uses real `/etc/gshadow.lock` path; unsafe outside isolated test environment.
  - Assumes exit code `5` and exact stderr text remain stable across versions/locales.
  - `set -e` plus compound command patterns can hide subtle control-flow fragility if script is edited.
- **Study notes**:
  - Confirm what exit status `5` maps to in `grpunconv` source.
  - Check whether stderr matching is locale-sensitive; if so, enforce locale in harness.
  - Review shared `change_config` implementation to understand how `/etc/*` is safely redirected or sandboxed.

