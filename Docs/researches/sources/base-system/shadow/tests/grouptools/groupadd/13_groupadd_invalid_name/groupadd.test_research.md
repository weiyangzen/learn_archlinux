# Research: sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/groupadd.test

Source group: `group-006058-437c00199395`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/config.txt`

**Purpose**
- Defines the baseline account/group state used by the `groupadd` invalid-name test fixture.

**Important symbols / configuration**
- Password comments:
  - “no testsuite password”
  - root/myuser plaintext hints (`rootF00barbaz`, `myuserF00barbaz`) for fixture reproducibility.
- User/group fixture lines for `foo` encode mixed consistency cases:
  - Membership only in `/etc/group` (`users`)
  - Membership only in `/etc/gshadow` (`tty`)
  - Normal membership (`floppy`)
  - Group admin-only (`disk`)
  - Admin+member (`fax`)
  - Admin+member only in `/etc/gshadow` (`cdrom`)

**Dependencies**
- Consumed by shared test harness tooling (`save_config`, `change_config`, `restore_config`) that materializes `config/etc/*` expected files.

**Integration role**
- Provides deterministic pre-test identity DB state so `groupadd` failure-path testing can verify no unintended file mutation across `passwd/group/shadow/gshadow`.

**Risks**
- Intentional cross-file inconsistencies (group vs gshadow-only entries) can confuse future maintainers if not recognized as fixture stress cases.
- Plaintext password hints are fine for test data but could be misread as real credentials outside isolated test context.

**Study notes**
- Treat this as a scenario descriptor, not executable config.
- The key research signal is fixture complexity: it protects against regressions where failure handling might partially write one auth file but not others.

---

### `sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/groupadd.test`

**Purpose**
- Verifies `groupadd` rejects an invalid group name (`foo:bar`), returns the expected exit code, emits expected error text, and leaves account database files unchanged.

**Important symbols / configuration**
- `set -e`: fail fast for unexpected command errors.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on any exit path.
- Assertions:
  - `groupadd foo:bar` must fail; captured `status` must equal `"3"`.
  - `diff -au data/groupadd.err tmp/groupadd.err` checks diagnostic text.
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture copies.

**Dependencies**
- Runtime tools: `groupadd`, `diff`, shell utilities, Perl script `compare_file.pl`.
- Test data path expectations: `config/etc/*`, `data/groupadd.err`, writable `tmp/`.

**Integration role**
- One case in `shadow` grouptools regression suite validating name validation + transactional safety (no side effects on failure).

**Risks**
- Exit code `3` is a contract assumption; distro patches/localized builds could diverge.
- Error-message diff is brittle to wording/localization changes.
- Relies on controlled environment where `/etc/*` is redirected/sandboxed by harness; unsafe if harness isolation breaks.

**Study notes**
- Core invariant under test is dual:
  1. semantic failure correctness (invalid name rejected),
  2. state integrity (all auth files unchanged).
- This is a strong negative-path test for partial-write regressions.

