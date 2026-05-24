# Research: sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/groupadd.test

Source group: `group-006082-8a30e90a2c48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config.txt`

**Purpose**
- Documents the account/group fixture state used by this test case before execution.

**Important symbols/configuration**
- Comments include known test credentials (`root`, `myuser`) for suite conventions.
- Describes `foo`’s group/admin relationships, including intentionally asymmetric entries:
  - Present only in `/etc/group` for `users`
  - Present only in `/etc/gshadow` for `tty`
  - Mixed member/admin cases (`disk`, `fax`, `cdrom`)
- These asymmetries are useful to detect unintended normalization/rewrites of group databases.

**Dependencies**
- Consumed by the suite’s environment setup (via common test harness scripts), not directly executed.

**Integration role**
- Serves as human-readable fixture intent for expected `/etc/{passwd,group,shadow,gshadow}` baseline used by comparisons in the test script.

**Risks**
- Drift risk if actual fixture files under `config/etc/*` change without updating this note.
- Asymmetric group/gshadow entries may be surprising; readers can misinterpret as corruption rather than intentional edge setup.

**Study notes**
- Cross-check this description against `config/etc/group` and `config/etc/gshadow` to confirm fixture fidelity.
- Helpful when debugging false positives from “file changed” assertions.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/groupadd.test`

**Purpose**
- Regression test for `groupadd -r` behavior when no system GID is available (stated range: `GID_MIN=300`, `GID_MAX=301`).

**Important symbols/configuration**
- `set -e`: abort on unexpected command failure.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup-on-exit
  - `change_config` to enforce test-specific login/group settings
- Core assertion flow:
  1. Run `groupadd -r foo`, expect failure.
  2. Capture and assert exit status equals `4`.
  3. Diff stderr against golden file `data/groupadd.err`.
  4. Verify `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`.

**Dependencies**
- Shell tools: `groupadd`, `diff`, `cat`, `rm`.
- Test harness utilities: `log_start`, `log_status`, `save_config`, `restore_config`, `change_config`, `compare_file.pl`.
- Fixture/golden files: `config/etc/*`, `data/groupadd.err`, `tmp/groupadd.err`.

**Integration role**
- Confirms failure-path correctness for system-group allocation exhaustion:
  - Correct return code
  - Correct user-facing error
  - No side effects on account/group databases

**Risks**
- Brittle to exact stderr text (localization or upstream wording changes will fail diff).
- Exit code contract (`4`) may vary across versions/patches if semantics change.
- Requires an environment where group DB manipulation and `/etc/*` test indirection are correctly sandboxed by harness.
- `trap ... 0`/`set -e` interactions can hide intermediate diagnostics if not logged.

**Study notes**
- Inspect `change_config` implementation to see exactly how GID bounds are forced.
- Review `data/groupadd.err` to understand expected diagnostic semantics.
- If failures appear only on specific distros, first check locale and shadow-utils version differences.

