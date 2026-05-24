# Research: sources/base-system/shadow/tests/cktools/grpck/22_grpck_invalid_group_ID_-1/config.txt

Source group: `group-004897-53e95161eb61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/22_grpck_invalid_group_ID_-1/config.txt`

**Purpose**
- Declares test fixture principals for this case: a `user foo` and a deliberately malformed group declaration (`group foo with typo in group`), used by the shared test harness to synthesize `/etc/*` inputs before running `grpck`.

**Important symbols / configuration**
- `user foo`: baseline account expected to exist during test.
- `group foo with typo in group`: intentionally bad group metadata to trigger invalid `/etc/group` and related consistency paths.

**Dependencies**
- Parsed by common test setup scripts (`change_config` from shared `common/config.sh`).
- Indirectly affects generated `config/etc/*` and `data/*` files used for post-run comparisons.

**Integration role**
- Input contract for this case’s environment mutation; drives the specific corruption scenario validated by `grpck.exp` + `grpck.test`.

**Risks**
- Grammar is non-obvious (“with typo in group”); if parser behavior changes, test may silently stop creating the intended invalid records.
- High coupling to test harness DSL semantics not shown here.

**Study notes**
- Verify how this DSL maps to concrete `/etc/group` and `/etc/gshadow` lines in the case’s `config/` and `data/` directories to confirm intended corruption shape.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/22_grpck_invalid_group_ID_-1/grpck.exp`

**Purpose**
- Automates an interactive `grpck` session with Expect, asserting prompts/errors for an invalid group ID (`-1`) and confirming user-driven deletion/repair flow.

**Important symbols / configuration**
- `set timeout 2`: strict interaction timing.
- `expect_after default { ... FAIL ... }`: any unexpected output/state fails test hard.
- Shell spawn + prompt setup:
  - runs `/bin/sh`
  - sets root prompt to `# ` and expects it.
- Core assertions:
  - expects `invalid group file entry`
  - confirms prompt `delete line 'foo:x:-1:'? ` and answers `yes`
  - expects `no matching group file entry in /etc/group`
  - confirms prompt `delete line 'foo:*::'? ` and answers `yes`
  - expects `grpck: the files have been updated`
  - checks exit status via `echo $?` expecting `2`.

**Dependencies**
- Requires `expect` runtime.
- Requires `grpck` in PATH and test-prepared `/etc/group`/`/etc/gshadow` state.
- Depends on exact `grpck` English prompt/error strings.

**Integration role**
- Validates interactive remediation behavior and expected non-zero success-with-fixes status (`2`) for this scenario.

**Risks**
- Brittle against i18n/localization or message wording changes.
- Tight timeout (`2s`) may cause flakiness on slow CI.
- Prompt matching assumes root shell prompt formatting exactly `# `.

**Study notes**
- Exit code `2` appears semantically meaningful (“files updated with issues fixed”); confirm across other `grpck` tests for consistency.
- Consider locale pinning (`LC_ALL=C`) if not already done by shared harness.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/22_grpck_invalid_group_ID_-1/grpck.test`

**Purpose**
- Shell test driver that prepares system-account files, runs `grpck.exp`, and validates resulting `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected fixtures.

**Important symbols / configuration**
- `set -e`: fail fast on command error.
- Sources shared libs:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - trap on exit: log failure + `restore_config`
  - `change_config`
  - run `./grpck.exp`
  - compare files via `../../../common/compare_file.pl`
  - on success: `log_status ... SUCCESS`, `restore_config`, clear trap.

**Dependencies**
- Shared test framework functions (`log_start`, `log_status`, `save_config`, `change_config`, `restore_config`).
- Perl comparator script `compare_file.pl`.
- The expected outputs under case-local `config/` and `data/`.
- Permissions/environment allowing temporary modification of `/etc/*` in test context.

**Integration role**
- Provides end-to-end assertion layer around the Expect interaction: not just prompt flow, but actual database file outcomes and cleanup discipline.

**Risks**
- Writes/compares live `/etc/*` paths; requires strict isolation (container/chroot) to avoid host damage.
- Relative paths make invocation-location assumptions.
- Trap-based cleanup is robust, but abrupt process termination outside shell trap path could still leave mutated state.

**Study notes**
- Cross-check sibling `grpck` tests to map status conventions and expected file-diff granularity.
- If stabilizing CI, add explicit environment sanity checks (root, isolated FS) before `change_config`.

