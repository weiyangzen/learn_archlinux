# Research: sources/base-system/shadow/tests/failures/pwck/05_pwck_sort_system_passwd_rename_failure/config.txt

Source group: `group-005420-2c7a5122ff27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/pwck/05_pwck_sort_system_passwd_rename_failure/config.txt`

**Purpose**
- Minimal fixture declaration for the test scenario: defines one group entry (`foo`, GID `1000`).

**Important symbols / configuration**
- `group foo, GID 1000`: likely consumed by the shared test setup tooling to generate `/etc/group`-related test state.

**Dependencies**
- Indirect dependency on the shadow test harness parsers/generators (not shown here) that interpret `config.txt`.

**Integration role**
- Supplies deterministic account/group baseline data so `pwck -s` failure-path behavior can be tested without unrelated data noise.

**Risks**
- If harness parsing rules change, this compact line may be misread silently.
- Sparse fixture content may miss edge cases (multiple groups, ordering collisions, invalid IDs).

**Study notes**
- Verify where `config.txt` is parsed in `tests/common` to confirm exact grammar and whether it also drives expected `config/etc/*` snapshots.

---

## `sources/base-system/shadow/tests/failures/pwck/05_pwck_sort_system_passwd_rename_failure/pwck.test`

**Purpose**
- Negative test for `pwck -s`: validates behavior when writing `/etc/passwd` fails during rename (simulated via `LD_PRELOAD` fault injection).

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failure.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness functions (`save_config`, `change_config`, `restore_config`, `log_*`).
- `LD_PRELOAD=../../../common/rename_failure.so FAILURE_PATH=/etc/passwd`: injects rename failure specifically for `/etc/passwd`.
- Expected exit status: `5`.
- Error output check: `diff -au data/pwck.err tmp/pwck.err`.
- Post-condition checks: `compare_file.pl` verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`.

**Dependencies**
- Runtime: `pwck` binary, POSIX shell, `diff`, perl (`compare_file.pl`), writable `tmp/`.
- Test harness artifacts: `rename_failure.so`, expected stderr file `data/pwck.err`, config snapshots under `config/etc/`.

**Integration role**
- Guards a failure-handling contract: on rename/write failure during sort, `pwck` must:
  1. return status `5`,
  2. emit the expected error message,
  3. avoid corrupting account databases.

**Risks**
- Exact stderr diff is brittle across localization/message wording changes.
- Hardcoded status `5` ties test to implementation-specific exit-code semantics.
- `LD_PRELOAD`-based fault injection may behave differently across libc/linker environments.

**Study notes**
- Check shadow’s documented `pwck` exit code mapping to confirm why `5` is the correct failure class.
- Review `rename_failure.so` implementation to ensure only target path rename fails and no side effects leak to other file ops.

