# Research: sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/gpasswd.test

Source group: `group-005980-6ce2937f7d5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/config.txt`

- **Purpose**: Defines the fixture state for a `gpasswd -A` negative test where one admin username is unknown.
- **Important configuration/state**:
  - Comments document known passwords for `root` and `myuser`.
  - User `foo` has intentionally mixed membership/admin presence across `/etc/group` and `/etc/gshadow`:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - `floppy` member
    - `disk` admin
    - `fax` admin+member
    - `cdrom` admin+member only in `/etc/gshadow`
- **Dependencies**: Consumed by test harness setup (`change_config`/`save_config`) to materialize `/etc/{passwd,group,shadow,gshadow}` before test execution.
- **Integration role**: Creates a non-trivial group/gshadow topology so the test can verify `gpasswd` error handling does not corrupt any account/group files.
- **Risks / fragility**:
  - Split definitions between `/etc/group` and `/etc/gshadow` are intentional but easy to misread as inconsistent data.
  - Password comments may become stale relative to actual fixture files.
- **Study notes**:
  - This fixture is tailored for **failure atomicity** checks: test expects no file changes after invalid `-A` input.

---

### `sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/gpasswd.test`

- **Purpose**: Verifies `gpasswd -A root,foooo,bin users` fails when `foooo` does not exist, with correct exit code and no config mutation.
- **Important symbols/logic**:
  - `set -e` with guarded failure capture:
    - `gpasswd ... && exit 1 || { status=$?; }` ensures success is treated as test failure.
  - Expected status: `3` (`E_BAD_ARG`).
  - Exact stderr validation via `diff -au data/gpasswd.err tmp/gpasswd.err`.
  - Full post-check immutability checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` using `compare_file.pl`.
  - `trap` pattern ensures restore-on-failure and logs `FAILURE`; reset on success.
- **Dependencies**:
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
  - `../../../common/compare_file.pl`
  - Fixture files under `config/` and expected stderr `data/gpasswd.err`.
- **Integration role**: Negative-path regression test in shadow `grouptools/gpasswd` suite; enforces CLI validation behavior plus transactional safety of account DB files.
- **Risks / fragility**:
  - Exact stderr diff is sensitive to wording/format changes and localization.
  - Assumes stable numeric exit mapping (`3 == E_BAD_ARG`).
  - Requires writable controlled test environment for system account files.
- **Study notes**:
  - Strongly focused on **both** semantic error reporting and side-effect prevention.
  - The invalid token is deliberately near-valid (`foooo`) to isolate “unknown user” handling in `-A` parsing.

