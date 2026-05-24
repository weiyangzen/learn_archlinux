# Research: sources/base-system/shadow/tests/failures/usermod/12_usermod_change_uid_passwd_unlock_passwd_failure/usermod.test

Source group: `group-005628-2f3db0ea0afd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — `sources/base-system/shadow/tests/failures/usermod/12_usermod_change_uid_passwd_unlock_passwd_failure/config.txt`

**Purpose**
- Minimal fixture seed for test account/group state: defines group `foo` with `GID 1000`.

**Important symbols / configuration**
- `group foo, GID 1000`: declarative input likely consumed by shared test harness (`change_config`) to materialize `/etc/group`-related state.

**Dependencies**
- Indirectly depends on harness logic from common test utilities that parse `config.txt` and apply system file fixtures.

**Integration role**
- Provides deterministic starting group data for the failure-path `usermod` test in this directory.

**Risks**
- Extremely minimal config can hide assumptions (e.g., user `foo` existence) that are defined elsewhere (likely baseline fixtures/common setup).
- If parser semantics change, this line format is a coupling point.

**Study notes**
- Confirm where `change_config` reads this file and how user/group objects are synthesized.
- Check neighboring test data files (`data/*`) to understand full expected identity state.

---

### `usermod.test` — `sources/base-system/shadow/tests/failures/usermod/12_usermod_change_uid_passwd_unlock_passwd_failure/usermod.test`

**Purpose**
- Regression/failure test ensuring `usermod -u` handles lock-unlink failure on `/etc/passwd.lock` correctly and preserves account database integrity.

**Important symbols / configuration**
- `set -e`: hard-fail on command errors.
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Fault injection:
  - `LD_PRELOAD=../../../common/unlink_failure.so`
  - `FAILURE_PATH=/etc/passwd.lock`
- Assertion points:
  - stderr diff: `diff -au data/usermod.err tmp/usermod.err`
  - file invariants via `compare_file.pl` against `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.

**Dependencies**
- Runtime tools: `sh`, `diff`, `cat`, `rm`, `usermod`.
- Test infra artifacts:
  - preload library `unlink_failure.so`
  - perl comparator `compare_file.pl`
  - expected outputs under `data/`
  - writable test temp path `tmp/usermod.err`.

**Integration role**
- Part of `shadow` failure-suite coverage for `usermod` transactional/error behavior.
- Verifies both user-visible error reporting and non-corruption of auth databases after partial-operation failure.

**Risks**
- Relies on exact stderr text; message wording changes can cause brittle failures without behavior regressions.
- Manual cleanup `rm -f /etc/passwd.lock` implies lockfile residue risk if flow changes.
- Depends on LD_PRELOAD behavior and libc/linker environment; portability-sensitive.

**Study notes**
- Inspect `data/usermod.err` to confirm expected diagnostic specificity.
- Review `unlink_failure.so` implementation to verify failure timing and errno behavior.
- Check whether `usermod` should return non-zero here; script currently does not explicitly assert exit code.

