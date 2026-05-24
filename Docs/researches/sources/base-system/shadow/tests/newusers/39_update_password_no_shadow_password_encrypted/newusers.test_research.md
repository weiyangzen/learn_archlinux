# Research: sources/base-system/shadow/tests/newusers/39_update_password_no_shadow_password_encrypted/newusers.test

Source group: `group-006742-646b83ce1e9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/39_update_password_no_shadow_password_encrypted/config.txt`

**Purpose**
- Defines the initial account state for this test scenario: user `foo` exists with password `fooPass`, but `foo` has no entry in `/etc/shadow`.

**Important symbols / configuration**
- `User foo exists, with password fooPass`
- `No user foo in shadow`
- These lines are declarative fixtures consumed by the shared test harness (likely via `change_config` in common scripts).

**Dependencies**
- Indirect dependency on the common test framework that parses this config format.
- Depends on NSS/account file behavior where passwd/shadow can be intentionally inconsistent for test setup.

**Integration role**
- Serves as precondition input for `newusers.test`, specifically validating password update behavior when only `/etc/passwd` contains the user.

**Risks / edge cases**
- If config parser behavior changes, fixture may silently stop applying.
- Inconsistent passwd/shadow state is unusual in production; test may not represent common admin paths but is valuable for recovery/legacy cases.

**Study notes**
- Confirm how `common/config.sh` interprets this DSL and how it maps to edits in `/etc/passwd` and `/etc/shadow`.
- Check whether plaintext `fooPass` is transformed before test execution or merely a semantic label in fixture setup.

---

### `sources/base-system/shadow/tests/newusers/39_update_password_no_shadow_password_encrypted/newusers.test`

**Purpose**
- End-to-end regression test ensuring `newusers` can update an existing user’s password using a pre-encrypted input when the user lacks a shadow entry.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `log_start ...`: documents test intent.
- `save_config` / `change_config` / `restore_config`: lifecycle around system file fixture mutation.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on abnormal exit.
- `newusers -c NONE data/newusers.list`: core command under test; `-c NONE` disables extra crypto policy handling (test relies on provided encrypted value).
- `compare_file.pl ... /etc/{passwd,group,shadow,gshadow}`: asserts full-file expected outputs.

**Dependencies**
- Shared scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Test data files under `data/` (`newusers.list`, expected account DB snapshots).
- System tools/files: `newusers`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Integration role**
- Part of `shadow` test suite coverage for `newusers` update semantics, especially migration/corner case where shadow entry is absent.
- Verifies not just password update but global account DB consistency across all four canonical files.

**Risks / edge cases**
- High coupling to exact file formatting/order; harmless formatting changes may fail test.
- Writes to `/etc/*` require isolated test environment; unsafe outside sandbox/container/chroot.
- `trap ... 0` (EXIT) pattern depends on careful disabling (`trap '' 0`) at success path; missing that would misreport status.
- Behavior may vary if `newusers` defaults or hashing policy change across versions.

**Study notes**
- Inspect `data/newusers.list` to confirm pre-encrypted password marker format and expected parsing path.
- Review neighboring tests (`39_*` variants) to compare encrypted vs non-encrypted and shadow-present vs shadow-absent matrices.
- Validate whether `-c NONE` is required for deterministic behavior across distros/build options.

