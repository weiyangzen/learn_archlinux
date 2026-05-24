# Research: sources/base-system/shadow/tests/log/faillog/38_faillog-l-a-u_range/faillog.test

Source group: `group-006441-e1f5334008b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/shadow/tests/log/faillog/38_faillog-l-a-u_range/config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/faillog/38_faillog-l-a-u_range/config.txt)
- **Purpose:** Declares a precondition for this test case: user `foo` exists with UID `1000`.
- **Important symbols/configuration:** `foo`, `UID 1000` are critical because the test later uses `faillog -u 1000-1001`.
- **Dependencies:** Depends on test environment/user fixture provisioning matching this declaration.
- **Integration role:** Serves as human-readable fixture metadata for the `38_faillog-l-a-u_range` scenario.
- **Risks:** If `foo` is absent or UID differs, assertions in the main test can fail for environment reasons, not product behavior.
- **Study notes:** Treat this as an assumption contract for reproducibility.

## FILE: [sources/base-system/shadow/tests/log/faillog/38_faillog-l-a-u_range/faillog.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/faillog/38_faillog-l-a-u_range/faillog.test)
- **Purpose:** End-to-end shell test validating `faillog` behavior with combined options `-l` (lock), `-a` (all), and `-u 1000-1001` (UID range), including users removed from passwd/shadow.
- **Important symbols/configuration:**
  - `set -e` for fail-fast.
  - Sources shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Test actions:
    - Truncates `/var/log/faillog`.
    - Generates failed logins via `./login.exp foo|bar|baz`.
    - Temporarily edits `/etc/passwd` and `/etc/shadow`.
    - Runs `faillog -l 10 -a -u 1000-1001`.
    - Restores account files.
  - Assertions:
    - Compares user list prefix (`cut -c-28`) with `data/faillog.list`.
    - Checks `bar` has `[2-4]s left`.
    - Checks `foo` shows `[10s lock]`.
- **Dependencies:** `faillog`, `expect`, `sed`, `diff`, `grep`, `cut`, writable `/etc/*` and `/var/log/faillog`, and a root-capable test environment.
- **Integration role:** Regression coverage for log/account edge cases where faillog entries exist even when account DB rows are temporarily removed.
- **Risks:**
  - High system impact: modifies `/etc/passwd`, `/etc/shadow`, `/var/log/faillog`.
  - Timing-sensitive assertion (`2-4s left`) can be flaky under load.
  - Output-format sensitivity (`cut -c-28`, exact grep patterns) may break across locale/version formatting changes.
  - Regex portability concern: `sed -e '/^(foo|bar|baz):/d'` uses grouping/alternation without `-E` or escaped BRE forms.
- **Study notes:** Core behavior under test is option interaction plus persistence/reporting semantics, not just command exit status.

## FILE: [sources/base-system/shadow/tests/log/faillog/38_faillog-l-a-u_range/login.exp](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/faillog/38_faillog-l-a-u_range/login.exp)
- **Purpose:** `expect` helper that performs one intentionally failed `login` attempt for a target user.
- **Important symbols/configuration:**
  - User selection from argv (`default "foo"`).
  - `expect_after default { ... FAIL ... exit 1 }` to fail on unexpected dialogue.
  - Spawns `/bin/bash`, runs `login $user`, sends `badpass`, expects return to `login:` prompt, then exits.
- **Dependencies:** `/usr/bin/expect`, interactive `login` prompt behavior, `/bin/bash`.
- **Integration role:** Generates deterministic failed-auth records consumed by `faillog.test`.
- **Risks:**
  - Prompt-string brittleness (`"# "`, `"Password: "`, `"login: "`) across distro/PAM/login variants.
  - Hardcoded short timeouts can cause intermittent failures on slow CI/VMs.
  - Duplicate timeout setup appears redundant.
- **Study notes:** This helper is intentionally minimal and relies on stable TTY prompt contracts; portability is the main weak point.

