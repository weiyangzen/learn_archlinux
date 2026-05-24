# Research: sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/userdel.test

Source group: `group-007190-07bd4f99ecae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config.txt`
- **Purpose**: Test fixture description for user/group state before running `userdel` in a subordinate-ID scenario.
- **Important symbols/configuration**:
  - User under test: `foo`.
  - Mixed membership/admin cases across `users`, `tty`, `floppy`, `disk`, `fax`, `cdrom`.
  - Explicit asymmetry markers like “only in `/etc/group`” and “only in `/etc/gshadow`” indicate intentionally inconsistent group database state.
- **Dependencies**:
  - Consumed by test setup logic (`change_config` flow in shared test harness) rather than directly executed.
  - Relies on shadow test framework conventions for generating `/etc/{group,gshadow,...}` test files.
- **Integration role**:
  - Defines edge-case input for validating `userdel` cleanup behavior when group membership/admin entries are split across `group` and `gshadow`.
  - Supports the scenario “one subordinate GID range” by pairing with this test directory’s `subgid` fixture data.
- **Risks / edge cases**:
  - If harness parsing rules change, descriptive lines like “only in ...” could be misinterpreted.
  - Inconsistent `group` vs `gshadow` state is intentional here but can mask unrelated regressions if reused carelessly.
- **Study notes**:
  - Good reference case for validating database reconciliation behavior during account deletion.
  - Check alongside expected output fixtures (`data/group`, `data/gshadow`) to see exact post-delete normalization.

### `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/userdel.test`
- **Purpose**: End-to-end regression test that `userdel foo` succeeds and correctly updates account/group/subid files.
- **Important symbols/configuration**:
  - `set -e`: fail-fast on command errors.
  - Harness imports: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Safety trap: on exit before success path, logs `FAILURE` and restores config.
  - Validation commands: `../../common/compare_file.pl` against expected fixtures.
- **Dependencies**:
  - External command: `userdel`.
  - Shared test infra scripts and Perl comparator.
  - Fixture files in `data/` and `config/etc/subuid`.
- **Integration role**:
  - Confirms correct mutation of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`.
  - Confirms `/etc/subuid` remains as expected (`config/etc/subuid`), separating subgid cleanup from unrelated subuid behavior.
- **Risks / edge cases**:
  - Directly touches `/etc/*`; depends on isolated test environment. Unsafe outside controlled sandbox/chroot.
  - Uses relative paths and `cd $(dirname $0)`; brittle if invoked unexpectedly via altered working tree layout.
  - Compares full files; small unrelated environment differences can cause false failures.
- **Study notes**:
  - The trap/reset pattern is a canonical template in this suite for reliable cleanup.
  - The key assertion for this case is subordinate GID-range cleanup, not just account deletion success.

