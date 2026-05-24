# Research: sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/usermod.test

Source group: `group-007370-ecd8679ac74f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/config.txt`

**Purpose**
- Declares the pre-test account/group state for user `foo`, including intentionally inconsistent membership/admin records across `/etc/group` and `/etc/gshadow`.

**Important symbols/configuration**
- `user foo, in group users (only in /etc/group)`
- `user foo, in group tty (only in /etc/gshadow)`
- `user foo, in group floppy`
- `user foo, admin of group disk`
- `user foo, admin and member of group fax`
- `user foo, admin and member of group cdrom (only in /etc/gshadow)`

These lines encode coverage for:
- membership-only entries
- admin-only entries
- both membership+admin
- records present in only one backend file

**Dependencies**
- Consumed by shared test harness logic (via `change_config` from common scripts), plus expected output fixtures (`data/group`, `data/gshadow`).

**Integration role**
- Fixture input for scenario “clear supplementary groups” (`usermod -G "" foo`), ensuring test validates cleanup behavior across both group databases, not just one file.

**Risks**
- If fixture parsing logic in common scripts changes, these semantic lines may map differently.
- Cross-file inconsistency is intentional here; future maintainers may “fix” it and reduce coverage by mistake.

**Study notes**
- This fixture is designed to test reconciliation behavior when `/etc/group` and `/etc/gshadow` disagree, which is a key edge case for account-management tools.


## FILE: `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/usermod.test`

**Purpose**
- End-to-end shell test verifying `usermod -G "" foo` clears supplementary groups and produces exact expected system file contents.

**Important symbols/configuration**
- `set -e`: fail-fast behavior.
- `save_config` / `restore_config`: snapshot/restore system auth files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on exit.
- Core action: `usermod -G "" foo`.
- Validation:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl config/etc/shadow /etc/shadow`
  - `compare_file.pl data/gshadow /etc/gshadow`

**Dependencies**
- `../../common/config.sh`
- `../../common/log.sh`
- `../../common/compare_file.pl`
- System command `usermod`
- Root-capable test environment touching `/etc/{passwd,shadow,group,gshadow}`.

**Integration role**
- One numbered usertools test case in the shadow suite; checks semantic correctness of supplementary-group clearing plus exact file-level regression protection.

**Risks**
- Environment-sensitive: requires writable/authentic system auth files (typically isolated test root/chroot/container).
- Exact file comparison can be brittle if unrelated metadata/order differs by distro/tool version.
- `set -e` + trap is robust, but any non-deterministic side-effect in external scripts can cause hard failures.

**Study notes**
- Strong regression design: validates no unintended changes to `passwd`/`shadow` while asserting expected changes in `group`/`gshadow`.
- The test’s value is in covering mixed membership/admin cases (from fixture) under a single “clear supplementary groups” operation.

