# Research: sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/usermod.test

Source group: `group-007126-be22211fece4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config.txt`

### Purpose
Defines a synthetic account/group state for test fixture setup, used by this case to ensure `usermod -V` failure handling does not mutate identity databases.

### Important Symbols / Configuration
- User: `foo`
- Group relationships intentionally mixed across backends:
  - Member in `users` only via `/etc/group`
  - Member in `tty` only via `/etc/gshadow`
  - Member in `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only via `/etc/gshadow`
- This asymmetry is deliberate: it stresses consistency handling across `group` and `gshadow`.

### Dependencies
- Consumed indirectly by test harness helpers (`change_config`, `save_config`, `restore_config`) from `../../common/config.sh`.
- Compared later via fixture snapshots under `config/etc/*`.

### Integration Role
Acts as baseline state for negative parsing test: after invalid `usermod -V` input, all account/group files must remain byte-equivalent to fixture copies.

### Risks
- Backend asymmetry may hide regressions if helpers normalize files before assertion.
- Fixture drift (if `config/etc/*` changes without updating this description) can reduce test intent clarity.

### Study Notes
- Useful as a model for constructing cross-file membership/admin edge cases in shadow suite.
- Pay attention to “only in /etc/group” vs “only in /etc/gshadow”; those are the core stress points.

---

## FILE: `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/usermod.test`

### Purpose
Verifies `usermod` rejects an invalid subordinate ID range passed to `-V` when given as a single value (`110000`) instead of range syntax, and exits with expected error semantics without side effects.

### Important Symbols / Configuration
- `set -e`: fail fast for unexpected command failures.
- Harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle controls:
  - `save_config` before mutation
  - `trap '... restore_config' 0` for cleanup-on-exit
  - `change_config` to load fixture environment
- Core assertion:
  - `usermod -V 110000 foo` must fail
  - Captured `status` must equal `3`
  - STDERR must match golden file `data/usermod.err` via `diff -au`
- State integrity checks:
  - `compare_file.pl` validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` unchanged.

### Dependencies
- Runtime binary: `usermod` (shadow tools).
- Test utilities/scripts:
  - `compare_file.pl`
  - logging/config shell helpers.
- Expected output fixture: `data/usermod.err`.
- Writable temp path: `tmp/usermod.err`.

### Integration Role
This is a negative parser/validation test in the subids suite:
- Confirms strict range parsing for `-V`.
- Locks down exit code contract (`3`) for parse failure.
- Guards against accidental file writes on invalid CLI input.

### Risks
- Exit-code coupling: if upstream intentionally changes parse-failure code, test fails even if behavior is acceptable.
- Exact stderr diff is brittle across localization or wording changes.
- Uses host-like `/etc/*` paths through harness redirection; harness misconfiguration could make test destructive or flaky.

### Study Notes
- Pattern to reuse for CLI-negative tests:
  1. induce failure,
  2. assert specific status,
  3. assert diagnostic text,
  4. assert no persistent state mutation.
- The `&& exit 1 || { status=$?; }` idiom is key under `set -e` to capture expected failure without aborting.

