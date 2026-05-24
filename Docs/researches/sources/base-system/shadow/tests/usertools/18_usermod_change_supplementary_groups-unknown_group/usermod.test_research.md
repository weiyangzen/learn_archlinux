# Research: sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/usermod.test

Source group: `group-007378-00d8d06833dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config.txt`

**Purpose**
Defines a deliberately irregular account/group state used by the test fixture for `usermod` supplementary-group handling.

**Important symbols / configuration**
- `user foo` appears across multiple group scenarios:
  - In `users` only via `/etc/group`
  - In `tty` only via `/etc/gshadow`
  - Member of `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only via `/etc/gshadow`
- This mix stresses both membership and admin lists, plus `/etc/group` vs `/etc/gshadow` inconsistencies.

**Dependencies**
- Consumed by shared test harness setup (`change_config`) to materialize `config/etc/*` baseline files.
- Paired with assertions in `usermod.test` that files remain unchanged on failure.

**Integration role**
Acts as fixture input for a negative-path test: unknown supplementary group should cause `usermod` failure without modifying account databases.

**Risks**
- Fixture has intentionally inconsistent group metadata; future maintainers may “fix” it accidentally and weaken coverage.
- Comments imply semantic expectations not enforced by schema; drift could make the test less meaningful.

**Study notes**
- Key idea: include both membership/admin entries and split-brain `/etc/group`/`/etc/gshadow` presence to verify rollback/no-write behavior under error.

---

### FILE: `sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/usermod.test`

**Purpose**
Validates that `usermod -G` fails when a requested group name is unknown (`damon`) and leaves passwd/group/shadow/gshadow unchanged.

**Important symbols / configuration**
- `set -e`: strict shell execution.
- Harness imports:
  - `../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../common/log.sh` (`log_start`, `log_status`)
- Trap: on exit, marks failure and restores config unless explicitly cleared.
- Core command:
  - `usermod -G bin,damon foo 2>tmp/usermod.err`
  - Captures nonzero exit status; expects `status == 6`.
- Message assertion:
  - `diff -au data/usermod.err tmp/usermod.err`
- State integrity checks:
  - `../../common/compare_file.pl` against `config/etc/{passwd,group,shadow,gshadow}` vs live `/etc/*`.

**Dependencies**
- System `usermod` behavior and its error-code contract.
- Baseline config artifacts under `config/etc/*`.
- Golden stderr file `data/usermod.err`.
- Shared Perl comparator and common shell helpers.

**Integration role**
Part of shadow’s usertools regression suite; enforces transactional safety for group-update failures and stable diagnostics.

**Risks**
- Exit code `6` and exact stderr text are brittle across distro/locale/version changes.
- Requires deterministic environment (likely C locale and controlled fixture files).
- Trap-based cleanup is robust, but any helper failure can mask root cause in logs.

**Study notes**
- This is a classic negative test: verify both failure signaling and *no side effects* on all account DB files.
- Good reference pattern for adding future `usermod` failure-mode tests (status + stderr + full file immutability).

