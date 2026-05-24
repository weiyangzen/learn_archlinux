# Research: sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/config.txt

Source group: `group-005019-c084b0576bab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/config.txt`
- **Purpose:** Scenario description for the `30_pwck_NIS_entries` test case; documents account/group relationships used to build the test fixture.
- **Important symbols/configuration:**  
  - Commented credentials (`root`, `myuser`) plus “no testsuite password” note.  
  - `user foo` relationship lines encode membership/admin combinations and intentional split-definition cases (present only in `/etc/group` or only in `/etc/gshadow` for some groups).
- **Dependencies:** Likely consumed by shared test harness logic (from sibling/common scripts), not standalone executable data.
- **Integration role:** Defines the input state that `pwck.test` applies before running `pwck -r`, especially around group/gshadow consistency and NIS-related behavior.
- **Risks:** Free-form text format can be parser-sensitive; if harness expectations change, this fixture may silently drift or become partially ignored.
- **Study notes:** Verify how `change_config` parses these lines and inspect `config/etc/*` to confirm exact resulting account/group files.

## `sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/pwck.test`
- **Purpose:** Regression test asserting `pwck -r` behavior for NIS-entry scenarios: command should fail with expected status/output while leaving account databases unchanged.
- **Important symbols/configuration:**  
  - `set -e` for strict failure handling.  
  - `trap '... restore_config' 0` ensures cleanup and failure log on exit path.  
  - `status` capture from `pwck -r`; expected `status == 2`.  
  - Output golden check: `diff -au data/pwck.out tmp/pwck.out`.  
  - File integrity checks via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies:** `/bin/sh`, `pwck`, `diff`, `cat`, shared scripts `../../../common/config.sh` and `../../../common/log.sh`, Perl helper `../../../common/compare_file.pl`, fixture dirs `config/`, `data/`, `tmp/`.
- **Integration role:** One case in shadow’s `cktools/pwck` suite validating diagnostic and non-mutating behavior under crafted NIS-related account/group conditions.
- **Risks:**  
  - Golden-output diff is brittle to wording/format changes in `pwck` across versions/locales.  
  - Relative paths assume execution from this test directory.  
  - Exit-trap pattern is legacy (`0`), but intentional for this suite style.
- **Study notes:** Inspect `data/pwck.out` for the exact expected diagnostics and `common/config.sh` for how fixture state is staged/restored.

