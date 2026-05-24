# Research: sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/useradd.test

Source group: `group-007721-7c891b5186aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/config.txt`

**Purpose**
- Defines the initial account/group fixture state for this test case, including intentional asymmetries between `/etc/group` and `/etc/gshadow`.

**Important Symbols / Configuration**
- Commented credentials context:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- User fixture for `foo` with mixed membership/admin relationships:
  - Member in `users` (only in `/etc/group`)
  - Member in `tty` (only in `/etc/gshadow`)
  - Member in `floppy`
  - Admin of `disk`
  - Admin + member of `fax`
  - Admin + member of `cdrom` (only in `/etc/gshadow`)

**Dependencies**
- Consumed by the shared test harness helpers (`save_config`, `change_config`, `restore_config`) sourced in `useradd.test`.
- Implies generation of `config/etc/{passwd,group,shadow,gshadow}` snapshots used for later file comparisons.

**Integration Role**
- Provides a non-trivial baseline to ensure a failing `useradd` invocation does not mutate any account/group databases, even when group/gshadow data is inconsistent or edge-like.

**Risks**
- Fixture includes deliberate cross-file inconsistency; if harness assumptions change, false failures may appear unrelated to `useradd -b`.
- Password comments are test-only but still sensitive-looking; handling in broader CI logs should remain controlled.

**Study Notes**
- This file is more about *state preservation under failure* than user creation semantics.
- The “only in …” annotations are key to understanding why full-file equality checks matter after the command fails.

---

### `sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/useradd.test`

**Purpose**
- Verifies `useradd` error handling for an invalid `-b` value (`home/nobody` without leading `/`), expecting:
  - Exit status `3`
  - Exact usage/error text match
  - No changes to passwd/group/shadow/gshadow files

**Important Symbols / Configuration**
- `set -e`: aborts on unhandled errors.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup-on-exit failure path
- Core assertion flow:
  - `useradd -b 'home/nobody' nobody 2>tmp/usage.out && exit 1 || { status=$?; }`
  - `test "$status" = "3"`
  - `diff -au data/usage.out tmp/usage.out`
  - `compare_file.pl` checks for all four account DB files

**Dependencies**
- Runtime command: `useradd`
- Test artifacts: `data/usage.out`, `tmp/usage.out`
- Utilities/scripts: `compare_file.pl`, shell builtins, `diff`, `cat`
- Shared test framework in `../../../common/`

**Integration Role**
- Negative-path regression test in Shadow’s `usertools/useradd` suite.
- Confirms contract for invalid option argument handling: specific status code + deterministic diagnostics + transactional non-modification of system account files.

**Risks**
- Exact `diff` against `data/usage.out` is brittle across locale/message/version changes.
- Assumes exit code `3` remains stable ABI for this invalid usage class.
- Uses real `/etc/*` paths under harness control; misconfigured isolation could make this dangerous outside intended test environment.

**Study Notes**
- The `&& exit 1 || { status=$?; }` pattern intentionally inverts success: command must fail.
- Strong postcondition checks (all four DB files) make this a mutation-guard test, not just an error-message test.
- Cleanup logic is careful: success path explicitly clears trap after restoration (`trap '' 0`).

