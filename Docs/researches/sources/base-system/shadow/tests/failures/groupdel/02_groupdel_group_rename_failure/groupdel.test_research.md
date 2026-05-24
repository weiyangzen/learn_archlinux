# Research: sources/base-system/shadow/tests/failures/groupdel/02_groupdel_group_rename_failure/groupdel.test

Source group: `group-005276-9c31dfea97a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/groupdel/02_groupdel_group_rename_failure/config.txt`

**Purpose**
Defines initial fixture state for the test: one group entry (`foo`, GID `1000`) that will be targeted by `groupdel`.

**Important symbols/configuration**
- `group foo, GID 1000`: minimal precondition so deletion logic has a concrete group to remove.

**Dependencies**
- Consumed by the surrounding test harness via `save_config` / `change_config` (from shared test scripts), not directly executable.

**Integration role**
- Acts as the baseline `/etc/group` content snapshot for this failure-path scenario.

**Risks**
- Very sparse fixture; if harness assumptions change (additional required users/groups), this fixture may become insufficient.

**Study notes**
- This file is declarative test data, not logic. Its meaning depends on parser behavior in shared harness scripts.

---

## FILE: `sources/base-system/shadow/tests/failures/groupdel/02_groupdel_group_rename_failure/groupdel.test`

**Purpose**
Validates `groupdel` behavior when saving the updated group file fails during rename: command must fail, return expected status, emit expected error, and leave account files unchanged.

**Important symbols/configuration**
- `set -e`: aborts on unexpected command failures.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports fixture/log helpers.
- `save_config`, `change_config`, `restore_config`: manage temporary test-system file state.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: fail-safe cleanup/report on exit.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/group`
  - Forces rename failure specifically when writing `/etc/group`.
- Expected result checks:
  - Captures nonzero exit from `groupdel foo`; expects `status == 10`.
  - `diff -au data/groupdel.err tmp/groupdel.err`: verifies exact stderr text.
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` remain unchanged.

**Dependencies**
- System binary: `groupdel`.
- Shared test assets: `rename_failure.so`, `compare_file.pl`, common shell helpers.
- Expected stderr golden file: `data/groupdel.err`.
- Writable test temp path: `tmp/groupdel.err`.

**Integration role**
- Part of Shadow’s failure-injection suite for safe update semantics.
- Ensures transactional behavior: on write/rename failure, no partial account database mutation.

**Risks**
- Exit code `10` is hard-coded; behavior changes upstream can break test.
- Exact stderr diff is brittle to message wording, formatting, or localization.
- `LD_PRELOAD`-based fault injection can be environment-sensitive.
- Requires strict isolation from real system account files; unsafe if harness isolation fails.

**Study notes**
- The core invariant being tested is rollback/no-change under persistence failure.
- The script intentionally treats `groupdel` success as test failure (`&& exit 1`), then inspects the captured failure path.

