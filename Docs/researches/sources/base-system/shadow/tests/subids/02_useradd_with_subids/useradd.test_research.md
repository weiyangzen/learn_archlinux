# Research: sources/base-system/shadow/tests/subids/02_useradd_with_subids/useradd.test

Source group: `group-006982-4918cc09a3a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/02_useradd_with_subids/config.txt`

**Purpose**
- Per-test configuration override file for this test case directory.
- In this work item, it is empty, so the test relies entirely on shared defaults from `../../common/config.sh` and whatever `change_config` applies globally.

**Important symbols/configuration**
- No local variables or directives are defined.
- Effective behavior is implicitly “no extra overrides”.

**Dependencies**
- Indirectly depends on the common test harness behavior that may read/expect this file.

**Integration role**
- Serves as a placeholder/config hook so this test can be customized later without changing the test script.

**Risks**
- Empty local config can hide assumptions: if common defaults change, this test behavior can shift unexpectedly.
- Harder to understand test preconditions at a glance because all setup is external.

**Study notes**
- Check `../../common/config.sh` and `change_config` implementation to understand actual UID/GID/subid policy used during this test.


### `sources/base-system/shadow/tests/subids/02_useradd_with_subids/useradd.test`

**Purpose**
- End-to-end regression test verifying that `useradd foo` updates standard account databases and allocates subordinate IDs in `/etc/subuid` and `/etc/subgid`.

**Important symbols/configuration**
- `set -e`: fail fast on any command error.
- `log_start`, `log_status`: structured test logging from `../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: environment/file fixture management from `../../common/config.sh`.
- `trap '...; restore_config' 0`: ensures cleanup on exit (including failure), initially marks failure unless explicitly switched.
- Assertions:
  - `../../common/compare_file.pl` against `data/{passwd,group,shadow,gshadow}`
  - `diff -au` against `data/{subuid,subgid}`

**Dependencies**
- Shell + coreutils (`diff`), system `useradd`.
- Test harness scripts in `../../common/`.
- Golden fixture files under local `data/`.
- Writable test environment simulating `/etc/*` state.

**Integration role**
- Part of Shadow’s subids test suite; validates the integration boundary between account creation and subordinate ID allocation logic.
- Confirms both classic account files and subid files are updated consistently in one operation.

**Risks**
- Highly environment-sensitive: relies on predictable `/etc` fixture state from harness.
- Golden files can become stale if default `useradd` behavior changes (policy, defaults, distro patches).
- Uses fixed username `foo`; potential collision if fixture isolation breaks.
- Trap pattern logs `FAILURE` by default; forgetting final trap reset in edits could produce misleading results.

**Study notes**
- Read this alongside fixture files in `data/` to infer expected UID/GID/subid ranges.
- Compare with sibling subid tests (if present) for coverage of edge cases (existing ranges, disabled subids, custom ranges).
- Validate how `change_config` sets `login.defs`/subid-related defaults to understand why outputs are deterministic.

