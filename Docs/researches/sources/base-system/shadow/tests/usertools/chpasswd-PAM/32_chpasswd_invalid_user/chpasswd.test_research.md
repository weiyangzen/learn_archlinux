# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/chpasswd.test

Source group: `group-007670-6a55b024b1e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/chpasswd.test`

- **Purpose**
  - Regression test for `chpasswd` (PAM path) when input contains an invalid/nonexistent user.
  - Verifies failure signaling, error output, and resulting account database state.

- **Important symbols / configuration**
  - `set -e`: fail-fast behavior for unexpected command errors.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared test harness for environment mutation and logging.
  - `save_config` / `change_config` / `restore_config`: snapshots and restores `/etc` test state.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure log on exit unless explicitly cleared.
  - Input payload to `chpasswd`:
    - `nobody:test`
    - `bar:bar2` (expected invalid user trigger)
    - `lp:test2`
  - Captures stderr to `tmp/chpasswd.err`, expects non-zero status and specifically `1`.
  - Exact stderr assertion via `diff -au data/chpasswd.err tmp/chpasswd.err`.
  - File-state assertions via `compare_file.pl`:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `data/shadow`
    - `/etc/gshadow` vs `config/etc/gshadow`

- **Dependencies**
  - Runtime tools: `sh`, `chpasswd`, `diff`, `cat`, `rm`.
  - Test utilities: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - Fixtures: `data/chpasswd.err`, `data/shadow`, `config/etc/*`.

- **Integration role**
  - Negative test case in `shadow`’s `usertools/chpasswd-PAM` suite (`32_chpasswd_invalid_user`).
  - Confirms expected behavior and state transitions when a batch includes at least one unknown account.

- **Risks / fragility**
  - Exact stderr diff is sensitive to message wording, locale, and PAM/backend differences.
  - Exit-code check is strict (`1`); platform/toolchain variants could differ.
  - Relies on harness-managed `/etc` mutation; misconfigured test environment could be destructive or flaky.
  - Uses `set -e` with a guarded failing command; logic is correct but easy to break if refactored.

- **Study notes**
  - To fully understand semantics (all-or-nothing vs partial updates), inspect `data/shadow` expected output.
  - Inspect `data/chpasswd.err` to document exact expected diagnostics and user-order handling.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/config.txt`

- **Purpose**
  - No content; likely placeholder for per-test config overrides.

- **Important symbols / configuration**
  - Empty file: no explicit local overrides declared here.

- **Dependencies / integration role**
  - Presence may be convention-driven by test layout tooling, even when unused.

- **Risks**
  - None directly from content; only potential confusion if readers expect active config here.

- **Study notes**
  - If behavior appears environment-specific, verify whether the harness reads this file implicitly despite being empty.

