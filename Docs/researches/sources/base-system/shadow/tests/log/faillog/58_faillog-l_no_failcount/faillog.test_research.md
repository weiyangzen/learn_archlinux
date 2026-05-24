# Research: sources/base-system/shadow/tests/log/faillog/58_faillog-l_no_failcount/faillog.test

Source group: `group-006516-a939a3fe15fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/58_faillog-l_no_failcount/config.txt`

- **Purpose**: Declares precondition data for the test case: user `foo` must exist with UID `1000`.
- **Important symbols/config**: Single fixture line: `user foo exists, UID 1000`.
- **Dependencies**: Depends on the surrounding test harness/parser that interprets this declarative config format.
- **Integration role**: Acts as environment contract for `faillog.test` and `login.exp`; they both assume `foo` is a valid local account.
- **Risks**: If UID/user differs on target system, test can fail for setup reasons rather than `faillog` behavior.
- **Study notes**: Verify where `config.txt` is parsed (likely common test framework scripts) to confirm strictness of UID matching vs existence-only checks.

## `sources/base-system/shadow/tests/log/faillog/58_faillog-l_no_failcount/faillog.test`

- **Purpose**: Regression test ensuring `faillog -u foo` still shows locktime (`[10s lock]`) even when no active fail count remains.
- **Important symbols/configuration**:
  - `set -e`: hard-fail on command errors.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Trap on exit: marks failure and restores config unless explicitly cleared.
  - Key operations:
    - create empty `/var/log/faillog`
    - `faillog -l 10 -u foo` (set lock time)
    - run `./login.exp foo` (inject failed login)
    - `faillog -r -u foo` (reset fail counter)
    - assert output via `diff` and `grep "^foo .* \[10s lock\]$"`.
- **Dependencies**:
  - `faillog`, `cut`, `diff`, `grep`, shell utils.
  - `expect` script `login.exp`.
  - Expected output fixture `data/faillog.list`.
- **Integration role**: Validates formatting/semantic behavior of shadow’s faillog reporting path after state transitions (failure then reset).
- **Risks**:
  - Mutates real `/var/log/faillog` and explicitly notes it “will not be restored”; can leak state across tests/environment.
  - Output-format assertions (`cut -c-28`, regex spacing) are brittle across localization/format changes.
  - Requires privileged/system-compatible environment for `login` and faillog database writes.
- **Study notes**:
  - The test name/description targets “no failcount” but intentionally triggers one failed login then resets; this is a nuanced state worth documenting.
  - There is a typo in message text: “passwed”.

## `sources/base-system/shadow/tests/log/faillog/58_faillog-l_no_failcount/login.exp`

- **Purpose**: Automates one failed interactive login attempt for a target user (default `foo`) to populate faillog state.
- **Important symbols/configuration**:
  - Arg handling: uses first CLI arg as username, fallback `foo`.
  - `expect_after default { ... exit 1 }`: fail-fast on unexpected prompt/timeout.
  - `spawn /bin/bash` then `login $user`.
  - Sends wrong password `badpass`, expects return to `login:` prompt, then exits.
- **Dependencies**:
  - `/usr/bin/expect`, system `login` command, shell prompt assumption (`expect "# "`).
- **Integration role**: Provides deterministic failed-auth event used by `faillog.test` before counter reset and output verification.
- **Risks**:
  - Prompt expectations (`"# "`, `"Password: "`, `"login: "`) are environment/locale sensitive.
  - Hardcoded timeout values (`2`, then `5`) may be flaky on slow CI/containers.
  - Assumes root-like shell context where `login` can be invoked and prompt is predictable.
- **Study notes**:
  - Double `set timeout`/`expect_after` blocks appear redundant; likely historical artifact.
  - `send_user` log line aids debugging in CI logs without affecting test state.

