# Research: sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/config.txt

Source group: `group-004590-2b70a4fe0216`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/chage.test`

**Purpose**
- Regression/integration test for `chage -I` behavior when a target user (`bin`) has no existing `/etc/shadow` entry.
- Verifies `chage` creates/updates shadow state without unintended changes to other account databases.

**Important symbols / configuration**
- `set -e`: abort on first failing command.
- `. ../../common/config.sh`, `. ../../common/log.sh`: pulls in shared test harness functions and logging.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `restore_config`: snapshot and restore system account files around test.
- `change_config`: applies fixture data for this case before running `chage`.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: default fail-safe cleanup on script exit until success path disables it.
- Core operation: `chage -I 12 bin` (set inactivity period).
- Assertions via `../../common/compare_file.pl` against:
  - `/etc/passwd` vs `data/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`

**Dependencies**
- External command: `chage`.
- Perl helper: `compare_file.pl`.
- Shared harness scripts under `tests/common/`.
- Fixture files in `data/` and `config/etc/`.

**Integration role**
- Part of `shadow` test suite for account aging (`chage`) edge cases.
- Confirms cross-file consistency (`passwd/group/shadow/gshadow`) after modifying aging metadata.
- Helps detect regressions where `chage` fails to create missing shadow entries or accidentally mutates unrelated files.

**Risks / fragility**
- Assumes user `bin` exists in fixture passwd state and initially lacks a shadow row.
- Writes real `/etc/*` within harness context; correctness depends on robust sandboxing/restore in `common/config.sh`.
- Trap on signal/exit `0` works for normal shell exit, but abrupt termination outside trap handling could leave transient state.
- Exact-file compares are strict; harmless formatting/order differences may fail tests.

**Study notes**
- This case specifically targets “no shadow entry” creation path, not generic `-I` update.
- Success path explicitly calls `restore_config` and clears trap (`trap '' 0`) to avoid double-restore.
- Compare expected files to understand precise shadow line changes introduced by `-I 12`.

---

## FILE: `sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/config.txt`

**Purpose**
- Minimal fixture declaration for this test case’s account/group setup.

**Important symbols / configuration**
- `group foo, GID 1000`: defines a group fixture entry consumed by harness config generation.

**Dependencies**
- Parsed by shared test configuration tooling (from `../../common/config.sh` flow).

**Integration role**
- Contributes deterministic group database baseline so file comparisons remain stable while testing `chage` behavior.
- Indicates this test only needs a tiny supplemental group definition beyond shared defaults.

**Risks / fragility**
- If parser grammar changes, this terse line format may break silently or alter generated `/etc/group`.
- Coupling to expected `config/etc/group` content means even benign fixture shifts can fail this case.

**Study notes**
- Sparse `config.txt` suggests most state is inherited from common fixtures; test-specific focus remains on shadow-entry creation, not group logic.

