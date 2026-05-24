# Research: sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/useradd.test

Source group: `group-005490-93b510e7a08c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/config.txt`

**Purpose**
- Seeds test state with a pre-existing group: `foo` with `GID 1000`.

**Important symbols/configuration**
- `group foo, GID 1000`: likely consumed by shared test setup (`change_config`) to populate `/etc/group`-related fixtures.

**Dependencies**
- Indirectly depends on the test harness parser/loader used by Shadow’s common test scripts.

**Integration role**
- Establishes deterministic baseline so `useradd foo` behavior under forced `/etc/gshadow` rename failure can be validated consistently.

**Risks**
- If parser format changes, this minimal line may silently stop applying.
- Reusing common names like `foo` can conflict if isolation is broken in broader test runs.

**Study notes**
- Confirm how `config.txt` syntax maps to generated `config/etc/*` files in common harness logic.

---

### FILE: `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/useradd.test`

**Purpose**
- Verifies `useradd` error handling and rollback when writing `/etc/gshadow` fails during rename.
- Ensures command exits with expected status and leaves account databases in expected state.

**Important symbols/configuration**
- `set -e`: fail fast except for explicitly handled failing command.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/gshadow`
- Expected exit code: `10`.
- Output validation: `diff -au data/useradd.err tmp/useradd.err`.
- State validation:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shared shell helpers (`config.sh`, `log.sh`).
- Preload library `rename_failure.so` to force syscall-level failure.
- Perl comparator `compare_file.pl`.
- Fixture files under `data/` and `config/etc/`.
- System tool `useradd`.

**Integration role**
- Part of failure-path regression coverage for Shadow `useradd`.
- Confirms transactional safety/consistency of account files when one target file update fails.

**Risks**
- Exit-code assertion (`10`) is implementation-specific and may change across versions.
- Error text diff is brittle to wording/localization changes.
- Relies on `LD_PRELOAD`; may not work in restricted or non-glibc-like environments.
- `set -e` + compound command logic is subtle; small edits can alter control flow.

**Study notes**
- Check `rename_failure.so` implementation to understand exactly which rename call is intercepted.
- Compare with sibling failure tests for `/etc/passwd`, `/etc/group`, `/etc/shadow` to map consistency guarantees.
- Review whether expected post-failure state implies full rollback or partial commit rules for `useradd`.

