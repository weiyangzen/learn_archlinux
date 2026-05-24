# Research: sources/base-system/shadow/tests/subids/47_usermod_-v_invalid_range2/usermod.test

Source group: `group-007162-4be9885e4794`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/47_usermod_-v_invalid_range2/config.txt`

### Purpose
Defines the account/group fixture state used by this `usermod -v` negative test, with intentional `/etc/group` vs `/etc/gshadow` asymmetries.

### Important Symbols / Configuration
- Repeated subject: `user foo`.
- Group membership/admin matrix:
  - `users`: membership only in `/etc/group`.
  - `tty`: membership only in `/etc/gshadow`.
  - `floppy`: member.
  - `disk`: admin.
  - `fax`: admin + member.
  - `cdrom`: admin + member, only in `/etc/gshadow`.

### Dependencies
- Consumed indirectly by test harness setup (`change_config` from shared scripts) to materialize `config/etc/*` baseline files.
- Paired with later file comparisons in `usermod.test`.

### Integration Role
- Provides a nontrivial identity/group topology so the test can verify that a failing `usermod -v` parse does **not** mutate any account/group databases.

### Risks
- Fixture complexity (mixed admin/member, split group/gshadow presence) can make failures harder to localize if setup generation changes.
- If shared config tooling behavior changes, this textual fixture may no longer map to expected `config/etc/*` outputs.

### Study Notes
- This fixture is designed for invariance checking, not successful modification paths.
- The “only in …” lines are deliberate edge conditions for consistency-preservation checks.

---

## FILE: `sources/base-system/shadow/tests/subids/47_usermod_-v_invalid_range2/usermod.test`

### Purpose
Regression test ensuring `usermod -v` rejects an invalid subordinate-ID range token (`a100000-110000`) and exits cleanly without altering system files.

### Important Symbols / Configuration
- `set -e`: abort on unhandled command failure.
- Harness includes:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` (fail-safe cleanup)
  - `change_config` (apply fixture)
- Core command:
  - `usermod -v a100000-110000 foo 2>tmp/usermod.err`
- Assertions:
  - Exit status must be `3`.
  - `tmp/usermod.err` must match `data/usermod.err` via `diff -au`.
  - No changes in `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` via `compare_file.pl`.

### Dependencies
- External binaries/scripts: `usermod`, `diff`, `cat`, `rm`, `test`, `../../common/compare_file.pl`.
- Shared test framework functions from `common/config.sh` and `common/log.sh`.
- Golden stderr file: `data/usermod.err`.
- Prepared baseline files under `config/etc/*`.

### Integration Role
- Negative-path parser validation in shadow’s `subids` test suite.
- Verifies two contracts simultaneously:
  1. Parser error classification (`status=3` + exact stderr text).
  2. Transaction safety (no side effects on identity/subid files).

### Risks
- Exact stderr diff is brittle across wording/localization or minor diagnostics changes.
- Hardcoded exit code `3` couples to current CLI error-code contract.
- Uses real `/etc/*` paths; relies on harness isolation to avoid host contamination.

### Study Notes
- The `&& exit 1 || { status=$?; }` construct intentionally captures failure status while still failing if command unexpectedly succeeds.
- Trap is cleared (`trap '' 0`) only after explicit success path restore/logging, preventing leaked modified state on early exit.

