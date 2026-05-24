# Research: sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/useradd.test

Source group: `group-007793-5c1811f355a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/config.txt)

**Purpose**
- Documents the intended account/group fixture state used by this test case before/after execution checks.

**Important symbols/configuration**
- Credentials noted in comments:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- User fixture for `foo` with mixed membership/admin states across group databases:
  - in `users` only via `/etc/group`
  - in `tty` only via `/etc/gshadow`
  - member of `floppy`
  - admin of `disk`
  - admin+member of `fax`
  - admin+member of `cdrom` only via `/etc/gshadow`

**Dependencies**
- Consumed indirectly by the test harness/config generation flow (`save_config` / `change_config` / `restore_config` in shared scripts), not directly parsed in this file itself.

**Integration role**
- Defines edge-case group consistency conditions across `group` vs `gshadow`, ensuring later file-compare assertions can detect unintended mutations.

**Risks**
- Intentional asymmetry between `/etc/group` and `/etc/gshadow` can be misread as corruption if the fixture semantics are not understood.
- Password comments are sensitive-style data (even if test-only), so accidental reuse outside isolated test environments is risky.

**Study notes**
- This fixture is designed to stress account/group file integrity checks, not to test normal consistent group database layout.


## `useradd.test` (sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/useradd.test)

**Purpose**
- Verifies `useradd` error handling for an invalid shell argument (`-s 'home/nobody'`) and ensures no account database files are modified.

**Important symbols/configuration**
- `set -e`: fail fast on unexpected command failures.
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion path:
  - Run: `useradd -s 'home/nobody' nobody`
  - Capture exit status from failure branch.
  - Expect `status == 3`.
  - Diff stderr against golden file: `diff -au data/usage.out tmp/usage.out`.
- Integrity checks after failure:
  - compare `passwd`, `group`, `shadow`, `gshadow` against baseline copies with `compare_file.pl`.

**Dependencies**
- Relies on:
  - local expected output file: `data/usage.out`
  - temp path: `tmp/usage.out`
  - shared perl comparator: `../../../common/compare_file.pl`
  - test harness shell functions from `common/*.sh`
  - system tools: `useradd`, `diff`, `cat`, `rm`.

**Integration role**
- Negative test in the `usertools/useradd` suite, guarding CLI validation contract (specific return code + usage text) and enforcing non-destructive behavior on invalid invocation.

**Risks**
- Exit code expectation (`3`) is tightly coupled to current `useradd` implementation; upstream changes may cause brittle failures.
- Usage text diff is locale/output-format sensitive; environmental differences can break test without functional regression.
- Uses global system files under controlled harness mutation; test isolation must be correct to avoid host contamination.

**Study notes**
- Good example of dual validation: behavior-level (`status`, stderr) plus state-level (no filesystem/account DB changes).
- The invalid value lacks a leading `/`, likely treated as malformed shell path and routed to usage/error handling path.

