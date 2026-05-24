# Research: sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/groupadd.test

Source group: `group-006110-2f3a67eed7f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/config.txt`

### Purpose
Defines the fixture state description for this test case: pre-existing user/group relationships in `/etc/group` and `/etc/gshadow`, including intentionally asymmetric entries (present in only one file).

### Important Symbols / Configuration
- Commented credentials:
  - `root` / `rootF00barbaz`
  - `myuser` / `myuserF00barbaz`
- User/group topology for `foo`:
  - Member in `users` only in `/etc/group`
  - Member in `tty` only in `/etc/gshadow`
  - Member in `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only in `/etc/gshadow`

### Dependencies
- Used indirectly by test harness setup (`change_config`/config restore flow in common scripts).
- Assumes supporting fixture files under `config/etc/*` reflect this declared state.

### Integration Role
Acts as human-readable fixture intent for the scenario directory. It documents edge-case consistency conditions across group databases so the `groupadd` test can verify no unintended mutations after failure.

### Risks
- Drift risk: textual description may diverge from actual `config/etc/group` and `config/etc/gshadow`.
- Asymmetric membership entries are intentional but can confuse maintainers if not cross-checked with expected outputs.

### Study Notes
- This fixture is designed to stress robustness around partial `/etc/group` vs `/etc/gshadow` consistency.
- Keep this file aligned with actual fixture data when updating related tests.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/groupadd.test`

### Purpose
Validates that `groupadd -o` **without** `-g` fails with expected exit code and error output, and does not alter account database files.

### Important Symbols / Configuration
- `set -e`: fail-fast except where failure is explicitly captured.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging:
  - `log_start "$0" "groupadd -o require -g"`
- Safety/cleanup:
  - `save_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core command under test:
  - `groupadd -o group1 2>tmp/groupadd.err`
- Expected status:
  - `status == 2`
- Expected stderr:
  - `diff -au data/groupadd.err tmp/groupadd.err`
- No-mutation checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

### Dependencies
- External command: `groupadd` from shadow suite/runtime environment.
- Common test infra scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture/expectation files:
  - `config/etc/{passwd,group,shadow,gshadow}`
  - `data/groupadd.err`
- Writable `tmp/` directory.

### Integration Role
Negative-path regression test in shadow’s grouptools suite, ensuring CLI option contract (`-o` requires explicit `-g`) and guarding against side effects on system account files after command failure.

### Risks
- Exit code coupling: assumes `2` remains stable across versions/build options.
- Error text coupling: strict diff can fail on localization or minor wording changes.
- Environment sensitivity: test assumes isolated fixture-backed `/etc/*` via harness; misconfigured setup could touch real system files.

### Study Notes
- The `&& exit 1 || { status=$?; }` pattern is intentional to assert failure while preserving `set -e`.
- This test checks both behavioral contract (status/message) and transactional safety (no file mutations), making it a strong regression guard for argument-validation paths.

