# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/09_chgpasswd_usage-e-c_exclusive/config/etc/gshadow

Source group: `group-005680-a7e9326796ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database fixture for the `chgpasswd` test case `09_chgpasswd_usage-e-c_exclusive`; provides deterministic group names/GIDs before command invocation.
- **Important configuration**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) plus `users`, `nogroup`, `crontab`, `Debian-exim`.
  - Numeric GIDs are explicit and mostly Debian-like.
  - No member lists are populated (all trailing fields empty), minimizing side effects from membership parsing.
- **Dependencies**:
  - Must stay aligned with `config/etc/gshadow` by group name.
  - GIDs should match primary GIDs referenced by `config/etc/passwd` users (e.g., `foo:1000` expects group `1000`, which is not present here and may be intentional for this test scope).
- **Integration role**: Input fixture read by shadow/group tooling (`chgpasswd` path) to validate option-handling behavior independent of runtime host `/etc/group`.
- **Risks**:
  - Inconsistency with `gshadow` can cause test failures unrelated to `-e/-c` option parsing.
  - Missing group `1000` for user `foo` could trigger behavior differences if a test path inspects passwd/group consistency.
- **Study notes**: This file emphasizes breadth of groups, not membership complexity.

### `config/etc/gshadow`
- **Purpose**: Secure group database companion fixture for the same `chgpasswd` test.
- **Important configuration**:
  - Most groups use `*` in password field; `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty for all groups (`::`).
- **Dependencies**:
  - One-to-one name alignment with `config/etc/group` is required.
  - Parsed jointly with `group` by group-management utilities.
- **Integration role**: Ensures tests exercise group-password metadata presence while keeping member/admin lists neutral.
- **Risks**:
  - Mixed password markers (`*` vs `x`) may be sensitive to parser expectations across implementations.
  - Any name drift versus `group` breaks fixture validity.
- **Study notes**: The `x` entries likely provide edge coverage for non-uniform gshadow password markers.

### `config/etc/passwd`
- **Purpose**: User account fixture for the test environment, allowing group/password tools to resolve account-to-group relationships.
- **Important configuration**:
  - System users plus `Debian-exim` and test user `foo` (`uid=1000`, `gid=1000`).
  - Shells vary (`/bin/sh`, `/bin/false`, `/bin/bash`) but are likely incidental here.
- **Dependencies**:
  - Primary GIDs should resolve in `config/etc/group` for strict consistency.
  - Username set should correspond to `config/etc/shadow` entries.
- **Integration role**: Supports NSS/account lookups that may occur during tool execution, even in group-focused tests.
- **Risks**:
  - `foo` has gid `1000` with no matching group entry in provided `group`; may be intentional but is a potential portability hazard.
  - If test logic assumes full passwd/shadow parity, missing shadow entry for `foo` is notable.
- **Study notes**: Fixture appears minimal for account identity, not for authentication realism.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `passwd` for isolated test execution.
- **Important configuration**:
  - `root` has a real hash; most system accounts are locked with `*`; `Debian-exim` uses `!`.
  - Aging fields are populated uniformly (`min=0`, `max=99999`, `warn=7`).
- **Dependencies**:
  - Usernames should track `config/etc/passwd` accounts used by test logic.
  - Consumed by shadow-aware utilities even when testing group command-line semantics.
- **Integration role**: Prevents host shadow state from affecting behavior when tests run in a fixture-based environment.
- **Risks**:
  - `passwd` includes `foo` but `shadow` does not; safe if unused, but can fail stricter account validation paths.
  - Different lock markers (`*` vs `!`) may alter behavior in edge paths.
- **Study notes**: This file mainly stabilizes account security metadata so the test can focus on `chgpasswd` option exclusivity (`-e` vs `-c`).

