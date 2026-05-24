# Research: sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/userdel.test

Source group: `group-008009-97175ffa38e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/config.txt`

**Purpose**
- Declares the test scenario setup: user `foo` is listed in group `users` via `/etc/group` only.

**Important symbols/configuration**
- Natural-language fixture note, not executable config.
- Encodes the key edge case condition for this test case.

**Dependencies**
- Interpreted by the surrounding test harness/conventions (not shown here), alongside fixture files in `data/`.

**Integration role**
- Documents the precondition that drives expected `userdel` behavior around group/gshadow consistency.

**Risks**
- Ambiguity risk: this line alone does not define full account/group state; correctness depends on unseen fixture files.

**Study notes**
- Read this together with `data/group` and `data/gshadow` to confirm exactly how “according to /etc/group only” is represented.

---

### FILE: `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/userdel.test`

**Purpose**
- Regression test for `userdel` behavior: deleting `foo` must **not** incorrectly remove the user’s group from `/etc/gshadow` under the specified edge condition.

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test harness helpers.
- `log_start ...`: names the behavioral contract under test.
- `save_config` / `change_config` / `restore_config`: snapshot, apply fixture state, and rollback system files.
- `trap '... restore_config' 0`: ensures cleanup on exit/failure.
- `userdel foo 2>tmp/userdel.out`: executes behavior under test; captures stderr.
- `diff -au data/userdel.out tmp/userdel.out`: asserts expected stderr/usage output.
- `compare_file.pl` checks final `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected fixtures.

**Dependencies**
- System tool: `userdel`.
- Shell utilities: `diff`, `cat`, `rm`.
- Project scripts: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
- Fixture files: `data/userdel.out`, `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.

**Integration role**
- Part of the shadow `usertools/userdel` test suite validating account/group database update semantics and preventing regressions in mixed group/gshadow membership states.

**Risks**
- Mutates real `/etc/*` files during execution; unsafe outside isolated test environments.
- Output assertion on stderr text may be brittle across localization/version changes.
- Relies on cleanup path; interrupted runs could leave system state altered.

**Study notes**
- Inspect `data/group` vs `data/gshadow` deltas to pinpoint the exact invariant this test protects.
- Verify whether `data/userdel.out` is intentionally empty or contains warnings; this clarifies expected stderr contract.

