# Research: sources/base-system/shadow/tests/failures/chgpasswd/02_chgpasswd-e_open_gshadow_failure/chgpasswd.test

Source group: `group-005193-76e542dc8051`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chgpasswd/02_chgpasswd-e_open_gshadow_failure/chgpasswd.test`

**Purpose**
- Negative-path test for `chgpasswd -e`: verifies behavior when `/etc/gshadow` cannot be opened for read/write.
- Confirms command exits with failure and leaves account databases unchanged.

**Important symbols/configuration**
- `set -e`: hard-fail on unexpected command errors.
- `log_start`, `log_status` from `../../../common/log.sh`: test lifecycle reporting.
- `save_config`, `change_config`, `restore_config` from `../../../common/config.sh`: fixture setup/teardown.
- `trap '... restore_config' 0`: ensures rollback on exit/failure.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/gshadow`
  - Forces `open(..., O_RDWR, ...)` failure specifically on gshadow path.
- Expected result checks:
  - exit status must be `1`
  - stderr must match `data/chgpasswd.err` via `diff -au`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match saved fixtures via `compare_file.pl`.

**Dependencies**
- Runtime tools: `chgpasswd`, `diff`, `cat`, shell.
- Project helpers: shared `config.sh`, `log.sh`, `open_RDWR_failure.so`, `compare_file.pl`.
- Expected-output fixture: `data/chgpasswd.err`.

**Integration role**
- Part of `shadow` failure-suite coverage for transactional safety and error reporting.
- Specifically validates that encrypted-password mode (`-e`) does not partially mutate files when gshadow access fails.

**Risks / edge cases**
- Strict full-file stderr diff can be brittle across localization/message text changes.
- Relies on `LD_PRELOAD`; may be sensitive to platform/libc/hardening differences.
- Assumes exact exit code `1`; implementation changes to error-code mapping would fail test even if behavior is otherwise acceptable.

**Study notes**
- Good example of deterministic fault injection + post-condition immutability checks.
- Pattern worth reusing: induce single syscall failure, assert status/message, then verify all related persistent state is unchanged.

---

### FILE: `sources/base-system/shadow/tests/failures/chgpasswd/02_chgpasswd-e_open_gshadow_failure/config.txt`

**Purpose**
- Defines minimal group fixture state for this test scenario.

**Important symbols/configuration**
- `group foo, GID 1000`: test fixture declaration for a group entry.

**Dependencies**
- Consumed by shared test config tooling (`change_config`/fixture generation logic from common scripts).

**Integration role**
- Supplies baseline account/group metadata needed before invoking `chgpasswd` failure path.

**Risks / edge cases**
- Minimal fixture may not expose interactions with multiple groups/users beyond the explicit test input (`nogroup`, `lp`).

**Study notes**
- Indicates the test is intentionally narrow: validate gshadow open failure handling, not broad group topology behavior.

