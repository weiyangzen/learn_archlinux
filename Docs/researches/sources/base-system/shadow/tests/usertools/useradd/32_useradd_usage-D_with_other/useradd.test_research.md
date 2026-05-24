# Research: sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/useradd.test

Source group: `group-007821-57b7836bac1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config.txt`

**Purpose**
Defines the fixture scenario for this test case: pre-existing user/group relationships across `/etc/group` and `/etc/gshadow` with intentional asymmetries.

**Important symbols / configuration**
- Comments provide known test passwords for root and `myuser`.
- Fixture declares `foo` with mixed membership/admin states:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` normal group membership
  - `disk` as group admin
  - `fax` as both admin and member
  - `cdrom` admin+member only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by harness helpers (`change_config`, `save_config`, `restore_config`) from shared test infrastructure.
- Depends on shadow test framework’s config materialization into `config/etc/*` and system `/etc/*`.

**Integration role**
- Provides a non-trivial identity/group baseline so `useradd -D` error-path testing can verify no file mutations even when group metadata is inconsistent across group/gshadow.

**Risks**
- Asymmetric group vs gshadow entries are deliberate but fragile; if framework normalization changes, expected invariants may drift.
- Password comments may mislead if reused outside isolated test environment.

**Study notes**
- This fixture is mainly about *state preservation under invalid CLI usage*, not account creation semantics.
- Mixed admin/member declarations hint regression coverage for subtle parser/writeback side effects.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/useradd.test`

**Purpose**
Validates that `useradd -D` rejects incompatible extra options and returns usage output with exit status `2`, without altering account databases.

**Important symbols / configuration**
- `set -e`: fail-fast script behavior.
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config` → `change_config`
  - trap on exit: log failure + `restore_config`
- Option loop tests:
  - `-u 1010`, `-G nogroup`, `-d /home/foo`, `-c comment`, `-m`
- Assertions per option:
  - command must fail: `useradd -D $opt`
  - status must equal `2`
  - stderr must match golden file: `data/usage.out`
- Post-loop integrity checks with `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Success path clears trap and restores config.

**Dependencies**
- `useradd` binary behavior and its usage text stability.
- Golden expected output at `data/usage.out`.
- Perl comparator: `../../../common/compare_file.pl`.
- Writable/isolated test environment capable of safely swapping `/etc/*` via harness.

**Integration role**
- Negative CLI contract test in shadow’s useradd suite, focused on default-setting mode (`-D`) argument validation and non-mutation guarantees.

**Risks**
- `log_start` message says “rejects -m with -M”, but test actually targets `-D` with multiple options; this mismatch can confuse maintenance/debugging.
- Usage text matching is brittle across localization or minor wording changes.
- Direct `/etc/*` comparisons assume strict harness control; leaks from environment changes can cause false failures.

**Study notes**
- Core behavior under test is twofold: strict parser rejection (`exit 2`) and transactional safety (no config file changes).
- Useful pattern for other negative tests: assert both error surface and filesystem immutability.

