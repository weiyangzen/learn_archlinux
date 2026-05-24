# Research: sources/base-system/shadow/tests/failures/chage/02_chage_openRO_passwd_failure/config.txt

Source group: `group-005175-a80d636ac991`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chage/02_chage_openRO_passwd_failure/chage.test`

**Purpose**
- Negative test for `chage`: verifies `chage -l bin` reports failure when `/etc/passwd` cannot be opened as writable.
- Confirms failure behavior includes both exit status and expected stderr output, while leaving account databases unchanged.

**Important symbols / configuration**
- `set -e`: abort on unhandled command errors.
- Common harness:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Failure injection:
  - `LD_PRELOAD=../../../common/open_RDONLY_failure.so`
  - `FAILURE_PATH=/etc/passwd`
- Binary permission setup:
  - `chmod g-s /usr/bin/chage` before test.
  - `chmod g+s /usr/bin/chage` restored after call and in trap.
- Expected outputs:
  - Exit code must be `1`.
  - `tmp/chage.err` must match `data/chage.err` via `diff -au`.

**Dependencies**
- Runtime tools: `chmod`, `diff`, `cat`, shell utilities.
- Test assets/scripts:
  - `open_RDONLY_failure.so` (fault-injection preload library)
  - `../../../common/compare_file.pl`
  - golden stderr file `data/chage.err`
  - snapshot files under `config/etc/*`.

**Integration role**
- Part of `shadow` test suite under `tests/failures/chage/...`.
- Exercises robustness/error-reporting path rather than normal functionality.
- Also acts as regression guard for side effects on `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Risks / fragility**
- Hard-coded `/usr/bin/chage` and setgid expectations; environment/package differences can break test.
- Requires privileges/capabilities to modify `chage` mode and system account files.
- `LD_PRELOAD`-based fault injection may be blocked by hardened runtime/policy.
- Trap ensures cleanup, but abnormal interruption outside shell control could leave mode/config altered.

**Study notes**
- The test intentionally inverts success logic: if `chage` unexpectedly succeeds, script exits `1`.
- Main assertions are three-layered: process status, stderr text, and zero mutation of auth DB files.
- Good example of deterministic failure-path testing with injected syscall-level behavior.

---

### FILE: `sources/base-system/shadow/tests/failures/chage/02_chage_openRO_passwd_failure/config.txt`

**Purpose**
- Declares minimal fixture content for this test scenario.

**Important symbols / configuration**
- Contains one entry: `group foo, GID 1000`.

**Dependencies**
- Consumed by the shared config/test harness (`config.sh` flow), not directly parsed in `chage.test`.

**Integration role**
- Provides controlled baseline group-state context when `change_config` prepares test files.

**Risks / fragility**
- Sparse config means assumptions depend heavily on inherited defaults from common harness.
- If parser expectations for format change, this single-line fixture can silently become ineffective.

**Study notes**
- This file is intentionally minimal; the primary behavior under test is passwd open failure, not group semantics.

