# Research: sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/gpasswd.test

Source group: `group-005993-b75abd430657`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/config.txt`

- **Purpose**
  - Describes the test fixture state for accounts/groups before running the `gpasswd` usage-error test.
  - Documents expected group/admin memberships for `foo`, including intentionally split membership between `/etc/group` and `/etc/gshadow`.

- **Important symbols/configuration**
  - Commented credentials:
    - root password: `rootF00barbaz`
    - myuser password: `myuserF00barbaz`
    - “no testsuite password” note.
  - Membership/admin matrix for `foo`:
    - member in `users` (only `/etc/group`)
    - member in `tty` (only `/etc/gshadow`)
    - member in `floppy`
    - admin of `disk`
    - admin+member of `fax`
    - admin+member of `cdrom` (only `/etc/gshadow`)

- **Dependencies**
  - Consumed indirectly by test harness config generation under `config/etc/*` (exact generator not shown here).
  - Relies on shadow test infrastructure understanding these declarative lines.

- **Integration role**
  - Provides a nontrivial baseline so the test can verify no account/group files are modified when `gpasswd` is invoked with invalid arguments (multiple groups).

- **Risks**
  - Split `/etc/group` vs `/etc/gshadow` membership can be confusing when debugging failures.
  - If fixture parsing rules change, these semantics may drift silently.

- **Study notes**
  - Treat this as fixture intent documentation; actual assertions in the `.test` script compare real files to `config/etc/*` snapshots.


### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/gpasswd.test`

- **Purpose**
  - Verifies `gpasswd` rejects a command with multiple group operands (`gpasswd -a root root users`), returns exit status `2`, prints expected usage text, and leaves system account files unchanged.

- **Important symbols/configuration**
  - `set -e`: fail fast on unhandled command errors.
  - Harness imports:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle/hardening:
    - `save_config`, `change_config`, `restore_config`
    - `trap '...FAILURE...; restore_config' 0` for cleanup on exit.
  - Core checks:
    - Captures stderr to `tmp/usage.out`
    - Asserts `status == 2`
    - `diff -au data/usage.out tmp/usage.out`
    - Compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*` via `compare_file.pl`.

- **Dependencies**
  - External binary: `gpasswd`.
  - Test harness utilities: logging/config shell libs and `compare_file.pl`.
  - Expected output artifact: `data/usage.out`.
  - Writable test temp path: `tmp/usage.out`.

- **Integration role**
  - Negative-CLI regression test in shadow’s `grouptools/gpasswd` suite.
  - Guards argument parsing behavior and “no side effects on failure” contract.

- **Risks**
  - Usage-text diff is brittle across localization/build-option/version changes.
  - Assumes stable exit code `2`; may vary if behavior changes upstream.
  - Touches `/etc/*` in test environment; requires strict sandbox/fixture control.

- **Study notes**
  - This test is primarily about interface contract, not group mutation logic.
  - If failures occur, separate “message drift” (`diff`) from “state mutation” (`compare_file.pl`) to triage quickly.

