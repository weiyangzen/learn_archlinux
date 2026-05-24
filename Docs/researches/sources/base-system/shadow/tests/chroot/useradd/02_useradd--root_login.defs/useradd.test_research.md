# Research: sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/useradd.test

Source group: `group-004749-32e258c27377`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config.txt`

**Purpose**
- Human-readable fixture notes for this test case’s account/group setup and passwords.
- Documents expected preconditions and nuanced group membership/admin states for `foo`.

**Important symbols / configuration**
- Password comments:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Account/group state notes for `foo`, including intentionally split state across files:
  - group membership only in `/etc/group` vs only in `/etc/gshadow`
  - admin-only vs admin+member distinctions (e.g., `disk`, `fax`, `cdrom`)

**Dependencies**
- Indirect dependency on test fixture generation/validation logic that must align with these notes.
- No executable logic in this file itself.

**Integration role**
- Acts as spec-like context for expected passwd/group/shadow/gshadow data used by the test directory.
- Helps explain why resulting fixture files contain asymmetric entries.

**Risks**
- Drift risk: comments can become stale if fixture files under `config/` or `data/` change.
- Ambiguity risk: format is free-text, so tooling likely does not enforce consistency.

**Study notes**
- Treat this as intent documentation, not source of truth for assertions (assertions are in compared files).
- Useful when debugging mismatches in `/etc/group` vs `/etc/gshadow` expectations.

---

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/useradd.test`

**Purpose**
- End-to-end regression test verifying `useradd --root <chroot>` creates user `foo` in chroot without mutating host auth databases.

**Important symbols / configuration**
- `set -e`: fail fast on command error.
- Shared helpers:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle functions: `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`.
- Failure trap:
  - `trap 'log_status ... "FAILURE"; clean_chroot; restore_config' 0`
- Core action:
  - `useradd --root $PWD/tmp/root foo`
- Assertions via `../../../common/compare_file.pl`:
  - host files `/etc/{passwd,group,shadow,gshadow}` must match `config/etc/*`
  - chroot files `tmp/root/etc/*` must match `data/*`
- Cleanup of lock/backup artifacts:
  - `.pwd.lock`, `passwd-`, `group-`, `shadow-`, `gshadow-`

**Dependencies**
- External binaries/scripts: `useradd`, `compare_file.pl`, POSIX shell.
- Common test framework in `tests/common/*`.
- Expected fixture files under local `config/` and `data/`.

**Integration role**
- Validates chroot-mode behavior in shadow’s `useradd` test matrix (`login.defs` scenario).
- Guards two invariants simultaneously:
  - correct user creation inside target root
  - no unintended host-side file changes

**Risks**
- Host-coupling risk: compares real `/etc/*`; requires controlled harness from `change_config` to avoid false positives.
- Cleanup fragility: trap on `EXIT` (`0`) is overridden at end; premature exits rely on trap path correctness.
- Path/quoting robustness: `$PWD/tmp/root` is unquoted (usually safe in CI paths, but brittle with spaces).

**Study notes**
- This test is strong for integration correctness because it checks both destination and source-side integrity.
- The explicit removal of `*-` backups implies `useradd` may create transactional backup files; test normalizes these before teardown.

