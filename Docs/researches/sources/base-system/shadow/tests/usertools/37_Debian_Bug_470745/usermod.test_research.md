# Research: sources/base-system/shadow/tests/usertools/37_Debian_Bug_470745/usermod.test

Source group: `group-007454-bff7ba9a62ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/37_Debian_Bug_470745/config.txt`

### Purpose
Defines the initial account-state assumptions for this test case: two existing users (`foo`, `foo2`) with fixed UIDs (`1000`, `1001`).

### Important Symbols / Configuration
- `user foo exists, UID 1000`
- `user foo2 exists, UID 1001`

This is declarative fixture metadata used by the surrounding test harness.

### Dependencies
- Depends on the shadow test framework interpreting this config format.
- Implicitly depends on deterministic UID allocation and pre-test system seeding.

### Integration Role
Provides baseline identity data for the `37_Debian_Bug_470745` scenario so the script can run in a known environment and compare post-conditions against expected files.

### Risks
- If harness parsing rules change, these assumptions may be ignored silently.
- UID collisions with host/test environment state could invalidate test determinism.

### Study Notes
- Treat this as fixture contract, not executable logic.
- Cross-check with expected `data/*` snapshots when debugging failures.

---

## `sources/base-system/shadow/tests/usertools/37_Debian_Bug_470745/usermod.test`

### Purpose
Regression-style shell test validating `usermod` failure behavior when group membership changes encounter an inconsistent/duplicate naming condition in `/etc/gshadow` (per test name tied to Debian bug 470745).

### Important Symbols / Configuration
- `set -e`: fail fast for unexpected command errors.
- Harness imports:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure.
- Core scenario steps:
  - Create groups `tr` and `rtr`.
  - Create user `tr` with primary group `tr`.
  - Mutate `/etc/gshadow` via Perl substitution `s/rtr/tr/g` to force conflicting state.
  - Run `usermod -G tr tr`, expect failure.
- Assertions:
  - Exit status must equal `10`.
  - STDERR must match `data/usermod.err`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match golden files via `compare_file.pl`.

### Dependencies
- System tools: `groupadd`, `useradd`, `usermod`, `perl`, `diff`, `cat`, `rm`.
- Shadow test harness scripts and comparator utility.
- Writable system account databases in test sandbox (`/etc/*`).

### Integration Role
Acts as an end-to-end negative test for `usermod` error handling and rollback/integrity guarantees across account DB files when group metadata is malformed/conflicted.

### Risks
- Direct in-place edit of `/etc/gshadow` is fragile; relies on controlled test isolation.
- Hardcoded expected status `10` is implementation-coupled and may break if error-code mappings change.
- Golden stderr diff can be brittle to wording/localization changes.

### Study Notes
- Key invariant: failed `usermod` must not leave partial mutations in passwd/group/shadow/gshadow.
- Useful pattern: assert both error semantics (status/message) and state integrity (file snapshots).
- If failures occur, inspect `tmp/usermod.err` first, then compare which account file diverged.

