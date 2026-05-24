# Research: sources/base-system/shadow/tests/failures/userdel/12_userdel_open_subuid_failure/userdel.test

Source group: `group-005568-22aa4e6f3cc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/12_userdel_open_subuid_failure/config.txt`

**Purpose**
- Provides fixture data for the test scenario: defines a `foo` group with `GID 1000` so account/group state is controlled before running `userdel`.

**Important symbols/configuration**
- `group foo, GID 1000`: minimal declarative input consumed by the shared test config machinery (`change_config` workflow from common scripts).

**Dependencies**
- Indirectly depends on the parser/loader used by the test harness (`common/config.sh` and related tooling), not visible in this snippet.

**Integration role**
- Acts as part of the pre-test filesystem/account snapshot under `config/` used to validate that failed `userdel` attempts do not mutate system files.

**Risks**
- Sparse fixture content means behavior relies heavily on defaults from shared harness and other config files; if harness parsing rules change, this file may silently become insufficient.

**Study notes**
- To fully understand data application semantics, inspect how `save_config`, `change_config`, and fixture generation interpret `config.txt` records.

---

## FILE: `sources/base-system/shadow/tests/failures/userdel/12_userdel_open_subuid_failure/userdel.test`

**Purpose**
- Negative test verifying `userdel` reports failure and exits with expected status when `/etc/subuid` cannot be opened for read/write.
- Confirms operation is non-destructive: `passwd/group/shadow/gshadow/subgid/subuid` remain unchanged after failure.

**Important symbols/configuration**
- `LD_PRELOAD=.../open_RDWR_failure.so` with `FAILURE_PATH=/etc/subuid`: fault injection hook to force open failure on target path.
- Expected exit status: `16` (`test "$status" = "16"`).
- Golden stderr check: `diff -au data/userdel.err tmp/userdel.err`.
- Safety/cleanup:
  - `set -e` for strict failure handling.
  - `trap '... restore_config' 0` ensures rollback on failure/success until explicitly cleared.
  - `save_config` / `restore_config` / `change_config` manage test isolation.

**Dependencies**
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Shared test assets/tools:
  - `../../../common/open_RDWR_failure.so` (preload fault injector).
  - `../../../common/compare_file.pl` (postcondition file equality checks).
- External command under test: `userdel`.

**Integration role**
- Belongs to `shadow` failure tests, targeting error-path correctness and transactional safety for account deletion code when subordinate UID database is inaccessible.

**Risks**
- Exit code `16` is hardcoded; changes in upstream error-code mapping may fail test even if behavior is otherwise acceptable.
- String-level stderr diff is brittle to wording/localization changes.
- Assumes environment supports `LD_PRELOAD`; restricted/sanitized environments may invalidate fault injection.
- Uses real `/etc/*` paths via harness indirection; misconfigured isolation could make test unsafe outside controlled environment.

**Study notes**
- This test validates both user-visible diagnostics and data integrity, making it a good reference for “fail fast + no partial writes” expectations in account-management paths.
- Follow-up reading target: implementation path in `userdel` that opens `/etc/subuid` and maps open failure to status `16`.

