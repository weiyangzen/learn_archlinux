# Research: sources/base-system/shadow/tests/log/faillog/48_faillog-m-a-u_range/faillog.test

Source group: `group-006480-b2652856adb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/48_faillog-m-a-u_range/config.txt`
- **Purpose**: Declares precondition for the test scenario: user `foo` must exist with UID `1000`.
- **Important symbols/config**: Single requirement line (`user foo exists, UID 1000`), likely consumed by higher-level test setup tooling.
- **Dependencies**: External harness/parser that reads `config.txt`; system account database state.
- **Integration role**: Anchors UID-range behavior in the main test (`-u 1000-1001`) so at least one known UID is present.
- **Risks**: If `foo` is missing or has different UID, test semantics shift and assertions may become invalid.
- **Study notes**: This file defines only baseline identity state; all behavioral checks happen in `faillog.test`.

## `sources/base-system/shadow/tests/log/faillog/48_faillog-m-a-u_range/faillog.test`
- **Purpose**: End-to-end regression test for `faillog -m 10 -a -u 1000-1001`, including behavior when some users are removed from passwd/shadow.
- **Important symbols/config**:
  - Harness calls: `. ../../../common/config.sh`, `. ../../../common/log.sh`, `log_start`, `save_config`, `change_config`, `restore_config`, `log_status`.
  - Failure guard: `trap 'log_status ... "FAILURE"; restore_config' 0`.
  - Core action: `faillog -m 10 -a -u 1000-1001`.
  - Assertion path: writes `tmp/faillog.out`, extracts `cut -c-28`, diffs against `data/faillog.list`.
- **Dependencies**:
  - Requires root/system-level write access to `/var/log/faillog`, `/etc/passwd`, `/etc/shadow`.
  - Requires `faillog`, `sed`, `diff`, `cut`, and `expect` script `./login.exp`.
- **Integration role**: Validates `shadow` faillog tooling against account-database edge cases (users in logs but temporarily absent from passwd/shadow), then checks report output stability.
- **Risks**:
  - Direct edits to `/etc/passwd` and `/etc/shadow` are high-impact if cleanup fails.
  - Script explicitly does **not** restore `/var/log/faillog` after truncation.
  - `sed -e '/^(foo|bar|baz):/d'` may be regex-flavor sensitive (ERE-style grouping in basic `sed` can be non-portable).
  - Timing/login environment sensitivity (`sleep 1`, interactive `login` behavior).
- **Study notes**:
  - Test intent appears to focus on UID-range/all-users option interaction after failed logins are generated for `foo`, `bar`, `baz`.
  - Expected final user list is externalized in `data/faillog.list`; that file is the canonical oracle for pass/fail semantics.

## `sources/base-system/shadow/tests/log/faillog/48_faillog-m-a-u_range/login.exp`
- **Purpose**: Generates failed login attempts for a target username to populate `/var/log/faillog`.
- **Important symbols/config**:
  - CLI arg handling: defaults to `foo`, accepts one username.
  - `expect_after default { ... exit 1 }` failure handlers.
  - Interaction sequence: `spawn /bin/bash` → `login $user` → send bad password (`badpass`) → expect return to `login:` prompt.
- **Dependencies**:
  - `expect` runtime.
  - System `login` command and prompt strings (`Password: `, `login: `).
  - Environment that yields root-like shell prompt `# `.
- **Integration role**: Helper invoked three times by `faillog.test` (`foo`, `bar`, `baz`) to create controlled failed-attempt records before running `faillog`.
- **Risks**:
  - Prompt-string coupling (`# `, exact `Password:` text) can break across distros/locales/PAM configurations.
  - Duplicate timeout setup is redundant and may hide intent.
- **Study notes**:
  - Script is intentionally minimal and deterministic: one failed attempt per invocation, then exit.
  - Output marker `# password 'badpass' sent` is useful for diagnosing stalled interactions in CI logs.

