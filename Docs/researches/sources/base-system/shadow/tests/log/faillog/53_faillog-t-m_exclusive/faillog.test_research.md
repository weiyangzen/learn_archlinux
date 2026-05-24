# Research: sources/base-system/shadow/tests/log/faillog/53_faillog-t-m_exclusive/faillog.test

Source group: `group-006498-9cb0ee87695b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/53_faillog-t-m_exclusive/config.txt`

- **Purpose:** Test fixture description for account/group state used by the `faillog` test case in this directory.
- **Important symbols/configuration:**  
  - Comments document known passwords for `root` and `myuser`; explicitly says no testsuite password.  
  - User `foo` is intentionally split across `/etc/group` and `/etc/gshadow` in inconsistent ways (membership-only vs admin-only vs both), including edge cases like `tty` only in gshadow and `users` only in group.
- **Dependencies:** Consumed indirectly by harness helpers (`change_config` / `restore_config`) from shared test infrastructure, not by shell logic directly in this file.
- **Integration role:** Provides deterministic passwd/group/gshadow topology so the test runs in a controlled environment and can focus on CLI option behavior.
- **Risks:**  
  - Fixture comments and actual generated files can drift if shared config tooling changes.  
  - Cross-file group inconsistencies are intentional; future maintainers may “fix” them accidentally and weaken coverage.
- **Study notes:** This fixture looks designed to stress identity database handling generally, even though this specific test validates argument exclusivity.

---

### `sources/base-system/shadow/tests/log/faillog/53_faillog-t-m_exclusive/faillog.test`

- **Purpose:** Verifies `faillog` rejects simultaneous `-t` and `-m` options and emits the expected usage output.
- **Important symbols/configuration:**  
  - `set -e` for fail-fast behavior.  
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.  
  - `log_start`, `log_status` for harness reporting.  
  - `save_config`, `change_config`, `restore_config` for fixture lifecycle.  
  - Exit trap defaults to failure path until success cleanup resets trap (`trap '' 0`).  
  - Captures stderr to `tmp/usage.out`; expects exit status `2`; diffs against golden file `data/usage.out`.
- **Dependencies:**  
  - External command: `faillog`.  
  - Test harness helpers from shared `common/*.sh`.  
  - Filesystem layout: `tmp/` writable and `data/usage.out` present.
- **Integration role:** Negative CLI contract test within Shadow’s `faillog` suite; guards option-parser behavior and user-facing error message stability.
- **Risks:**  
  - Usage text assertions are brittle across localization or minor wording changes.  
  - Assumes `faillog` returns exactly `2` for this misuse; implementation changes could break test semantics.  
  - If `tmp/` is missing or permissions differ, test fails for environmental reasons.
- **Study notes:** Core assertion pattern is “command must fail, with specific status + exact stderr.” This is a strong regression check for parser exclusivity (`-t` vs `-m`).

