# Research: sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/userdel.test

Source group: `group-007202-85e8947a1972`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config.txt`

**Purpose**
- Declarative fixture description for test setup around `userdel foo` with mixed group membership/admin states and split definitions across `/etc/group` vs `/etc/gshadow`.
- Focuses on edge cases where user/group relationships are not perfectly symmetric across group databases.

**Important symbols/configuration**
- Subject user: `foo`.
- Group relationship matrix encoded in text:
  - member in `users` (only `/etc/group`)
  - member in `tty` (only `/etc/gshadow`)
  - member in `floppy`
  - admin of `disk`
  - admin+member of `fax`
  - admin+member of `cdrom` (only `/etc/gshadow`)
- This implies test data intentionally includes inconsistent representation between group files.

**Dependencies**
- Consumed by the local test harness/config machinery (`change_config` flow in test script).
- Depends on supporting fixture generation logic in `../../common/config.sh` (not shown here).

**Integration role**
- Defines the preconditions for a regression/integration test validating that deleting a user also cleans related group/admin references and subordinate ID mappings.

**Risks**
- If parser/setup logic for this mini-language changes, this fixture may silently stop representing intended edge cases.
- Asymmetric `/etc/group` vs `/etc/gshadow` state is brittle and can expose false positives/negatives if setup is incomplete.

**Study notes**
- This file is scenario-driven metadata, not executable code.
- Key learning target: how test infrastructure converts this text into real `/etc/*` entries before running `userdel`.

---

## `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/userdel.test`

**Purpose**
- End-to-end shell test asserting `userdel foo` succeeds and leaves all relevant account/group/subid files exactly matching expected fixtures.

**Important symbols/configuration**
- `set -e`: abort on first command error.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle controls:
  - `save_config`
  - `trap '... restore_config' 0` for failure-safe rollback
  - `change_config` to apply fixture
  - final `restore_config` and trap clear on success.
- Core operation: `userdel foo`.
- Verification commands:
  - `compare_file.pl data/passwd /etc/passwd`
  - `... group, shadow, gshadow, subgid, subuid`

**Dependencies**
- External command: `userdel`.
- Shared test framework functions (`log_start`, `log_status`, config save/restore/change).
- Perl comparator script `../../common/compare_file.pl`.
- Expected outputs in local `data/*` files.

**Integration role**
- Regression test in Shadow’s `subids` area validating user deletion with multiple subordinate UID/GID ranges and complex group/admin memberships.
- Ensures consistency across identity files (`passwd`, `group`, `shadow`, `gshadow`) and subid files (`/etc/subuid`, `/etc/subgid`) after deletion.

**Risks**
- Directly mutates `/etc/*` in test environment; requires strict sandbox/isolation.
- Heavy reliance on exact file text comparison can be sensitive to formatting/order differences, not only semantic correctness.
- If cleanup (`restore_config`) fails, subsequent tests may cascade-fail.

**Study notes**
- Good example of fixture-driven integration testing with explicit before/after state.
- The strongest signal is broad post-delete reconciliation, not just `userdel` exit code.

