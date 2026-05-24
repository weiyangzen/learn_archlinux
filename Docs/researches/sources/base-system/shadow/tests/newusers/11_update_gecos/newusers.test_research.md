# Research: sources/base-system/shadow/tests/newusers/11_update_gecos/newusers.test

Source group: `group-006638-c2cc5734da87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/11_update_gecos/config.txt`

**Purpose**
- Declares the precondition for this test scenario: user `foo` must already exist and have password `fooPass`.

**Important symbols / configuration**
- `foo`: target existing account whose GECOS field is expected to be updated by `newusers`.
- `fooPass`: baseline credential state; helps define expected `/etc/shadow` outcome checks.

**Dependencies**
- Consumed implicitly by the test harness/setup logic in shared test infrastructure (not shown here), rather than executed directly.

**Integration role**
- Acts as scenario metadata for case `11_update_gecos`, aligning environment setup with assertions in `newusers.test`.

**Risks**
- If setup tooling ignores or misreads this file, the test may become non-deterministic (user missing or wrong initial state).
- Plaintext password in test fixtures can normalize insecure handling patterns if copied outside test context.

**Study notes**
- Confirm where `config.txt` is parsed in `tests/common` to understand exact setup semantics (created user vs. required preexisting fixture).


## `sources/base-system/shadow/tests/newusers/11_update_gecos/newusers.test`

**Purpose**
- End-to-end shell test validating that `newusers` updates GECOS data for an existing user without unintended changes to group databases.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared environment/config backup and logging helpers.
- `save_config` / `restore_config`: snapshot and revert system account files.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on exit paths.
- `change_config`: applies test-specific fixture state before running `newusers`.
- `newusers data/newusers.list`: operation under test.
- `../../common/compare_file.pl ...`: file-level assertions for:
  - `/etc/passwd` vs `data/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`

**Dependencies**
- External command: `newusers` (from shadow suite).
- Shared scripts: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
- Fixture files in `data/` and `config/etc/`.

**Integration role**
- One numbered scenario in the shadow `newusers` regression suite, focusing specifically on update behavior for existing accounts and guarding adjacent files from drift.

**Risks**
- Test mutates real `/etc/*` account databases; relies heavily on robust isolation/restore.
- `trap ... 0` plus explicit success path requires careful ordering; missing `restore_config` in any edit can corrupt host/container state.
- Strict whole-file compares may be brittle if environment adds unrelated account entries.

**Study notes**
- Review `data/newusers.list` and expected `data/passwd`/`data/shadow` to identify exactly which GECOS fields change.
- Check whether `change_config` creates a minimal synthetic `/etc` set or edits host files in place; this determines portability and safety.

