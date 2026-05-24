# Research: sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/usermod.test

Source group: `group-008074-f8497016c780`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/config.txt`

- **Purpose**
  - Defines the fixture scenario for a `usermod -e` test where `/etc/shadow` is missing.
  - Documents intended account/group topology for test user `foo`.

- **Important symbols / configuration**
  - Commented password hints for `root` and `myuser` (likely informational for fixture setup/debugging).
  - Group-membership matrix for `foo`, including intentionally split state across `/etc/group` vs `/etc/gshadow`:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - `floppy` member
    - `disk` admin
    - `fax` admin+member
    - `cdrom` admin+member only in `/etc/gshadow`

- **Dependencies**
  - Consumed indirectly by test harness setup (`change_config`/fixture population) from shared test infrastructure.
  - Assumes shadow-utils test environment can materialize these declared identities/groups.

- **Integration role**
  - Serves as a declarative fixture description for consistency checks after running `usermod` failure path.
  - Supports regression coverage around mixed/inconsistent group and gshadow state.

- **Risks**
  - If harness parsing semantics change, comments or phrasing here could desync from actual generated fixture.
  - Split `/etc/group` vs `/etc/gshadow` states are brittle and can break if tools normalize them automatically.

- **Study notes**
  - This file is metadata-like; behavior is defined by harness scripts, not by shell logic here.
  - Useful to read alongside `config/etc/{passwd,group,gshadow}` expected snapshots for exact concrete state.

---

### `sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/usermod.test`

- **Purpose**
  - Verifies `usermod -e` fails with usage/error output when `/etc/shadow` does not exist.
  - Confirms no unintended mutation to account/group databases in this failure mode.

- **Important symbols / configuration**
  - `set -e`: fail-fast shell behavior.
  - Harness imports:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle controls:
    - `save_config`, `change_config`, `restore_config`
    - `trap '... restore_config' 0` for cleanup on exit/failure.
  - Core assertion path:
    - Remove `/etc/shadow`
    - Run `usermod -e 10 foo` capturing stderr to `tmp/usage.out`
    - Expect nonzero exit and specifically `status=2`
    - `diff -au data/usage.out tmp/usage.out` for exact message match.
  - Postconditions:
    - `passwd`, `group`, `gshadow` unchanged (`compare_file.pl`)
    - `/etc/shadow` remains absent.

- **Dependencies**
  - External binaries/scripts: `usermod`, `diff`, `cat`, `rm`, `test`, `compare_file.pl`.
  - Test data files: `data/usage.out`, `config/etc/passwd`, `config/etc/group`, `config/etc/gshadow`.
  - Writable temp path `tmp/usage.out`.

- **Integration role**
  - Negative/usage regression test in shadow-utils `usermod` suite.
  - Guards CLI contract: missing required backend file should emit expected usage/error and return code `2`.

- **Risks**
  - Exact output diff is fragile across localization, formatting, or wording changes in `usermod`.
  - Exit-code assertion (`2`) is strict; upstream behavior changes could fail test despite acceptable UX.
  - Runs destructive fixture operation (`rm -f /etc/shadow`), so correctness relies heavily on harness isolation/restore.

- **Study notes**
  - This test checks both **diagnostic correctness** (stderr text) and **state immutability** (no file changes).
  - The `&& exit 1 || { status=$?; }` pattern intentionally captures expected failure without tripping `set -e`.

