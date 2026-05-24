# Research: sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/gpasswd.test

Source group: `group-005854-7cbc1fcaa43a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/config.txt`

- **Purpose:** Documents the test fixture assumptions for this case: no testsuite password setup, known root/myuser credentials, and a baseline identity (`user foo` in `users`).
- **Important symbols/config:**
  - Comments define expected credential context (`rootF00barbaz`, `myuserF00barbaz`), likely reused by shared harness setup.
  - The explicit membership line (“user foo, in group users”) defines the target group state before running `gpasswd -R users`.
- **Dependencies:** Consumed indirectly by shared test setup logic (`change_config` / config staging), not by direct shell parsing in this file.
- **Integration role:** Serves as human-readable and fixture-side metadata for the `30_gpasswd_lock_password-no_gshadow_file` scenario, helping ensure reproducible preconditions.
- **Risks:**
  - If shared harness parsing rules change, free-form text/comments here could drift from actual applied fixture state.
  - Credential comments can become stale and mislead debugging if common config changes elsewhere.
- **Study notes:** Treat this as scenario documentation plus fixture input hints; verify actual applied state via generated `/etc/*` files during test execution.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/gpasswd.test`

- **Purpose:** Validates that `gpasswd -R users` (lock group password) behaves safely when `/etc/gshadow` is absent, specifically without unintended edits to passwd/group/shadow and without recreating gshadow.
- **Important symbols/config:**
  - `set -e`: fail-fast behavior.
  - Sources shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup/logging on exit.
  - Core action: `gpasswd -R users`.
  - Assertions:
    - `/etc/passwd` equals `config/etc/passwd`
    - `/etc/group` equals `data/group`
    - `/etc/shadow` equals `config/etc/shadow`
    - `/etc/gshadow` must not exist
  - Comparator utility: `../../../common/compare_file.pl`.
- **Dependencies:**
  - Shadow test harness utilities (`config.sh`, `log.sh`, `compare_file.pl`).
  - Fixture files under `config/` and `data/`.
  - System tools: `gpasswd`, `rm`, `test`.
  - Permission/environment assumptions: ability to modify `/etc/*` in test sandbox/container.
- **Integration role:** One targeted regression test in the `grouptools/gpasswd` suite for “no gshadow file” behavior; protects compatibility/robustness for minimal or damaged account databases.
- **Risks:**
  - Environment-sensitive: unsafe outside isolated test systems because it touches real `/etc/*`.
  - Compares full files; minor unrelated formatting/order differences can cause brittle failures.
  - Assumes `gpasswd -R` should not recreate `gshadow`; behavior changes across versions could break expectation.
- **Study notes:** Focus on the invariant being tested: lock operation should be no-op for other account files when gshadow is missing. The trap/restore pattern is central for safe test hygiene and is reusable across adjacent tests.

