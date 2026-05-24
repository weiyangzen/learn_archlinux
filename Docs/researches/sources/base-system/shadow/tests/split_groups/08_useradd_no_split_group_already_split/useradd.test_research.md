# Research: sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/useradd.test

Source group: `group-006931-840ed1210660`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/config.txt`

### Purpose
Defines the fixture context for this test case: a pre-existing user/group state used by the `useradd.test` script.

### Important symbols / configuration
- Commented credential notes:
  - root password marker
  - `myuser` password marker
- State note: `user foo, in group users`
  - This indicates baseline identity/group membership expected before test execution.

### Dependencies
- Consumed indirectly by the test harness (`save_config`, `change_config`, restore flow in common scripts).
- Expected to map onto fixture files under `config/etc/*` used for post-test comparisons.

### Integration role
- Serves as human-readable scenario metadata for a split-group test case where group membership layout matters.

### Risks
- Mostly descriptive; risk is drift between this description and actual fixture files (`config/etc/passwd`, `group`, etc.).
- Password comments can be misunderstood as active config rather than test documentation.

### Study notes
- Treat this file as scenario annotation, not executable config.
- Verify actual authoritative state in `config/etc/*` when debugging failures.

---

## `sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/useradd.test`

### Purpose
Validates that `useradd -G foo foo4` fails when adding to an already split group while `MAX_MEMBERS_PER_GROUP=0` (per test description), and that no account database files are modified.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- Harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure.
- Core assertion:
  - `useradd -G foo foo4` must fail.
  - Captured exit status must equal `10`.
- Error output validation:
  - `diff -au data/useradd.err tmp/useradd.err`
- System file invariants:
  - compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture copies using `../../common/compare_file.pl`.

### Dependencies
- External commands: `useradd`, `diff`, `cat`, shell utilities.
- Test infra: common shell libs + Perl comparator script.
- Fixture artifacts: `data/useradd.err`, `config/etc/*`, writable `tmp/`.

### Integration role
- Negative-path regression test in Shadow’s split-group suite.
- Confirms both behavior contract (specific return code/message) and non-mutation of identity DB files.

### Risks
- Brittle on exact exit code (`10`) and exact stderr text; upstream/localization changes can break test.
- Assumes harness safely redirects `/etc/*` interactions to controlled test context; otherwise high-impact.
- `set -e` plus manual failure capture is correct here, but subtle shell changes could alter control flow.

### Study notes
- The key invariant is “operation rejected + no file changes.”
- If this test fails, check in order:
  1. `MAX_MEMBERS_PER_GROUP` injection path in `change_config`
  2. Actual stderr vs `data/useradd.err`
  3. Whether `useradd` semantic/exit-code behavior changed across versions.

