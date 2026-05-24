# Research: sources/base-system/shadow/tests/log/faillog/33_faillog-l-u_user/faillog.test

Source group: `group-006421-36b788739425`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/33_faillog-l-u_user/config.txt`
- **Purpose**: Declares precondition data for this test case: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**:
  - `user foo exists, UID 1000`: likely consumed by higher-level test setup tooling to ensure account presence/identity stability.
- **Dependencies**: Implicit dependency on test harness/parser that reads `config.txt` conventions.
- **Integration role**: Anchors deterministic behavior for `faillog -u foo`; without a known existing user, lock/entry assertions would be unreliable.
- **Risks**:
  - UID assumption can break on systems where `foo` has a different UID.
  - If parser semantics differ, this file may be ignored silently.
- **Study notes**:
  - Verify where `config.txt` is parsed in the shadow test framework and whether UID is enforced vs advisory.

### `sources/base-system/shadow/tests/log/faillog/33_faillog-l-u_user/faillog.test`
- **Purpose**: End-to-end shell test validating `faillog -l 10 -u foo` behavior and output formatting/selection in `/var/log/faillog`.
- **Important symbols/configuration**:
  - Harness includes: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle controls: `save_config`, `change_config`, `restore_config`, trap on exit.
  - Test actions:
    - Truncate `/var/log/faillog`.
    - Trigger failed logins for `foo`, `bar`, `baz` via `login.exp`.
    - Run `faillog -l 10 -u foo` (comment says “reset baz” but command targets `foo`; likely stale comment).
    - Capture `faillog` output and compare filtered user list against golden file `data/faillog.list`.
    - Assert lock display format: `grep "^foo .* \[10s lock\]$"`.
- **Dependencies**:
  - External commands: `faillog`, `grep`, `cut`, `diff`, `cat`, `sleep`.
  - Requires writable `/var/log/faillog`, root-like privileges for `login` interactions, and `expect` script success.
  - Depends on fixture `data/faillog.list`.
- **Integration role**:
  - Regression test for faillog CLI behavior: per-user lock configuration and reporting format.
  - Verifies both semantic output (which users show failures) and presentation details (`[10s lock]`).
- **Risks**:
  - Highly environment-sensitive (timing, PAM/login stack behavior, locale/output format drift).
  - Directly truncating `/var/log/faillog` and note says it “will not be restored” increases side effects outside test isolation.
  - Hardcoded grep on English strings (`left|lock`) may fail under localization.
  - Sleep-based synchronization (`sleep 2`) can be flaky under load.
- **Study notes**:
  - Inspect harness cleanup guarantees for `/var/log/faillog`.
  - Confirm intended meaning of `-l` (lock time vs reset wording mismatch).
  - Check whether output assertions should be made locale-independent.

### `sources/base-system/shadow/tests/log/faillog/33_faillog-l-u_user/login.exp`
- **Purpose**: Drives an interactive failed login attempt for a specified user to generate faillog entries.
- **Important symbols/configuration**:
  - Argument handling: defaults user to `foo` if none provided.
  - `expect_after default` failure handlers (duplicated with two timeout settings).
  - Spawns `/bin/bash`, runs `login <user>`, sends password `badpass`, expects return to `login:` prompt, then exits.
- **Dependencies**:
  - `expect` runtime, `/bin/bash`, system `login` command/prompt behavior.
  - Assumes root shell prompt `# ` and exact prompt texts (`Password: `, `login: `).
- **Integration role**:
  - Reusable stimulus generator for failed-auth events used by `faillog.test`.
  - Encapsulates interactive login mechanics so shell test can stay linear.
- **Risks**:
  - Prompt text assumptions make it brittle across distro/custom PAM/login message changes.
  - Duplicate timeout/`expect_after` blocks may be accidental; could obscure intended timeout behavior.
  - Very short timeouts may cause intermittent failures in slow CI/VMs.
- **Study notes**:
  - Validate whether this script is shared across other faillog tests and if prompt matching should be regex-relaxed.
  - Consider consolidating timeout logic to reduce ambiguity.

