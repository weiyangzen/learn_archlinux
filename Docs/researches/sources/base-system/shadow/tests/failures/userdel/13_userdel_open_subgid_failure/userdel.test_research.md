# Research: sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/userdel.test

Source group: `group-005572-7c19c7350b8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/config.txt`

### Purpose
Defines minimal fixture input for this failure test: a single group entry `foo` with `GID 1000`.

### Important Symbols / Configuration
- `group foo, GID 1000`: seed state for test account/group environment.

### Dependencies
- Consumed by the Shadow test harness via `change_config`/fixture setup in the paired `userdel.test`.
- Indirectly depends on parser conventions used by common test utilities.

### Integration Role
Provides deterministic baseline data so `userdel foo` can be attempted and post-failure file integrity can be validated.

### Risks
- If fixture grammar changes upstream, this line may silently stop creating expected state.
- Minimal fixture may miss edge interactions (multiple groups, supplemental memberships).

### Study Notes
- Confirm how `config.txt` maps into generated `config/etc/*` files in `../../../common/config.sh`.
- Check whether user `foo` is declared elsewhere (likely in generated passwd/shadow fixtures, not this file alone).

---

## FILE: `sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/userdel.test`

### Purpose
Negative-path regression test: verifies `userdel` reports failure and performs no account-file mutations when `/etc/subgid` cannot be opened for read/write.

### Important Symbols / Configuration
- `set -e`: fail fast on unexpected command failures.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `restore_config` / `change_config`: snapshot, prepare, and restore system file fixtures.
- `trap '...FAILURE...restore_config' 0`: ensures cleanup and failure logging on premature exit.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/subgid`
- Expected exit status: `18`.
- Expected stderr check: `diff -au data/userdel.err tmp/userdel.err`.
- Integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

### Dependencies
- Common harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Preload shim: `../../../common/open_RDWR_failure.so`.
- Comparator utility: `../../../common/compare_file.pl`.
- Golden output: `data/userdel.err`.
- Runtime command under test: `userdel`.

### Integration Role
Part of Shadow’s failure-suite for `userdel`; enforces transactional behavior and correct diagnostics when subordinate ID file access fails.

### Risks
- Exit code `18` is tightly coupled to implementation constants; changes can break test without behavior regression.
- `LD_PRELOAD`-based injection may be fragile across libc/platform/security settings.
- Full stderr `diff` is strict and can fail on harmless wording/format changes.
- Test appears to touch real `/etc/*`; relies heavily on harness isolation correctness.

### Study Notes
- Map status `18` to the exact Shadow error enum/constant in source for maintainability.
- Inspect `open_RDWR_failure.so` to confirm only `/etc/subgid` open path is intercepted.
- Verify whether `userdel` should attempt rollback or short-circuit before any file writes; this test asserts no file changes either way.

