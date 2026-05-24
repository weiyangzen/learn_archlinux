# Research: sources/base-system/shadow/tests/grouptools/groupmod/02_groupmod_change_gid_change_primary_group/groupmod.test

Source group: `group-006165-b44818a37c12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/02_groupmod_change_gid_change_primary_group/config.txt`

**Purpose**
- Defines initial fixture state for this test case: group `foo` exists with `GID 1000`.

**Important symbols / configuration**
- `group foo, GID 1000`: baseline identity that `groupmod.test` mutates.

**Dependencies**
- Consumed by the shared test harness (`change_config` from common scripts) to materialize local `/etc` test files.

**Integration role**
- Provides deterministic precondition so the test can verify `groupmod -g 1001 foo` behavior and resulting account database updates.

**Risks**
- Minimal by itself; fragility comes from strict assumptions (exact group name/GID) that must match expected output fixtures.

**Study notes**
- This file is intentionally tiny: all behavior comes from harness + expected `data/*` outputs, not from config complexity.



### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/02_groupmod_change_gid_change_primary_group/groupmod.test`

**Purpose**
- End-to-end regression test ensuring `groupmod` updates user primary-group references when a group’s GID changes.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- `log_start`, `log_status`: test lifecycle logging.
- `save_config` / `change_config` / `restore_config`: fixture setup/teardown from common harness.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on premature exit.
- Core action: `groupmod -g 1001 foo`.
- Verification steps via `../../../common/compare_file.pl` against:
  - `data/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shell environment and `groupmod` binary.
- Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Comparator utility: `../../../common/compare_file.pl`.
- Fixture/expected files in local `config/` and `data/`.

**Integration role**
- Part of Shadow’s grouptools test suite; validates cross-file consistency after GID mutation, especially `/etc/passwd` primary group IDs.

**Risks**
- Path-coupled (`cd $(dirname $0)` + relative paths); directory layout changes can break test.
- Requires isolated writable account DB test environment; unsafe if accidentally pointed at real system files.
- Strict file equality checks may fail on harmless formatting/order differences.

**Study notes**
- Test intent is encoded in both command and expected file comparisons; examine `data/passwd` and `data/group` for exact semantic expectation of “primary group changed.”

