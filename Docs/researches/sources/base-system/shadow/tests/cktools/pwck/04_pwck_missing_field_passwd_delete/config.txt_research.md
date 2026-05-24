# Research: sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config.txt

Source group: `group-004948-e777da84f716`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — scenario fixture definition

**Purpose**
- Declares the test fixture for this case: create a `group foo` and a `user foo` whose passwd entry has a typo/missing field condition.

**Important symbols / configuration**
- `group foo`
- `user foo with typo in passwd`
- This is declarative input (likely consumed by shared test setup tooling), not executable logic itself.

**Dependencies**
- Depends on the surrounding cktools test harness that parses this mini-DSL and mutates `/etc/{passwd,group,shadow,gshadow}` in an isolated test environment.

**Integration role**
- Seeds the broken account database state that `pwck` is expected to detect and repair interactively in this test case.

**Risks**
- The phrase `with typo in passwd` is indirect; exact malformed line shape is hidden in generator logic, so behavior can be brittle if parser semantics change.

**Study notes**
- To fully understand failure mode, trace where this config grammar is interpreted in `tests/common` tooling.

---

## `pwck.exp` — interactive `expect` script for repair flow

**Purpose**
- Drives `pwck` interactively and asserts exact prompts/outcomes for deleting malformed passwd/shadow lines.

**Important symbols / configuration**
- `set timeout 2`: very short timeout; enforces quick deterministic execution.
- `expect_after default { ... FAIL ... exit 1 }`: any unexpected output/path fails test immediately.
- Prompt bootstrap:
  - spawns `/bin/sh`
  - sets root-style prompt logic
  - expects `# ` before running checks
- Key assertions:
  - expects `invalid password file entry`
  - confirms deletion prompt for passwd line: `foo:x:1000:1000::`
  - expects orphan-shadow warning: `no matching password file entry in /etc/passwd`
  - confirms deletion prompt for shadow line: `foo:!:12977:0:99999:7:::`
  - expects `pwck: the files have been updated`
  - expects exit status `2`

**Dependencies**
- Runtime: `expect`, `/bin/sh`, `pwck`.
- Assumes test environment has deterministic file contents and exact localized output strings (English).

**Integration role**
- Verifies the core behavior under test: field-count validation plus interactive remediation of system account databases.

**Risks**
- String matching is strict and fragile against message wording, localization, prompt format, or distro-specific `pwck` output changes.
- Timeout of 2 seconds may be flaky on slow CI.

**Study notes**
- Exit code `2` is semantically important here (issues found/updated); confirm against `pwck` manpage and other tests for consistency.

---

## `pwck.test` — shell harness orchestrating setup, run, and verification

**Purpose**
- End-to-end test wrapper: prepare fixture, run `pwck.exp`, and diff resulting system files against expected outputs.

**Important symbols / configuration**
- `set -e`: abort on command failures.
- Sources shared libs:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` (always restore + log failure by default)
  - `change_config` (apply malformed fixture)
  - run `./pwck.exp`
  - compare outputs:
    - `data/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `data/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`
  - on success: `log_status ... SUCCESS`, `restore_config`, disable trap

**Dependencies**
- Shared test framework functions from `common/`.
- `compare_file.pl` for deterministic file comparison.
- Filesystem access to `/etc/*` in test sandbox/chroot/container.

**Integration role**
- Converts interactive behavior validation into repository-wide regression coverage by asserting final database state and cleanup discipline.

**Risks**
- Misleading log text: `log_start` says `"grpck ..."` while test is `pwck`; can confuse triage/search.
- Uses real `/etc/*` paths; isolation is critical to avoid host contamination.
- Trap initially logs failure on any non-clean exit; success path must always clear trap (it does).

**Study notes**
- Check neighboring `pwck` cases for shared patterns and whether the `grpck` string typo appears elsewhere (possible copy/paste artifact).

