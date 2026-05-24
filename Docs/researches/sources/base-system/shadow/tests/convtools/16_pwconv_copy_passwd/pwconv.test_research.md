# Research: sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/pwconv.test

Source group: `group-005073-edc024191ead`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/config.txt`

- **Purpose**: Declares the test precondition: a `passwd` user (`foo`) has a password field set, but no corresponding `shadow` entry exists.
- **Important symbols/config**:
  - `user foo with a password, not in shadow` is scenario metadata used by the test harness/config generators.
- **Dependencies**:
  - Consumed indirectly by shared test setup scripts (`../../common/config.sh`) that materialize `/etc/{passwd,shadow,group,gshadow}` test fixtures.
- **Integration role**:
  - Defines the input state for `pwconv` behavior verification in `pwconv.test` (conversion/copy of password data from `passwd` into `shadow`).
- **Risks / edge cases**:
  - Ambiguity in natural-language-only config can hide exact expected crypt format/locking semantics.
  - If fixture generation changes, this text may no longer map cleanly to actual file contents.
- **Study notes**:
  - Verify how `change_config` parses this line and what exact resulting `/etc/passwd` and `/etc/shadow` entries are produced.

## `sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/pwconv.test`

- **Purpose**: End-to-end regression test for `pwconv` conversion with a missing shadow entry, then full-file integrity checks.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: shared harness for fixture mutation and logging.
  - `save_config` / `restore_config`: snapshot and rollback system auth files.
  - `trap '... restore_config' 0`: guarantees cleanup and failure logging on exit.
  - `change_config`: applies scenario setup from `config.txt`.
  - `pwconv`: command under test.
  - `../../common/compare_file.pl`: golden-vs-actual file comparisons.
- **Dependencies**:
  - Runtime tools: `pwconv`, shell, perl.
  - Fixture/golden files: `data/passwd`, `data/shadow`, `config/etc/group`, `config/etc/gshadow`.
  - Shared harness scripts under `tests/common`.
- **Integration role**:
  - Part of shadow’s convtools suite; validates that conversion updates only intended account databases and preserves unaffected group/gshadow content.
- **Risks / potential issues**:
  - Log title says `"pwconv removes the shadow only entries"` which appears mismatched with this case (copy from passwd when shadow missing); could mislead triage.
  - Hardcoded `/etc/*` paths imply privileged or isolated test environment assumptions.
  - Whole-file comparisons are strict; unrelated formatting/order differences can cause brittle failures.
- **Study notes**:
  - Cross-check expected `data/passwd`/`data/shadow` to confirm exact intended transformation (e.g., password field placeholder in passwd, new shadow row for `foo`).
  - Review neighboring convtools cases to interpret naming/message consistency and intended matrix coverage.

