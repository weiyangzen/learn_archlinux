# Research: sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/chage.test

Source group: `group-004566-cc6f7d7beffc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/chage.test`

**Purpose**
- Regression/behavior test for `chage`: verifies `-l` (list mode) is mutually exclusive with account-modifying options.
- Confirms `chage -l <other-option> bin` fails with expected exit code and exact usage text.

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command errors.
- `log_start`, `log_status` from `../../common/log.sh`: standardized test lifecycle logging.
- `save_config`, `change_config`, `restore_config` from `../../common/config.sh`: test environment snapshot/mutation/reset.
- `trap '... restore_config' 0`: ensures cleanup and failure logging on script exit unless explicitly cleared.
- Option matrix under test:
  - `-m 12`, `-M 12`, `-d 2011-09-11`, `-W 12`, `-I 12`, `-E 2011-09-11`
- Expected failure semantics:
  - command must fail
  - captured `$status` must equal `2`
  - stderr must match `data/usage.out` via `diff -au`

**Dependencies**
- Runtime tools: `chage`, `diff`, `cat`, POSIX shell utilities.
- Local test framework files:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
  - fixture file `data/usage.out`
- Writable temp path: `tmp/usage.out`.

**Integration role**
- Part of shadow test suite’s CLI contract validation: enforces argument-parsing behavior and stable usage output.
- Post-checks on `/etc/{passwd,group,shadow,gshadow}` ensure this negative-path test is non-mutating.

**Risks / fragility**
- Exact usage-text diff is brittle across localization/version/help-format changes.
- Requires controlled environment and permissions to inspect `/etc/*`; may fail in constrained CI/container setups.
- Directory name `07_chsh_usage-l_exclusive` appears inconsistent with tested binary (`chage`), which can hinder discoverability.

**Study notes**
- Exit code `2` is treated as canonical “usage/CLI error” for this command path.
- Pattern demonstrates strict negative testing: status code + stderr golden file + filesystem invariants.

---

### FILE: `sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/config.txt`

**Purpose**
- Present but empty; likely placeholder for per-test config overrides.

**Important symbols / configuration**
- No content; no explicit parameters defined here.

**Dependencies**
- None directly visible from this file alone.

**Integration role**
- Indicates this test case does not require extra config beyond shared `common/config.sh` behavior.

**Risks / fragility**
- Empty config can be ambiguous to newcomers (intentional vs missing data).

**Study notes**
- In this test directory, behavior is driven by `chage.test` and shared framework scripts, not by local config entries.

