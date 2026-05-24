# Research: sources/base-system/shadow/tests/cktools/pwck/14_pwck_duplicate_entry_shadow/config.txt

Source group: `group-004975-d62c883c492b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/14_pwck_duplicate_entry_shadow/config.txt`

**Purpose**
- Declares test fixture identity data for this case: a `user foo` and a matching `group foo` (with an inline comment-like note: “with typo in group”).

**Important symbols / configuration**
- `user foo`
- `group foo with typo in group` (likely parsed by the test harness config tooling, not by `pwck` directly).

**Dependencies**
- Consumed by shared test framework helpers (`save_config`, `change_config`) in `pwck.test` via sourced common scripts.

**Integration role**
- Provides the input account/group topology used to materialize `/etc/*` test files before running `pwck`.

**Risks**
- Human note text (“with typo in group”) could be ambiguous if parser rules are strict.
- No direct visibility here into generated shadow duplication; relies on external fixture generation logic.

**Study notes**
- Verify how `common/config.sh` parses config directives and whether trailing descriptive text is ignored or semantic.

---

## `sources/base-system/shadow/tests/cktools/pwck/14_pwck_duplicate_entry_shadow/pwck.exp`

**Purpose**
- Automates interactive `pwck` execution and validates duplicate-shadow-entry remediation flow.

**Important symbols / configuration**
- `set timeout 2`: short interaction timeout.
- `expect_after default { ... FAIL ... }`: global failure handler.
- Expects prompt `"duplicate shadow password entry"`.
- Expects deletion prompt for exact line: `'foo:!:12977:0:99999:7:::'`.
- Sends `yes`, then expects `"pwck: the files have been updated"`.
- Verifies shell exit status output `2`.

**Dependencies**
- `expect` runtime.
- Root shell behavior (`id -u` prompt setup expects `# `).
- `pwck` interactive message text stability.

**Integration role**
- Core behavioral assertion for this test case: duplicate shadow entry is detected, user confirms deletion, tool updates files, and exits with warning/error code semantics (`2`).

**Risks**
- Fragile against localization or wording changes in `pwck` prompts.
- Hardcoded shadow line contents may break if fixture defaults change.
- Prompt handling assumes root prompt `# ` only.

**Study notes**
- Exit code expectation (`2`) is important: this case validates “issues found/fixed” rather than clean success.
- Good candidate to compare with neighboring tests for non-interactive modes and code consistency.

---

## `sources/base-system/shadow/tests/cktools/pwck/14_pwck_duplicate_entry_shadow/pwck.test`

**Purpose**
- Orchestrates full test lifecycle: setup fixture, run expect script, validate resulting system files, and restore environment.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Trap on exit: failure log + restore (`trap ... 0`), then cleared on success.
- Post-run file checks via `compare_file.pl`:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`

**Dependencies**
- Shared test framework scripts and Perl comparator.
- `pwck.exp` executable and working `expect`.
- Prepared fixture files under `config/` and `data/`.

**Integration role**
- This is the harness entrypoint used by suite runners; it validates that only shadow changes as expected while passwd/group/gshadow remain aligned with fixture baselines.

**Risks**
- Test description string says `grpck` though test targets `pwck` (minor metadata inconsistency).
- Direct comparison against live `/etc/*` requires tightly controlled test environment.
- Trap-based cleanup is robust, but any external interruption outside script control may still leave partial state.

**Study notes**
- The deliberate `data/shadow` expectation indicates post-fix canonical output is precomputed.
- Useful to inspect sibling test directories to map expected exit-code policy and fixture naming conventions.

