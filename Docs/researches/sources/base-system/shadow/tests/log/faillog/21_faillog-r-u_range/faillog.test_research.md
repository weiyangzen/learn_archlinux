# Research: sources/base-system/shadow/tests/log/faillog/21_faillog-r-u_range/faillog.test

Source group: `group-006373-8a67fa543852`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/21_faillog-r-u_range/config.txt`

- **Purpose**: Declares test precondition data for this scenario.
- **Important symbols/configuration**:
  - `user foo exists, UID 1000`: the range-based reset test depends on at least one known UID in the target range.
- **Dependencies**: Consumed by the test harness/config helpers (not directly parsed in shown shell script).
- **Integration role**: Anchors expected identity mapping so `faillog -r -u 1000-1001` has deterministic coverage.
- **Risks**:
  - If system/user database differs (no `foo`, different UID), assertions can fail for environmental reasons.
- **Study notes**:
  - This file is minimal but critical: it encodes fixture assumptions rather than test logic.

## FILE: `sources/base-system/shadow/tests/log/faillog/21_faillog-r-u_range/faillog.test`

- **Purpose**: End-to-end regression test for `faillog -r -u <UID-range>`, verifying selective reset behavior in `/var/log/faillog`.
- **Important symbols/configuration**:
  - `set -e`: abort on first failing command.
  - `log_start`, `log_status`: standardized test logging.
  - `save_config` / `change_config` / `restore_config`: environment fixture lifecycle.
  - `trap '... restore_config' 0`: cleanup on script exit/failure.
  - `> /var/log/faillog`: force empty faillog file before generating entries.
  - `faillog -r -u 1000-1001`: operation under test (range reset).
  - `cut -c-28 ...` + `diff -au data/faillog.list ...`: assertion normalizes output width then compares golden data.
- **Dependencies**:
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Local expect driver: `./login.exp`.
  - System tools: `faillog`, `cut`, `diff`, shell utilities.
  - Test fixture files: `data/faillog.list`, `tmp/` workspace.
- **Integration role**:
  - Drives failed login attempts for multiple users, applies UID-range reset, then validates resulting report shape/content against expected output.
- **Risks**:
  - Writes directly to `/var/log/faillog`; requires privileges and can be environment-sensitive.
  - Comment says faillog file “will not be restored”, so host contamination is possible outside isolated test env.
  - Output formatting assumptions (`cut -c-28`) may be brittle across locale/version changes.
  - Depends on available users (`foo`, `bar`, `baz`) and login prompt behavior.
- **Study notes**:
  - Test checks **post-reset listing state**, not just command exit code.
  - Range includes UID 1000-1001; useful for understanding boundary semantics and whether only targeted users are cleared.

## FILE: `sources/base-system/shadow/tests/log/faillog/21_faillog-r-u_range/login.exp`

- **Purpose**: Simulates an interactive failed `login` attempt for a selected user to generate faillog entries.
- **Important symbols/configuration**:
  - Argument handling: first CLI arg sets `user`, default `foo`.
  - `set timeout 2` then `set timeout 5`: timeout policy (second assignment is effective moving forward).
  - `expect_after default { ... exit 1 }`: global failure handler for unexpected dialogue.
  - Interaction flow:
    - `spawn /bin/bash`
    - run `login $user`
    - wait for `Password: `
    - send `badpass`
    - expect return to `login: ` prompt
    - `exit`
- **Dependencies**:
  - `expect` runtime.
  - System `login` command and root shell prompt expectation (`# `).
- **Integration role**:
  - Helper invoked by `faillog.test` three times (`foo`, `bar`, `baz`) to seed failed login records before reset/verification.
- **Risks**:
  - Prompt matching (`"# "`, `"Password: "`, `"login: "`) is locale/PAM/distribution dependent.
  - Tight timing (`sleep 0.1`, short timeout) can cause flaky failures under load/slow CI.
- **Study notes**:
  - This script intentionally induces authentication failure; it is a data generator, not a validator.
  - Duplicate `expect_after` blocks suggest historical tuning; behavior is effectively “fail fast on any unexpected output.”

