# Research: sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/newusers.test

Source group: `group-006776-490c29bed684`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config.txt`
- **Purpose:** Fixture/config placeholder for this test case directory.
- **Important symbols/configuration:** File content is empty in the provided snapshot, so no explicit overrides are defined here.
- **Dependencies:** Indirectly depends on the shared test harness expecting `config/` state and helper scripts, but this file itself contributes no values.
- **Integration role:** Serves as a structural companion to the test case; effective baseline data appears to come from `config/etc/*` files referenced by the test script, not from this file.
- **Risks:** Easy to assume it contains active config when it currently does not; future edits here could silently change test behavior.
- **Study notes:** Treat as an intentionally blank/unused config input unless other harness code reads file presence as a signal.

## `sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/newusers.test`
- **Purpose:** Negative test validating `newusers` rejects `-s <rounds>` when no `-c <method>` is provided.
- **Important symbols/configuration:**
  - `set -e`: fail-fast shell behavior.
  - Sources `../../common/config.sh` and `../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config`: test environment isolation and rollback.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on exit unless cleared.
  - Core command: `newusers -s 3000 data/newusers.list`.
  - Expected exit status: `1`.
  - Error assertion: `diff -au data/newusers.err tmp/newusers.err`.
  - State assertions: compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`.
- **Dependencies:**
  - Runtime tools: `newusers`, `diff`, shell utilities.
  - Repo helpers: `../../common/compare_file.pl`, shared `config.sh`/`log.sh`.
  - Test fixtures: `data/newusers.list`, `data/newusers.err`, `config/etc/*`, writable `tmp/`.
- **Integration role:** Part of shadow’s regression suite for CLI validation and safety: confirms invalid options fail with exact diagnostics and no account DB mutation.
- **Risks:**
  - Error message check is strict; minor wording/localization changes can cause false failures.
  - Writes/reads `/etc/*` within test harness context; isolation must be correct to avoid host impact.
  - Assumes specific exit code (`1`), which may vary if upstream behavior changes.
- **Study notes:** Good example of “failure-path + no-side-effects” testing: assert command failure, assert stderr text, then assert system files unchanged.

