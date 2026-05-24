# Research: sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/groupdel.test

Source group: `group-006157-06ec163552f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/config.txt`

### Purpose
Defines the baseline account/group fixture for the `groupdel` invalid-option test case.

### Important Symbols / Configuration
- Commented credential notes:
  - `root` password marker
  - `myuser` password marker
  - “no testsuite password”
- Fixture statement: `user foo, in group users`
  - Indicates expected initial membership state before test execution.

### Dependencies
- Consumed indirectly by shared test harness helpers (`save_config`, `change_config`, `restore_config`) in sibling test script.
- Expected to map to fixture files under `config/etc/*` used for post-test file comparisons.

### Integration Role
- Provides deterministic pre-test identity/group state so the test can verify **no mutation** when `groupdel` is invoked with an invalid CLI option.

### Risks
- If fixture comments and actual `config/etc/*` content diverge, test intent becomes unclear.
- Minimal human-readable content here means true fixture authority is elsewhere; maintainers may overlook hidden coupling.

### Study Notes
- Treat this file as scenario metadata, not full fixture definition.
- Correlate with `config/etc/passwd`, `group`, `shadow`, `gshadow` for complete setup understanding.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/groupdel.test`

### Purpose
Validates that `groupdel`:
1. rejects an invalid option (`-Z`),
2. returns exit status `2`,
3. emits the expected error/usage output,
4. leaves account database files unchanged.

### Important Symbols / Configuration
- `set -e`: aborts on unhandled command failure.
- Harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Safety trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion flow:
  - `groupdel -Z foo 2>tmp/groupdel.err && exit 1 || { status=$?; }`
  - `test "$status" = "2"`
  - `diff -au data/groupdel.err tmp/groupdel.err`
- State integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- External command under test: `groupdel`.
- Test harness scripts and Perl comparator from `../../../common/`.
- Golden stderr fixture: `data/groupdel.err`.
- Writable temp path: `tmp/groupdel.err`.
- Requires privilege/context allowing controlled edits/checks of `/etc/*` via harness.

### Integration Role
- Negative-argument parsing regression test in shadow’s `grouptools/groupdel` suite.
- Confirms CLI contract (status code + message) and non-destructive behavior on invalid invocation.

### Risks
- Exact `diff` on stderr is brittle across localization, wording, or formatting changes.
- Exit code `2` is implementation-specific; upstream behavior shifts would fail test even if still “reasonable.”
- Assumes stable harness behavior when touching system account files.

### Study Notes
- This is both a behavior test and a data-integrity guard.
- When debugging failures, check in order:
  1. option parsing/exit code,
  2. stderr golden file drift,
  3. harness config swap/restore correctness,
  4. unintended `/etc/*` writes.

