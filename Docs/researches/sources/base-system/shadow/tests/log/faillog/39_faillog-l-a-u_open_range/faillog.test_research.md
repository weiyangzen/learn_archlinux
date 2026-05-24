# Research: sources/base-system/shadow/tests/log/faillog/39_faillog-l-a-u_open_range/faillog.test

Source group: `group-006445-d14ca29e7add`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/39_faillog-l-a-u_open_range/config.txt`
- **Purpose**: Declares a test precondition: user `foo` must exist with UID `1000`.
- **Important symbols/config**: Single invariant line, consumed by surrounding test harness/process docs.
- **Dependencies**: System account database (`/etc/passwd`, `/etc/shadow`) must match this assumption before test start.
- **Integration role**: Anchors expected behavior of `faillog -u -1001` range handling (UID upper-bound includes `1000`).
- **Risks**: If `foo` is missing or UID differs, assertions in the test script become misleading/failing for the wrong reason.
- **Study notes**: Treat as required fixture metadata, not executable logic.

### `sources/base-system/shadow/tests/log/faillog/39_faillog-l-a-u_open_range/faillog.test`
- **Purpose**: End-to-end regression test for `faillog -l 10 -a -u -1001`, validating lock output and listing behavior when some users are removed/restored.
- **Important symbols/configuration**:
  - Harness calls: `. ../../../common/config.sh`, `. ../../../common/log.sh`
  - Lifecycle: `save_config`, `change_config`, `restore_config`, `trap ... 0`
  - Core command under test: `faillog -l 10 -a -u -1001`
  - Output checks: `diff` against `data/faillog.list`, `grep` for `bar` remaining lock time and `foo` exact `10s lock`.
- **Dependencies**:
  - Binaries/tools: `faillog`, `login`, `expect`, `sed`, `diff`, `grep`, `cut`.
  - Filesystem/system state: writable `/var/log/faillog`, mutable `/etc/passwd` and `/etc/shadow`, `tmp/` and `data/` test assets.
  - Peer script: `./login.exp`.
- **Integration role**: Exercises real login-failure recording, then verifies `faillog` display/lock semantics across UID range and account-file churn.
- **Risks**:
  - High host impact if not isolated (modifies `/etc/passwd`, `/etc/shadow`, `/var/log/faillog`).
  - Timing brittleness (`sleep 1`, expects `[234]s left`).
  - Locale/prompt dependency from downstream `login.exp`.
  - `sed '/^(foo|bar|baz):/d'` relies on regex flavor; in standard BRE this pattern is likely non-matching without escaped groups/alternation.
- **Study notes**:
  - Verify what `change_config` toggles (PAM/login config) to understand lock math.
  - Inspect `data/faillog.list` to see exact expected user-list policy (existing vs non-existing accounts).

### `sources/base-system/shadow/tests/log/faillog/39_faillog-l-a-u_open_range/login.exp`
- **Purpose**: Drives one failed login attempt for a specified user to populate `/var/log/faillog`.
- **Important symbols/configuration**:
  - Arg handling: default user `foo`, override via single CLI arg.
  - Failure policy: `expect_after default { ... exit 1 }`.
  - Interaction: spawn `/bin/bash`, run `login $user`, send password `badpass`, expect return to `login:` prompt.
- **Dependencies**:
  - `expect` runtime and `/bin/bash`.
  - `login` command behavior and exact prompt strings (`"Password: "`, `"login: "`, root shell prompt `"# "`).
- **Integration role**: Reusable helper invoked by `faillog.test` for `foo`, `bar`, `baz` to generate controlled failed-auth entries.
- **Risks**:
  - Prompt-string and locale sensitivity can break matching.
  - Duplicate timeout/`expect_after` setup appears redundant and may hide intent.
  - Uses fixed sleeps/timeouts, so slow environments may flake.
- **Study notes**:
  - If failures are flaky, first check prompt localization and whether shell prompt is actually `# ` in the test environment.

