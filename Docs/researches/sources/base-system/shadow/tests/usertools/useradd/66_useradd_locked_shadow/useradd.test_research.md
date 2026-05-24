# Research: sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/useradd.test

Source group: `group-007957-0b3db45dedfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/config.txt`

### Purpose
- Empty in the provided snapshot; likely a placeholder for test-specific config overrides.

### Important symbols/configuration
- No content, variables, or directives present.

### Dependencies
- None directly observable from this file.

### Integration role
- Exists alongside `useradd.test` in a numbered test case directory; likely part of a standard test fixture layout where `config.txt` may be optional.

### Risks
- If the harness expects required entries in `config.txt`, emptiness could hide implicit defaults and make behavior less explicit.

### Study notes
- Verify in the shared test framework whether empty `config.txt` is intentional and how defaults are resolved.

---

## `sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/useradd.test`

### Purpose
- Validates that `useradd` fails when `/etc/shadow` is locked (`/etc/shadow.lock` exists), and that no account database files are modified.

### Important symbols/configuration
- `set -e`: abort on unhandled command failure.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging:
  - `log_start "$0" ...`
  - `log_status "$0" "SUCCESS"|"FAILURE"`
- Environment control:
  - `save_config` / `change_config` / `restore_config`
- Cleanup trap:
  - `trap '... restore_config; rm -f /etc/shadow.lock' 0`
- Core check:
  - Creates `/etc/shadow.lock`, runs `useradd foo`, expects failure, captures `status`, asserts `status == 1`.
- Output validation:
  - `diff -au data/useradd.err tmp/useradd.err` checks stderr text.
- State integrity checks:
  - `compare_file.pl` compares expected vs live `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- Shell utilities: `touch`, `rm`, `diff`, `cat`, `test`.
- Shadow tooling: `useradd`.
- Project test helpers/scripts:
  - `config.sh`, `log.sh`, `compare_file.pl`
  - Fixture files under `config/etc/*` and `data/useradd.err`.

### Integration role
- Numbered test case `66_*` in `usertools/useradd` suite; acts as a regression/safety test for lock-handling and atomicity around account DB updates.

### Risks
- Uses real `/etc/*` paths and `/etc/shadow.lock`; requires controlled test environment (container/chroot/rooted harness). Unsafe on host systems.
- Asserts exact status `1` and exact stderr via diff; can be brittle across localized messages or behavior changes.
- Trap initially marks failure unless explicitly cleared at end; premature exits are treated as failures (intentional, but important for debugging).

### Study notes
- Confirm expected stderr fixture in `data/useradd.err` to understand exact user-facing error contract.
- Cross-check `change_config` behavior to see whether `/etc` is redirected/mocked or truly system paths.
- Compare with nearby `useradd` tests to map shared conventions for exit codes and file-immutability guarantees.

