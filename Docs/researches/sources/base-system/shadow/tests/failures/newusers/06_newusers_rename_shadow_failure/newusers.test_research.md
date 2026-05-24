# Research: sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/newusers.test

Source group: `group-005391-52997ace9278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (`sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config.txt`)

**Purpose**
- Provides minimal group-state fixture content for this failure test case: one group entry, `foo` with `GID 1000`.

**Important symbols / configuration**
- `group foo, GID 1000`
- Likely consumed by shared test harness setup (`change_config` / fixture staging), not directly executed.

**Dependencies**
- Indirect dependency on test harness logic in shared scripts that parse/apply config fixtures.
- Tied to expected filesystem state checks later in `newusers.test` (`/etc/group` comparison).

**Integration role**
- Establishes deterministic baseline group database state before `newusers` is invoked under induced failure conditions.

**Risks**
- Very sparse fixture; if parser expectations change (format, separators), this line could silently stop applying as intended.
- If GID `1000` conflicts with host/container assumptions, test stability may vary unless fully isolated.

**Study notes**
- Verify how `config.txt` is interpreted by `../../../common/config.sh` to confirm grammar and application scope.

---

## `newusers.test` (`sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/newusers.test`)

**Purpose**
- Validates that `newusers` correctly reports and fails when writing `/etc/shadow` fails during rename.
- Confirms failure handling is transactional (no unintended changes to passwd/group/shadow/gshadow files).

**Important symbols / configuration**
- `set -e`: abort on unhandled errors.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on exit unless cleared.
- `LD_PRELOAD=../../../common/rename_failure.so` with `FAILURE_PATH=/etc/shadow`: fault injection point.
- Expected exit status: `1`.
- Error-output oracle: `diff -au data/newusers.err tmp/newusers.err`.
- State verification via `../../../common/compare_file.pl` against expected fixtures.

**Dependencies**
- Shared harness scripts:  
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)  
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Fault injector: `../../../common/rename_failure.so`
- Test data/expected outputs: `data/newusers.list`, `data/newusers.err`, `data/passwd`, `config/etc/group`, `config/etc/shadow`, `config/etc/gshadow`
- External command under test: `newusers`

**Integration role**
- Part of `shadow` failure-regression suite for `newusers`; specifically targets rename failure path for shadow file updates.
- Guards both user-facing diagnostics and filesystem consistency guarantees after write-path failure.

**Risks**
- Hardcoded `/etc/*` paths imply privileged or sandboxed test environment requirements.
- Exact stderr diff is brittle to message wording/localization changes.
- Relies on `LD_PRELOAD`; may fail in environments restricting preload or with differing loader behavior.
- `set -e` plus compound command logic is careful but can be fragile if command structure changes.

**Study notes**
- Examine `rename_failure.so` behavior to confirm whether failure is injected on `rename()` only or broader operations.
- Confirm `newusers` expected semantics around partial updates and rollback guarantees for this scenario.
- If extending tests, consider pattern-matching key diagnostics rather than full stderr byte-for-byte where message churn is expected.

