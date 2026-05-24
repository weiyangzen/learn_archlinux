# Research: sources/base-system/shadow/tests/failures/usermod/08_usermod_change_user_name_open_group_failure/usermod.test

Source group: `group-005612-5138018878f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/08_usermod_change_user_name_open_group_failure/config.txt`

**Purpose**
- Provides minimal initial account database fixture for this failure test: one group entry `foo` with `GID 1000`.

**Important symbols/configuration**
- `group foo, GID 1000`: defines expected baseline `/etc/group` content used by `change_config`/comparison logic.

**Dependencies**
- Consumed indirectly by the shared test harness (`common/config.sh`) that materializes `config/etc/*` test files.

**Integration role**
- Serves as static input state for `usermod.test` so the rename operation (`foo` -> `bar`) has deterministic starting group data.

**Risks**
- Very sparse fixture; may not exercise edge cases (secondary groups, duplicate names, mixed GIDs).
- If harness parsing rules change, this compact format may break silently.

**Study notes**
- Verify how `config.txt` is transformed into `config/etc/group` in `common/config.sh` to confirm exact generated line format and ordering guarantees.

---

### FILE: `sources/base-system/shadow/tests/failures/usermod/08_usermod_change_user_name_open_group_failure/usermod.test`

**Purpose**
- Validates `usermod -l bar foo` failure behavior when `/etc/group` cannot be opened for read/write.
- Ensures command exits with expected status and leaves all account files unchanged.

**Important symbols/configuration**
- `set -e`: fail-fast script behavior.
- Sourced helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- `save_config` / `restore_config` / `change_config`: snapshot, apply fixture, and rollback test environment.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on any early exit.
- Fault injection:  
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`  
  - `FAILURE_PATH=/etc/group`
- Expected exit code: `10` (`test "$status" = "10"`).
- Error output assertion: `diff -au data/usermod.err tmp/usermod.err`.
- State integrity checks: `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Runtime: `usermod`, POSIX shell utilities, `diff`, `cat`, `rm`.
- Test infra: preload library `open_RDWR_failure.so`, comparison script `compare_file.pl`, fixture files under `config/etc/*` and expected stderr `data/usermod.err`.

**Integration role**
- Part of shadow’s negative/failure test matrix for `usermod`; specifically guards regression where partial file update could occur if group file open fails during rename.

**Risks**
- Exit code `10` and exact stderr text are implementation-coupled; can cause brittle failures across versions/locales.
- Depends on dynamic loader behavior (`LD_PRELOAD`), which may be restricted in some environments.
- Uses relative paths heavily; running outside expected directory layout can break.

**Study notes**
- Check whether stderr matching is locale-sensitive; forcing `LC_ALL=C` may be needed for portability.
- Confirm semantic meaning of status `10` in shadow’s usermod error code definitions for stronger traceability.

