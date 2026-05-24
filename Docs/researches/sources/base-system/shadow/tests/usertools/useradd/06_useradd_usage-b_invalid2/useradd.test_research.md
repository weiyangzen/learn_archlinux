# Research: sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/useradd.test

Source group: `group-007717-10846d7c773e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/config.txt`

### Purpose
Defines the fixture state for account/group databases used by this `useradd` negative-usage test. It documents intended pre-test identities and group relationships so the test can verify no mutation happens after an invalid invocation.

### Important symbols / configuration
- Commented credentials:
  - `root` password hint
  - `myuser` password hint
- Fixture declarations for `user foo` with intentionally mixed membership/admin placement across:
  - `/etc/group` only (`users`)
  - `/etc/gshadow` only (`tty`)
  - both normal/member/admin combinations (`floppy`, `disk`, `fax`, `cdrom`)
- These lines imply edge-case coverage for consistency across `group` vs `gshadow`.

### Dependencies
- Consumed indirectly by shared test harness scripts (`save_config`, `change_config`, `restore_config`) that stage files under `config/etc/*`.
- Compared later through `compare_file.pl` checks in the test script.

### Integration role
Acts as the baseline snapshot that must remain unchanged when `useradd` fails argument validation. It supports regression detection for unintended writes to passwd/group/shadow/gshadow.

### Risks
- Human-readable fixture description may drift from actual `config/etc/*` content if not maintained together.
- Complex split membership/admin cases can make failures harder to diagnose if not mapped clearly to concrete file lines.

### Study notes
- Useful to trace how `change_config` materializes this declarative setup into real `/etc/*` test copies.
- Verify whether every listed relationship is represented in both expected files and compare outputs.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/useradd.test`

### Purpose
Validates that `useradd` invoked with an invalid `-b` value (newline inside base dir path) fails correctly, emits expected usage/error text, returns status `3`, and does not alter account databases.

### Important symbols / configuration
- `set -e`: fail-fast script behavior.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core negative test:
  - `useradd -b '/home/no\nbody' nobody 2>tmp/usage.out`
  - Expected nonzero exit; explicit check `test "$status" = "3"`.
- Output oracle:
  - `diff -au data/usage.out tmp/usage.out`
- State invariants:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- Shell environment with `useradd`, `diff`, `cat`, `test`.
- Project test utilities in `../../../common/`.
- Golden file: `data/usage.out`.
- Fixture files under `config/etc/*`.
- Perl comparator: `../../../common/compare_file.pl`.

### Integration role
Part of shadow’s `usertools/useradd` regression suite, specifically a CLI-usage validation case ensuring parser/argument handling errors are safe and side-effect free.

### Risks
- Exit code `3` is implementation-specific; upstream changes in error code policy could break test without functional regression.
- Usage text diff is brittle to wording/format changes (localization, minor help updates).
- Newline-containing argument behavior can vary if shell quoting/portability assumptions change.
- `set -e` plus manual `&& exit 1 || { status=$?; }` is subtle; future edits could unintentionally alter control flow.

### Study notes
- Check nearby `06_useradd_usage-*` tests to confirm shared expectations for exit code taxonomy.
- Review `config.sh` to understand whether test runs in chroot/mock rootfs or on redirected `/etc`.
- If modernizing, consider pattern-based stderr assertions instead of full-file exact diff for lower brittleness while keeping safety checks.

