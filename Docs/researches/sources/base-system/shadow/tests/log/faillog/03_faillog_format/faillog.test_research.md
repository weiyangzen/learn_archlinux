# Research: sources/base-system/shadow/tests/log/faillog/03_faillog_format/faillog.test

Source group: `group-006313-63d4dbb048c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/03_faillog_format/config.txt`

**Purpose**
- Test fixture precondition: declares that user `foo` must exist with UID `1000`.

**Important symbols/configuration**
- `foo`, `UID 1000` are hard requirements for the scenario.
- This likely feeds shared test setup logic (from common harness) rather than being parsed directly here.

**Dependencies**
- Depends on the test environment having account state matching this file.

**Integration role**
- Anchors identity assumptions used by `login.exp` (`login foo`) and expected `faillog` output formatting in `faillog.test`.

**Risks**
- If UID/user mapping differs (e.g., `foo` absent or different UID), output rows or account lookup behavior may differ and cause false failures.

**Study notes**
- Confirm how `common/config.sh` consumes `config.txt` to enforce/validate preconditions.


## `sources/base-system/shadow/tests/log/faillog/03_faillog_format/faillog.test`

**Purpose**
- End-to-end format test for `faillog`: after one failed login for `foo`, verify displayed line format matches expected template.

**Important symbols/configuration**
- Harness hooks: `. ../../../common/config.sh`, `. ../../../common/log.sh`, `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Safety/cleanup: `set -e`, `trap ... restore_config`.
- Test action:
  - Truncates `/var/log/faillog` (`> /var/log/faillog`) to start clean.
  - Builds expected outputs `tmp/faillog.out1` and `tmp/faillog.out2` from baseline `data/faillog.out`.
  - Appends dynamic line with `printf "%-9s   %5d    %5d   %s  %s\n" foo 1 0 "$DATE" ""`.
  - Runs `./login.exp` to generate one failure.
  - Captures `faillog > tmp/faillog.out`.
  - Accepts one of two expected timestamps via `diff ... out1 || diff ... out2`.

**Dependencies**
- External binaries: `faillog`, `date`, `diff`, `ls`, `sort`, `tail`, shell utilities.
- Requires writable `/var/log/faillog` and permission to run `login`.
- Depends on `login.exp` behavior and baseline fixture `data/faillog.out`.
- Locale pinned with `LC_ALL=C` for stable date formatting.

**Integration role**
- Verifies CLI output contract of `shadow` logging tools against PAM/login-generated failure records.
- Fits as regression test guarding display format and record count behavior.

**Risks**
- Time race around second boundaries; mitigated partially by dual expected files.
- Environment-sensitive formatting (timezone, locale, distro `faillog` output differences).
- Direct modification of `/var/log/faillog` can be risky outside isolated test env.
- `TTY` is computed but unused; suggests stale logic or incomplete assertion.
- Comment notes uncertainty: “pam_tally do not report the line of failure ?” indicates brittle assumptions.

**Study notes**
- Investigate why two timestamps are needed and whether deterministic clock mocking is possible.
- Review whether `/var/log/faillog` should be restored or isolated via container/chroot.
- Trace baseline `data/faillog.out` contents to understand expected header/columns.


## `sources/base-system/shadow/tests/log/faillog/03_faillog_format/login.exp`

**Purpose**
- Drives interactive failed login attempt for user `foo` to create a faillog record.

**Important symbols/configuration**
- `#!/usr/bin/expect`, `set timeout 5`.
- Failure handler: `expect_after default { ... exit 1 }`.
- Flow:
  - `spawn /bin/bash`, expect root prompt `# `.
  - Send `login foo`, expect `Password: `.
  - Send `badpass`, expect return to `login: ` prompt.
  - Send `exit`, `exit 0`.

**Dependencies**
- `expect` runtime and `/bin/bash`.
- `login` command availability and prompt strings matching hardcoded patterns.
- Shell prompt expected as `# ` (assumes root-like environment/configured PS1).

**Integration role**
- Acts as event generator for `faillog.test`; creates the failed-authentication record that `faillog` later reports.

**Risks**
- Prompt-string brittleness (`# `, `Password: `, `login: `) across locales/configurations.
- Short timeout (`5s`) may cause flakes on slow CI.
- Hardcoded bad password and direct interactive flow can fail under PAM modules with extra prompts (2FA, banners, lockout text).

**Study notes**
- For portability, consider more flexible prompt regexes and locale normalization.
- Confirm test harness enforces expected prompt/env before running this script.

