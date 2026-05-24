# Research: sources/base-system/shadow/tests/newusers/53_locked_passwd/newusers.test

Source group: `group-006801-c6ef8422b026`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/53_locked_passwd/config.txt`

### Purpose
Placeholder config artifact for this test case directory; in the provided view it is empty.

### Important symbols / configuration
No content is present, so no explicit config knobs, fixtures, or overrides can be identified from this file alone.

### Dependencies
None visible from file content. Any effective config likely comes from sibling fixtures (`config/etc/*`) and shared test helpers, not this file.

### Integration role
Acts as part of the standard per-test layout used in this test suite, but currently contributes no direct behavior.

### Risks
An empty config file can be misleading if maintainers assume it is actively used. If harness logic expects optional directives here, silent no-op behavior may hide missing setup.

### Study notes
Verify in harness code whether `config.txt` is parsed or merely conventional. If parsed, document accepted keys and whether empty files are intentional.

---

## `sources/base-system/shadow/tests/newusers/53_locked_passwd/newusers.test`

### Purpose
Regression/integration test ensuring `newusers` fails cleanly when `/etc/passwd` is already locked, emits the expected message, and does not mutate account databases.

### Important symbols / configuration
- `set -e`: abort on unhandled command failures.
- `log_start`, `log_status`: structured test logging from shared helpers.
- `save_config` / `change_config` / `restore_config`: snapshot and restore system account files for isolated testing.
- `trap '... restore_config; rm -f /etc/passwd.lock' 0`: cleanup on script exit.
- `newusers data/newusers.list 2>tmp/usage.out && exit 1 || { status=$?; }`:
  - Asserts command must fail; if it succeeds, force failure via `exit 1`.
  - Captures failure exit status.
- `test "$status" = "1"`: expected failure code is `1`.
- `diff -au data/usage.out tmp/usage.out`: exact stderr comparison.
- `../../common/compare_file.pl ...`: verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Shared test infrastructure:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- Test fixtures:
  - `data/newusers.list`
  - `data/usage.out`
  - `config/etc/{passwd,group,shadow,gshadow}`
- Runtime/system tools:
  - `sh`, `touch`, `diff`, `cat`, `rm`, `test`, `newusers`
- Requires permissions to create/remove `/etc/passwd.lock` and read/write `/etc/*` in test environment.

### Integration role
Part of shadow’s `newusers` test matrix validating lock-handling/error-path semantics and state safety under contention-like conditions.

### Risks
- Operates on real `/etc/*` paths; unsafe outside isolated/containerized test env.
- Exact stderr diff is brittle across localization or wording changes.
- Exit code contract (`1`) is strict; upstream behavior changes can break test without functional regression.
- Trap cleanup reliability is critical; interrupted runs could leave lock artifacts if environment handling fails.

### Study notes
- Confirm whether test suite enforces `LC_ALL=C` to stabilize message matching.
- Review helper scripts to understand how `/etc` redirection/chroot is implemented.
- Check neighboring `newusers` tests for shared patterns around lock files and error code expectations.

