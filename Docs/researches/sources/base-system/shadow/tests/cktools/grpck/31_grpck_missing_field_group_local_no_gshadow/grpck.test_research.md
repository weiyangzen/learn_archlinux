# Research: sources/base-system/shadow/tests/cktools/grpck/31_grpck_missing_field_group_local_no_gshadow/grpck.test

Source group: `group-004925-f250157a035d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/31_grpck_missing_field_group_local_no_gshadow/config.txt`
- **Purpose:** Fixture input for this test case’s account/group setup; it defines a test user/group scenario before `grpck` runs.
- **Important symbols/configuration:**  
  - `user foo`  
  - `group foo with typo in group` (explicitly malformed/annotated entry to trigger group-file validation behavior).
- **Dependencies:** Consumed indirectly by shared test harness helpers (from `common/config.sh`) during `change_config` / environment prep.
- **Integration role:** Seeds the “bad group entry” state that `grpck` is expected to detect and repair in this case.
- **Risks:** Format semantics are implicit (no inline schema), so behavior depends on external parser logic in common scripts.
- **Study notes:** Compare this fixture with neighboring `grpck` test cases to map the mini-DSL and confirm exactly how malformed group lines are generated.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/31_grpck_missing_field_group_local_no_gshadow/grpck.exp`
- **Purpose:** Drives interactive `grpck` session and asserts expected prompts, repair action, and exit code.
- **Important symbols/configuration:**  
  - `expect_after default ... FAIL` enforces strict failure on unexpected output/timeouts.  
  - Shell prompt forced from `id -u`; script then expects `# ` (root prompt).  
  - Runs `grpck tmp/group`, expects `invalid group file entry`, confirms deletion (`yes`), then expects “files have been updated”.  
  - Verifies shell `$?` is `2`.
- **Dependencies:** `expect`, `/bin/sh`, `id`, `grpck`.
- **Integration role:** Core behavioral assertion for this case: malformed local group file entry should be interactively removable and produce the expected status code.
- **Risks:**  
  - Hard-coded `expect "# "` implies root-only execution path.  
  - Tight timeout (`2s`) may be flaky on slow systems.
- **Study notes:** Exit-code `2` is significant; cross-check global `grpck` exit-code conventions in other tests/docs.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/31_grpck_missing_field_group_local_no_gshadow/grpck.test`
- **Purpose:** End-to-end wrapper: prepare environment, run `grpck.exp`, validate system/local files, cleanup, and report status.
- **Important symbols/configuration:**  
  - `set -e`; `save_config`/`restore_config`; failure trap logs `FAILURE` then restores config.  
  - Uses shared logging/config helpers from `../../../common/config.sh` and `../../../common/log.sh`.  
  - Copies `/etc/group` to `tmp/`, runs interactive expect script, then compares files with `compare_file.pl`.
- **Dependencies:** POSIX shell, shared common scripts, `compare_file.pl`, `/etc/{passwd,group,shadow,gshadow}`, temp files under `tmp/`.
- **Integration role:** Ensures this `grpck` scenario does not unintentionally alter unrelated account databases and that expected local group output matches golden data.
- **Risks:**  
  - Test touches real `/etc/*` via harness-managed config swapping; unsafe if helpers fail.  
  - Echo text says “copy group and gshadow locally...” but only `group` is copied here (possible stale message or intentional for “no_gshadow” scenario).
- **Study notes:** Inspect `common/config.sh` and this case’s `config/etc/*` + `data/group` to fully understand what is expected to change vs remain untouched.

