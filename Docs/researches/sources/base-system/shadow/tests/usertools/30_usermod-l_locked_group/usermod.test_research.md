# Research: sources/base-system/shadow/tests/usertools/30_usermod-l_locked_group/usermod.test

Source group: `group-007426-30dfafd87f16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/30_usermod-l_locked_group/config.txt`

**Purpose**
Defines the test precondition: user `foo` must already exist before the scenario runs.

**Important symbols/configuration**
- `user foo exists.`: declarative fixture input for the test harness.

**Dependencies**
- Depends on the surrounding shadow test framework that parses this config and provisions/verifies fixture state.

**Integration role**
- Provides baseline identity state so `usermod -l foo2 foo` is meaningful and deterministic.

**Risks**
- If fixture parsing/setup fails, the test can produce misleading failures (e.g., “user not found” instead of lock-handling behavior).

**Study notes**
- Confirm in harness docs how this line is interpreted (creation vs assertion-only) to understand setup guarantees.

---

## FILE: `sources/base-system/shadow/tests/usertools/30_usermod-l_locked_group/usermod.test`

**Purpose**
Validates that `usermod -l` fails when `/etc/group` is locked, and that no account database files are modified.

**Important symbols/configuration**
- `set -e`: fail-fast behavior.
- `trap '... restore_config; rm -f /etc/group.lock' 0`: cleanup and failure logging on exit.
- `. ../../common/config.sh`, `. ../../common/log.sh`: shared test utilities.
- `save_config` / `change_config` / `restore_config`: snapshot, apply fixture, and restore system files.
- Lock simulation: `touch /etc/group.lock`.
- Command under test: `usermod -l foo2 foo`.
- Expected exit status: `10` (`test "$status" = "10"`).
- Expected stderr check: `diff -au data/usermod.err tmp/usermod.err`.
- Integrity checks: compare `/etc/{passwd,group,shadow,gshadow}` against fixture copies via `../../common/compare_file.pl`.

**Dependencies**
- Runtime tools: `sh`, `usermod`, `touch`, `diff`, `cat`, Perl (`compare_file.pl`).
- Test assets: `data/usermod.err`, `config/etc/*`, writable `tmp/`.
- Requires privilege to manipulate `/etc/*` and lock file paths.

**Integration role**
- Negative-path regression test in shadow’s usertools suite, specifically enforcing lock-handling semantics and transactional safety (no partial writes).

**Risks**
- Operates on real `/etc/*`; safety relies on `save_config/restore_config` correctness.
- Stale `/etc/group.lock` from external processes could interfere; script removes it locally but cannot fully prevent race with concurrent system activity.
- Exit-code assertion is strict (`10`); upstream code changes to status mapping can break test even if behavior remains logically correct.

**Study notes**
- Verify how error code `10` is defined in shadow sources/tests to tie behavior to documented contract.
- Review `common/config.sh` to understand isolation model (chroot/container vs host mutation).
- Compare `data/usermod.err` wording sensitivity; exact diff makes this brittle to message text changes.

