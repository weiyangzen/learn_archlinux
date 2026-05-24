# Research: sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/useradd.test

Source group: `group-006909-801111192776`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/config.txt`

**Purpose**
- Describes the test fixture state for this scenario: adding a user when group entries are “full” and split-group behavior should *not* be used.

**Important symbols / configuration**
- Commented credentials indicate expected test account passwords (testsuite/root/myuser), likely used by shared setup tooling.
- `user foo, in group users` documents a required precondition in `/etc/group` test data.

**Dependencies**
- Indirectly consumed by suite helper scripts (via `save_config` / `change_config` flow in the paired test script), not directly executable.

**Integration role**
- Human-readable fixture contract for the test directory; aligns setup expectations with golden files under `data/`.

**Risks**
- If this documented precondition diverges from actual fixture files, the test can fail in ways that look like product regressions.
- Credentials in comments are test-only but still sensitive if reused elsewhere.

**Study notes**
- Verify corresponding `data/group` actually includes `foo` and the “full line” condition this case targets.
- Check how `change_config` reads/applies this file in `../../common/config.sh`.

---

## `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/useradd.test`

**Purpose**
- End-to-end regression test for `useradd -G foo foo3` under a “no split group” scenario, validating all account databases after mutation.

**Important symbols / configuration**
- `set -e`: fail fast on first command error.
- `. ../../common/config.sh` and `. ../../common/log.sh`: imports environment/config backup-restore helpers and logging.
- `save_config`, `change_config`, `restore_config`: lifecycle control around system file edits.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on any premature exit.
- `../../common/compare_file.pl data/{passwd,group,shadow,gshadow} /etc/{...}`: golden-file assertions.
- `log_status "$0" "SUCCESS"` then `trap '' 0`: marks pass and disables failure trap after explicit restore.

**Dependencies**
- Requires working `useradd`, root privileges, and writable `/etc/{passwd,group,shadow,gshadow}` in test environment.
- Depends on shared test helpers and local `data/*` expected outputs.

**Integration role**
- Concrete scenario test within `split_groups` suite to catch behavioral drift in account/group update logic when supplementary groups are assigned.

**Risks**
- Mutates live account DB files if run outside isolated test env.
- Fragile against pre-existing `foo3` user or mismatched initial fixture state.
- Direct file comparison can fail due to benign ordering/format differences if environment is not tightly controlled.

**Study notes**
- Confirm what exact “full line” means in this suite (likely group member list limits) and how this case differs from split-enabled cases.
- Review neighboring `split_groups` tests to map expected behavior matrix (`MAX_MEMBERS_PER_GROUP`, splitting on/off).

