# Research: sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/useradd.test

Source group: `group-007817-ef0f21016c4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/config.txt`

- **Purpose**
  - Defines the synthetic account/group state used by this test case before running `useradd`.
  - Documents intended edge conditions around group membership/admin data split across `/etc/group` vs `/etc/gshadow`.

- **Important symbols / configuration**
  - Commented credentials indicate fixture assumptions:
    - root password: `rootF00barbaz`
    - myuser password: `myuserF00barbaz`
  - User fixture lines model `foo` with mixed group/admin relationships:
    - membership only in `/etc/group` (`users`)
    - membership only in `/etc/gshadow` (`tty`)
    - normal membership (`floppy`)
    - group admin only (`disk`)
    - both admin + member (`fax`)
    - both admin + member but only in `/etc/gshadow` (`cdrom`)

- **Dependencies**
  - Consumed by common test setup (`change_config`) to generate `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` fixture files.
  - Relies on shadow test harness parsers that interpret this mini-DSL.

- **Integration role**
  - Ensures the test runs against a nontrivial baseline so accidental side effects in account/group DBs are detectable.

- **Risks**
  - Ambiguous or drifted semantics between comment syntax and parser behavior can silently invalidate fixture intent.
  - Split-definition groups (`group` vs `gshadow` only) are fragile if tooling normalizes/repairs files automatically.

- **Study notes**
  - Useful for understanding how shadow tests encode group admin/member edge cases without directly editing raw `/etc/*` files.


### FILE: `sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/useradd.test`

- **Purpose**
  - Verifies `useradd` prints usage and exits with status `2` when called with invalid combination `useradd -D nobody` (defaults mode plus username).

- **Important symbols / configuration**
  - `set -e`: fail fast on unexpected command failures.
  - Harness imports:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle helpers:
    - `save_config`, `change_config`, `restore_config`
    - `trap '... restore_config' 0` for cleanup on failure paths.
  - Assertions:
    - command must fail and capture stderr to `tmp/usage.out`
    - exit code must equal `2`
    - usage output must match golden file: `diff -au data/usage.out tmp/usage.out`
    - no system DB mutation: compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*` via `compare_file.pl`.

- **Dependencies**
  - External binaries/scripts: `useradd`, `diff`, `cat`, `test`, `rm`, `compare_file.pl`.
  - Golden output file `data/usage.out`.
  - Test harness shell functions from common scripts.

- **Integration role**
  - Acts as a regression guard for CLI argument validation behavior and side-effect safety in `useradd`.
  - Part of usertools/useradd negative-usage coverage.

- **Risks**
  - Usage text comparisons are brittle across localization or minor wording changes; this may create false failures.
  - Exit code expectation (`2`) is contract-sensitive; upstream behavior changes will break test.
  - Requires controlled environment with writable test-managed `/etc/*` state (handled by harness, but still environment-sensitive).

- **Study notes**
  - Good reference pattern for shadow tests that validate both error UX (stderr + status) and immutability of account databases on invalid input.

