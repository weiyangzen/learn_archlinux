# Research: sources/base-system/shadow/tests/failures/chgpasswd/03_chgpasswd-e_rename_group_failure/chgpasswd.test

Source group: `group-005196-cec1acb23b46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chgpasswd/03_chgpasswd-e_rename_group_failure/chgpasswd.test`

**Purpose**
- Negative test for `chgpasswd -e` to verify behavior when writing `/etc/group` fails during rename.
- Confirms correct exit status, expected error output, and filesystem rollback/consistency.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failure.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test helpers.
- `save_config`, `change_config`, `restore_config`: test fixture lifecycle for `/etc/*` files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on early exit.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/group`
  - Forces rename failure for `/etc/group`.
- Input to `chgpasswd -e`:
  - `nogroup:test`
  - `lp:test2`

**Dependencies**
- Shell runtime and test harness scripts under `../../../common/`.
- `rename_failure.so` preload library.
- `chgpasswd` binary with `-e` support.
- Expected artifact files:
  - `data/chgpasswd.err`
  - `data/gshadow`
  - `config/etc/passwd`, `config/etc/group`, `config/etc/shadow`
- `compare_file.pl` for post-check comparisons.

**Integration role**
- Part of `shadow` failure-path test suite for `chgpasswd`.
- Validates transactional/error-handling guarantees when one target file update (`/etc/group`) cannot be persisted.

**Risks / edge concerns**
- Tight coupling to exact stderr text via `diff -au`; brittle if wording changes.
- Relies on dynamic preloading (`LD_PRELOAD`), which can behave differently across environments/toolchains.
- Assumes specific local groups/users (`nogroup`, `lp`) are valid in fixture context.
- `set -e` + `&& exit 1 || { status=$?; }` pattern is intentional but subtle; future edits could break status capture semantics.

**Study notes**
- This test checks both *error signaling* (exit code `1`, expected stderr) and *state safety* (no unintended changes in passwd/group/shadow; gshadow matches expected post-state).
- Cleanup strategy is robust: explicit success path resets trap and restores config, while trap handles abnormal exits.

---

### FILE: `sources/base-system/shadow/tests/failures/chgpasswd/03_chgpasswd-e_rename_group_failure/config.txt`

**Purpose**
- Scenario metadata/config descriptor for the test case directory.

**Important symbols / configuration**
- `group foo, GID 1000`: declares a group fixture element for this scenario.

**Dependencies**
- Consumed by shared test setup logic (indirectly via imported `config.sh` workflow in `chgpasswd.test`).

**Integration role**
- Defines baseline identity/group state required before fault-injection execution.

**Risks / edge concerns**
- Minimal content means fixture intent is implicit; if harness parsing rules change, this file could silently become ineffective.

**Study notes**
- Keep this aligned with expected `config/etc/group` and any generated fixture artifacts to avoid hidden mismatches in failure tests.

