# Research: sources/base-system/shadow/tests/grouptools/groupmod/32_groupmod_-o_without_-g/groupmod.test

Source group: `group-006277-72e2f5a2e00c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — scenario fixture for `groupmod -o` without `-g`

- Purpose: Defines the account/group state used by this test case so `groupmod` behavior can be validated against a non-trivial `/etc/group` + `/etc/gshadow` layout.
- Important symbols/config:
  - Commented credentials indicate test environment defaults (root/myuser passwords), likely consumed by shared harness conventions.
  - User `foo` is intentionally represented in mixed ways:
    - membership only in `/etc/group` (`users`)
    - membership only in `/etc/gshadow` (`tty`)
    - normal membership (`floppy`)
    - admin-only (`disk`)
    - admin+member (`fax`)
    - admin+member only in `/etc/gshadow` (`cdrom`)
- Dependencies: Used indirectly by shared setup helpers (`change_config`, `save_config`, etc.) in the shell test; expects fixture materialized under `config/etc/*`.
- Integration role: Creates edge-case coverage for group/gshadow consistency so a failed command can be checked for “no mutation” across all account DB files.
- Risks:
  - Split definitions between `/etc/group` and `/etc/gshadow` can hide parser/merge bugs.
  - If fixture assumptions differ from shadow tool behavior across versions, this test may fail for environment reasons rather than target logic.
- Study notes: This fixture is designed for integrity regression checks, not for success-path `groupmod` semantics; its value is in detecting unintended writes when argument validation fails.

### `groupmod.test` — negative test for option validation (`-o` requires `-g`)

- Purpose: Verifies `groupmod -o -n bar foo` fails when `-o` is provided without `-g`, with expected exit status and error output, and with no file changes.
- Important symbols/configuration:
  - `set -e`: fail-fast script behavior.
  - `trap '... restore_config' 0`: ensures cleanup and logs failure unless explicitly cleared.
  - `log_start` / `log_status`: standardized test logging from shared harness.
  - Captured stderr: `tmp/groupmod.err`, compared via `diff -au` to golden file `data/groupmod.err`.
  - Expected status: `2` (argument/usage-style failure).
  - File invariance checks via `../../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Dependencies:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Shared functions: `save_config`, `change_config`, `restore_config`.
  - External commands/tools: `groupmod`, `diff`, `cat`, Perl comparator script.
  - Fixture tree: `config/etc/*`, `data/groupmod.err`, writable `tmp/`.
- Integration role: Part of shadow’s grouptools regression suite; guards CLI contract and safety property (“invalid invocation must not alter account databases”).
- Risks:
  - Hardcoded exit code (`2`) may be platform/version-sensitive.
  - Exact stderr diff can be brittle under localization or wording changes.
  - Test assumes deterministic environment paths and write permissions for temp/config restoration.
- Study notes:
  - Good example of negative testing pattern: validate exit code, message, and state immutability.
  - Trap strategy is central: failure path is auto-cleaned; success path clears trap to avoid false failure logging.

