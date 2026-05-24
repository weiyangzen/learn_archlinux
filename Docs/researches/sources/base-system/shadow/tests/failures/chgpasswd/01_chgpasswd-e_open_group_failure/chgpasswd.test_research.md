# Research: sources/base-system/shadow/tests/failures/chgpasswd/01_chgpasswd-e_open_group_failure/chgpasswd.test

Source group: `group-005190-acf9e5e3c724`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chgpasswd/01_chgpasswd-e_open_group_failure/chgpasswd.test`

### Purpose
Negative test for `chgpasswd -e` behavior when `/etc/group` cannot be opened for read/write. It verifies:
- command exits with failure (`status=1`)
- expected error text is produced
- no account database files are modified

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared test harness functions.
- `log_start`, `log_status`: standardized test logging.
- `save_config`, `change_config`, `restore_config`: fixture lifecycle around system account files.
- `trap '... restore_config' 0`: always restore on exit; marks failure unless success path resets trap.
- Failure injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/group`
  - Piped input to `chgpasswd -e`:
    - `nogroup:test`
    - `lp:test2`
- Output assertion:
  - `diff -au data/chgpasswd.err tmp/chgpasswd.err`
- State integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- Runtime tools: `chgpasswd`, `diff`, shell, `cat`, `rm`.
- Project test assets/scripts:
  - `../../../common/open_RDWR_failure.so`
  - `../../../common/compare_file.pl`
  - `data/chgpasswd.err`
  - shared `common/*.sh`.
- Requires environment where test can read/compare real `/etc/*` files under harness control.

### Integration role
Part of the `shadow` failure test suite validating robustness/error handling in password/group update paths. This case specifically guards transactional safety when group-file open fails during encrypted-password batch updates (`-e`).

### Risks
- Strong coupling to exact stderr text (can fail on wording/localization changes).
- Depends on `LD_PRELOAD` behavior; may be flaky or unsupported in constrained runtimes.
- Manipulates system-like account files via harness; incorrect setup/teardown could be hazardous outside isolated test env.
- Assumes exit code `1` specifically.

### Study notes
- The script intentionally inverts command success (`&& exit 1 || { status=$?; }`) to capture expected failure under `set -e`.
- Final success path explicitly calls `restore_config` and clears trap, preventing false FAILURE log.

---

## FILE: `sources/base-system/shadow/tests/failures/chgpasswd/01_chgpasswd-e_open_group_failure/config.txt`

### Purpose
Minimal fixture declaration for this test scenario.

### Important symbols / configuration
- Single line: `group foo, GID 1000`
- Indicates a group fixture entry (`foo`, gid `1000`) used by harness configuration logic.

### Dependencies
- Consumed by shared test configuration machinery (likely via `change_config`/related scripts from `common`).

### Integration role
Provides deterministic group-state input so the failure test can run against a known baseline and verify no unintended mutations.

### Risks
- Format is parser-sensitive; small syntax changes can break fixture loading.
- Very sparse fixture context; may rely heavily on defaults from shared harness.

### Study notes
- Only one declared group suggests this case isolates failure behavior rather than complex group topology interactions.

