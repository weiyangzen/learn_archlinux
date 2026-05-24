# Research: sources/base-system/shadow/tests/failures/groupadd/04_groupadd_group_open_failure/groupadd.test

Source group: `group-005268-81e64dd3c6c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/groupadd/04_groupadd_group_open_failure/config.txt`

- **Purpose**
  - Defines initial account/group fixture data for this failure test case.
  - Contains one expected pre-existing group entry: `group foo, GID 1000`.

- **Important symbols/configuration**
  - `foo`: group name used by the test scenario.
  - `GID 1000`: explicit numeric ID in fixture input.

- **Dependencies**
  - Consumed indirectly by the test harness helpers (`save_config`, `change_config`, `restore_config`) sourced in the shell test.
  - Depends on parser conventions used by the shared test framework (not shown here).

- **Integration role**
  - Provides deterministic baseline state before invoking `groupadd`.
  - Supports later file-integrity checks by ensuring expected `/etc/*` content is known.

- **Risks / edge concerns**
  - Ambiguity: fixture says `group foo` while test also runs `groupadd foo`; depending on harness semantics, this could imply preexistence/conflict unless transformed differently by `change_config`.
  - If fixture parser format changes, this line could silently misconfigure test setup.

- **Study notes**
  - Verify how `config.txt` is translated into `config/etc/group` and live `/etc/group` during `change_config`.
  - Confirm whether this case is intentionally testing open failure independent of duplicate-group behavior.

---

## `sources/base-system/shadow/tests/failures/groupadd/04_groupadd_group_open_failure/groupadd.test`

- **Purpose**
  - Negative-path regression test: ensures `groupadd` reports failure when it cannot open `/etc/group`.

- **Important symbols/configuration**
  - `set -e`: fail fast for unexpected command errors.
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`: injects open/read-write failure behavior.
  - `FAILURE_PATH=/etc/group`: scopes injected failure to group file access.
  - Expected exit status: `10` (`test "$status" = "10"`).
  - Error-output oracle: `diff -au data/groupadd.err tmp/groupadd.err`.

- **Dependencies**
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Shared tools: `../../../common/compare_file.pl`, injected `.so` failure library.
  - Fixture/output files: `config/etc/{passwd,group,shadow,gshadow}`, `data/groupadd.err`, `tmp/groupadd.err`.

- **Integration role**
  - Part of `shadow` failure-suite validation for `groupadd`.
  - Verifies both behavior and side effects:
    - Correct nonzero status (`10`).
    - Correct user-facing error text.
    - No unintended mutation of passwd/group/shadow/gshadow files.

- **Risks / edge concerns**
  - Tight coupling to exact stderr text (`diff` against golden file) can cause brittle failures on wording/localization changes.
  - Depends on dynamic loader behavior (`LD_PRELOAD`); may be environment-sensitive.
  - Status-code assertion assumes stable `groupadd` error-code contract.

- **Study notes**
  - This test checks atomicity/integrity under I/O failure, not just return code.
  - Trap-based cleanup (`trap ... restore_config`) ensures restoration even on failure paths; success path clears trap after explicit restore.

