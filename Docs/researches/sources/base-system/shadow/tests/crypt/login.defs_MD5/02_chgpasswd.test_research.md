# Research: sources/base-system/shadow/tests/crypt/login.defs_MD5/02_chgpasswd.test

Source group: `group-005141-1e2f79b4f2fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_MD5/01_chpasswd.test`

- **Purpose:** End-to-end test for `chpasswd` under the `login.defs_MD5` scenario; verifies account database files after setting a password via stdin.
- **Important symbols/configuration:**  
  - `set -e` for fail-fast behavior.  
  - `. ../../common/config.sh` and `. ../../common/log.sh` supply test harness helpers.  
  - `save_config`, `change_config`, `restore_config` manage temporary system/test config state.  
  - `trap 'log_status ... "FAILURE"; restore_config' 0` ensures cleanup on abnormal exit.
- **Key operations:**  
  - Runs `echo nobody:test | chpasswd`.  
  - Compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against golden files in `01_chpasswd/` via `../../common/compare_file.pl`.
- **Dependencies:** POSIX shell, `chpasswd`, Perl compare helper, expected fixture files, and writable test `/etc/*` context provided by the harness.
- **Integration role:** Validates crypt behavior/output consistency for password updates within shadow’s regression suite, specifically this MD5-configured test bucket.
- **Risks/edge notes:**  
  - Test label says “Create user test1” but command targets `nobody`; this mismatch can confuse maintenance/review.  
  - Relies on predefined fixture state (`nobody` existence and exact `/etc/*` content); brittle if baseline changes.
- **Study notes:** Pattern is harness-driven state save/change/assert/restore; useful template for understanding other shadow crypt tests.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_MD5/02_chgpasswd.test`

- **Purpose:** End-to-end test for `chgpasswd` under the same MD5 config scenario; checks group-password update effects.
- **Important symbols/configuration:**  
  - Same harness structure: `set -e`, `config.sh`, `log.sh`, `save_config`/`change_config`/`restore_config`, and exit `trap`.
- **Key operations:**  
  - Runs `echo nogroup:test | chgpasswd`.  
  - Validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `02_chgpasswd/` expected files.
- **Dependencies:** `chgpasswd`, shared shell/Perl harness helpers, fixture files, and controlled writable account database environment.
- **Integration role:** Companion regression to `01_chpasswd.test`, covering group-password path and ensuring DB files remain exactly as expected after operation.
- **Risks/edge notes:**  
  - Requires `nogroup` fixture presence and stable baseline content.  
  - Whole-file equality checks can fail on unrelated metadata/order differences if fixture setup drifts.
- **Study notes:** Together with `01`, this shows suite strategy: command invocation via pipe input + full canonical file comparisons for deterministic crypt/config behavior.

