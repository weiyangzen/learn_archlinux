# Research: sources/base-system/shadow/tests/grouptools/gpasswd/47_gpasswd_-M_unknown_user/gpasswd.test

Source group: `group-005922-cef026e70e7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/47_gpasswd_-M_unknown_user/config.txt`

**Purpose**
- Defines the fixture account/group state for a negative `gpasswd -M` test where one listed member is unknown.

**Important symbols/configuration**
- Password comments document expected credentials for test users (`root`, `myuser`), likely for shared test harness context.
- Canonical fixture user is `foo` with intentionally mixed membership/admin placement across `/etc/group` and `/etc/gshadow`:
- `users`: member only in `/etc/group`
- `tty`: member only in `/etc/gshadow`
- `floppy`: normal member
- `disk`: group admin
- `fax`: admin + member
- `cdrom`: admin + member only in `/etc/gshadow`

**Dependencies**
- Consumed by harness config mutation/reset helpers (`change_config`/`save_config`/`restore_config`) to materialize `config/etc/*` files used in verification.

**Integration role**
- Provides a non-trivial baseline (including split/inconsistent group-vs-gshadow representation) so test can confirm failed `gpasswd -M` causes no side effects anywhere.

**Risks**
- Fixture complexity can obscure failure cause if other tests mutate state incorrectly.
- “Only in one file” entries are intentional but fragile if tooling auto-normalizes group/gshadow.

**Study notes**
- This fixture is designed to test atomicity/no-change guarantees under argument validation failure, not normal membership editing behavior.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/47_gpasswd_-M_unknown_user/gpasswd.test`

**Purpose**
- Verifies `gpasswd -M` fails when member list contains an unknown user (`foooo`) and leaves passwd/group/shadow/gshadow untouched.

**Important symbols/configuration**
- `set -e`: strict failure behavior.
- Sources shared harness:
- `../../../common/config.sh`
- `../../../common/log.sh`
- Logging/test lifecycle:
- `log_start ...`
- `save_config`
- `trap '... restore_config' 0` for cleanup on failure
- Main command under test:
- `gpasswd -M root,foooo,bin users 2>tmp/gpasswd.err`
- Captures expected non-zero exit and checks `status == 3` (`E_BAD_ARG`).
- Error-text oracle:
- `diff -au data/gpasswd.err tmp/gpasswd.err`
- State integrity checks:
- `compare_file.pl` against `config/etc/{passwd,group,shadow,gshadow}` vs system files.

**Dependencies**
- External binaries/scripts: `gpasswd`, `diff`, `cat`, `rm`, `test`, `compare_file.pl`.
- Test-data files: `data/gpasswd.err`, `config/etc/*`.
- Runtime write path: `tmp/gpasswd.err`.

**Integration role**
- Acts as a regression guard for argument-validation semantics:
- exact error contract (exit code + stderr)
- no partial writes to identity databases on failure.

**Risks**
- Hard-coding exit code `3` ties test to current internal error mapping.
- Full stderr diff can be brittle across message wording/localization changes.
- Requires stable fixture restore; trap correctness is critical to avoid cross-test contamination.

**Study notes**
- Useful reference for negative-path testing pattern in this suite: run-fail-capture-status-compare-stderr-verify-no-files-changed-cleanup.

