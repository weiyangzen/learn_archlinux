# Research: sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/useradd.test

Source group: `group-007945-067525b19e26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config.txt`

- **Purpose**: Human-readable fixture notes describing the expected account/group baseline used by this `useradd` test case family.
- **Important symbols / configuration**:
  - Declares test credential assumptions (`root`, `myuser`) and that there is no testsuite password.
  - Describes `foo` group/admin membership spread across `/etc/group` and `/etc/gshadow`, including intentionally asymmetric entries (“only in …”).
- **Dependencies**:
  - Consumed indirectly by test harness/setup logic (`change_config`/fixture generation), not executed itself.
  - Tied to expected output snapshots under `data/` used by file comparison checks.
- **Integration role**:
  - Documents the pre/post state expectations that make `useradd -s ...` deterministic when checking passwd/group/shadow/gshadow files.
- **Risks**:
  - Comment-only config can drift from actual generated fixture data with no automatic enforcement.
  - Asymmetric group vs gshadow membership is subtle; easy to misread and break when updating tests.
- **Study notes**:
  - Treat this as fixture intent metadata; confirm real assertions from `data/*` and `compare_file.pl` outputs.
  - The “only in /etc/group|/etc/gshadow” lines likely target edge behavior around split group databases.

## `sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/useradd.test`

- **Purpose**: Verifies `useradd -s` can set a user shell value and that all account DB files match expected fixtures.
- **Important symbols / configuration**:
  - `set -e`: fail-fast on command errors.
  - `log_start` / `log_status`: standardized test logging.
  - `save_config`, `change_config`, `restore_config`: sandbox/fixture lifecycle hooks.
  - `trap '...FAILURE...restore_config' 0`: ensures cleanup on any exit path until cleared.
  - Core operation: `useradd -s "*/bin/dash" foo`.
  - Assertions: `compare_file.pl` against `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.
- **Dependencies**:
  - Shell includes: `../../../common/config.sh`, `../../../common/log.sh`.
  - Perl comparator: `../../../common/compare_file.pl`.
  - System tools/files: `useradd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Integration role**:
  - Part of Shadow’s usertools regression suite; this case specifically exercises shell-setting behavior while ensuring no unintended side effects in related account databases.
- **Risks**:
  - Uses real `/etc/*` paths, so correctness relies on harness isolation/chroot/container behavior.
  - Literal shell string `*/bin/dash` is unusual; if validation rules change, this test may fail for policy reasons rather than parser behavior.
  - `trap ... 0` cleanup pattern is robust, but accidental early trap clearing would leave modified config behind.
- **Study notes**:
  - Inspect expected `data/passwd` to confirm whether wildcard shell text is stored verbatim or transformed.
  - Compare with nearby `useradd` option tests to understand whether this case targets permissive shell parsing vs default-shell override semantics.

