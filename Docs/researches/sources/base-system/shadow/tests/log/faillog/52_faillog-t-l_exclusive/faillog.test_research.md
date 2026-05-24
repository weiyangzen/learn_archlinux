# Research: sources/base-system/shadow/tests/log/faillog/52_faillog-t-l_exclusive/faillog.test

Source group: `group-006495-1af53a1601fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/52_faillog-t-l_exclusive/config.txt`

**Purpose**
- Test fixture metadata for this faillog test case; documents account/group layout expected in the test environment.

**Important symbols/configuration**
- Commented password notes:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- User/group state statements for `foo`, including intentionally split definitions:
  - group entry only in `/etc/group` (`users`)
  - group admin/member entries only in `/etc/gshadow` (`tty`, `cdrom`)
  - normal/member/admin combinations (`floppy`, `disk`, `fax`)

**Dependencies**
- Consumed indirectly by shared test harness (`change_config`/restore flow in common scripts), not parsed directly by `faillog.test`.

**Integration role**
- Provides deterministic account/group baseline across log-related tests so command behavior is validated against known NSS/group files.

**Risks**
- Fixture drift vs real parser expectations in common scripts can cause unrelated failures.
- “only in /etc/group” / “only in /etc/gshadow” edge cases may be sensitive to distro/tooling differences.

**Study notes**
- This file is declarative test setup context, not executable logic.
- Useful for understanding why test harness manipulates account databases before each case.

---

## FILE: `sources/base-system/shadow/tests/log/faillog/52_faillog-t-l_exclusive/faillog.test`

**Purpose**
- Verifies `faillog` rejects simultaneous `-t` and `-l` options and returns the expected error semantics.

**Important symbols/configuration**
- `set -e`: fail fast on unexpected command errors.
- Shared harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - exit trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion flow:
  - Run invalid command: `faillog -t 10 -l 10 2>tmp/usage.out`
  - Expect non-zero; capture status in `status`
  - Require exact status `2`
  - Require stderr exact match: `diff -au data/usage.out tmp/usage.out`

**Dependencies**
- External binary: `faillog`.
- Harness functions from `common/config.sh` and `common/log.sh`.
- Golden output file: `data/usage.out`.
- Writable temp path: `tmp/usage.out`.

**Integration role**
- Negative CLI-compatibility test in Shadow’s log/faillog suite, guarding contract for invalid option combinations (exit code + usage text).

**Risks**
- Brittle against upstream wording/format changes in usage output (exact diff).
- Exit code expectation (`2`) may vary if implementation behavior changes.
- Locale/environment differences could alter stderr unless test environment enforces deterministic locale.

**Study notes**
- Pattern `cmd && exit 1 || { status=$?; }` is used to assert failure while preserving exit code under `set -e`.
- Explicit final success path clears trap (`trap '' 0`) after `restore_config`, preventing false failure logging.

