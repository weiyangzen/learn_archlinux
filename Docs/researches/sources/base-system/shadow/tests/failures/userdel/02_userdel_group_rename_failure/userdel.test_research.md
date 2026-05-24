# Research: sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/userdel.test

Source group: `group-005527-4caffb63031c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/config.txt`

**Purpose**
- Defines fixture state for the failure test case: a `group` entry for `foo` with `GID 1000`.

**Important symbols / configuration**
- `group foo, GID 1000`: indicates the user/group namespace setup expected before `userdel` runs.
- Likely consumed by shared test harness setup (`change_config`) to build `/etc/group`-related test data.

**Dependencies**
- Indirect dependency on the shadow test framework’s config parser (not shown here).
- Coupled to `userdel.test` expectations about `/etc/group` content post-failure.

**Integration role**
- Provides baseline group-state input for the scenario “group rename/write failure during `userdel`”.

**Risks**
- If parser format expectations change, this minimal line may silently fail to apply.
- Tight coupling to hardcoded user/group name `foo` can cause collisions with reused fixtures.

**Study notes**
- Confirm how `config.txt` is transformed into `config/etc/group` in this harness.
- Verify whether `foo` exists as both user and group in the broader fixture set.

---

## FILE: `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/userdel.test`

**Purpose**
- Validates `userdel foo` behavior when writing `/etc/group` fails (simulated rename failure).
- Ensures error handling is correct: exit code, message output, and filesystem rollback/consistency.

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- `save_config`, `change_config`, `restore_config`: fixture lifecycle controls.
- `trap '... restore_config' 0`: guarantees cleanup and failure logging on exit.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/group`
- Expected return code: `status == 10`.
- Golden-file checks:
  - `diff -au data/userdel.err tmp/userdel.err`
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Runtime tools: `userdel`, `diff`, Perl (`compare_file.pl`), shell.
- Shared test artifacts: `data/*`, `config/etc/*`, `tmp/` directory.
- Dynamic linker behavior for `LD_PRELOAD` and the custom `rename_failure.so`.

**Integration role**
- Part of `shadow` failure-suite coverage for transactional integrity around account deletion.
- Specifically targets `/etc/group` write-path failure while ensuring no unintended corruption across account databases.

**Risks**
- Platform sensitivity: `LD_PRELOAD` behavior can differ by libc/security settings.
- Exit-code contract (`10`) is brittle if upstream `userdel` error mapping changes.
- Message diff against `data/userdel.err` can fail on localization or wording changes.
- Assumes deterministic ordering/format in account files for `compare_file.pl`.

**Study notes**
- Map exit code `10` to documented `userdel` error class in source/docs.
- Inspect `rename_failure.so` to confirm failure timing (rename-only vs broader write path).
- Check whether this test is expected to run in isolated namespace/chroot to avoid host `/etc` risk.

