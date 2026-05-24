# Research: sources/base-system/shadow/tests/usertools/usermod/30_usermod_usage-a_without-G/usermod.test

Source group: `group-008130-349273b2f316`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/30_usermod_usage-a_without-G/config.txt`

- **Purpose**: Defines the initial account/group fixture for a negative `usermod` test (`-a` used without `-G`), including intentional inconsistencies across `group`/`gshadow`.
- **Important symbols/configuration**:
  - Commented credential hints for `root` and `myuser`.
  - User `foo` described with mixed memberships/admin roles:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - `floppy` normal group membership
    - `disk` admin
    - `fax` admin + member
    - `cdrom` admin + member only in `/etc/gshadow`
- **Dependencies**: Consumed indirectly by the test harness (`save_config`/`change_config`) that materializes `config/etc/*` fixtures.
- **Integration role**: Provides a non-trivial, possibly divergent group database state to verify that invalid CLI usage does **not** mutate any account files.
- **Risks**:
  - Fixture asymmetry (`/etc/group` vs `/etc/gshadow`) could hide bugs if tooling normalizes these files unexpectedly.
  - Password comments are documentation only; real hashed data is elsewhere, so drift between comments and actual fixtures is possible.
- **Study notes**:
  - This fixture emphasizes regression safety under malformed invocation, not functional membership updates.
  - Useful as a reference for tests that must ensure zero side effects despite complex group state.

## `sources/base-system/shadow/tests/usertools/usermod/30_usermod_usage-a_without-G/usermod.test`

- **Purpose**: Verifies `usermod` rejects `-a` when `-G` is missing, returning usage output and exit status `2`, with no system file modifications.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - Harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Logging: `log_start`, `log_status`.
  - State control: `save_config`, `change_config`, `restore_config`, trap-on-exit for failure rollback.
  - Core assertion:
    - Run: `usermod -a foo 2>tmp/usage.out`
    - Expect non-zero and capture `status`
    - Check `status == 2`
    - Compare stderr to golden file: `diff -au data/usage.out tmp/usage.out`
  - Post-condition checks: byte/semantic compare for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `compare_file.pl`.
- **Dependencies**:
  - Shell environment and `usermod` binary.
  - Test harness utilities/scripts in `tests/common`.
  - Golden expected output at `data/usage.out`.
  - Writable `tmp/` path.
- **Integration role**:
  - Negative CLI contract test in the `shadow` usertools suite.
  - Guards both UX contract (usage text + exit code) and data integrity contract (no mutation on invalid invocation).
- **Risks**:
  - Usage text assertions are brittle across localization/version changes.
  - Hardcoded exit status `2` assumes stable error-code semantics.
  - Requires controlled test environment; accidental host file interaction would be high impact without proper isolation.
- **Study notes**:
  - Pattern is reusable for invalid-option tests: invoke, capture stderr, assert status, assert no config drift.
  - The trap strategy ensures rollback even on intermediate failure, reducing fixture contamination across tests.

