# Research: sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/config.txt

Source group: `group-004848-389ec6f8f6af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/config.txt`

**Purpose**
- Defines test fixture mutations for account databases before running `grpck` validation.
- Adds:
  - `user foo`
  - `group foo with typo in group` (intentionally malformed group entry scenario).

**Important symbols/configuration**
- `user foo`: ensures a passwd-side identity exists.
- `group foo with typo in group`: likely injects an invalid `/etc/group` line for `foo`, setting up a missing-field/format error.

**Dependencies**
- Consumed indirectly by shared test helpers (`change_config` from common scripts) that materialize fixture state into `/etc/*`.

**Integration role**
- Input data source for this case’s setup phase; drives the exact `grpck` prompts expected later in `grpck.exp`.

**Risks**
- Free-form fixture language is implicit; meaning depends on parser in shared test framework.
- If fixture parser behavior changes, expected malformed output lines (`foo:x` etc.) may drift.

**Study notes**
- Confirm how “with typo in group” maps to concrete `/etc/group` and `/etc/gshadow` lines in the common config tooling.


### FILE: `sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/grpck.exp`

**Purpose**
- Automates interactive `grpck` session using Expect to verify detection and deletion of invalid group/gshadow entries.

**Important symbols/configuration**
- `set timeout 2`: short failure window; test is strict/fast.
- `expect_after default { ... FAIL ... exit 1 }`: any unexpected output/path hard-fails.
- Shell prompt bootstrap:
  - Starts `/bin/sh`, sets prompt based on UID, then expects root prompt `# `.
- Interaction sequence:
  - Runs `grpck`.
  - Expects `"invalid group file entry"`.
  - Confirms deletion prompt for `"foo:x"`.
  - Expects `"no matching group file entry in /etc/group"`.
  - Confirms deletion prompt for `"foo:*::"`.
  - Expects `"grpck: the files have been updated"`.
  - Checks exit code `2`.
- Prints `OK` and exits `0` on success.

**Dependencies**
- `expect` runtime.
- `grpck` binary in PATH/system.
- Mutated `/etc/group` and `/etc/gshadow` state prepared by harness.

**Integration role**
- Core behavioral assertion layer for this test case: validates both message flow and corrective action prompts.

**Risks**
- Output-string brittleness: exact localized/wording changes in `grpck` can break test.
- Prompt assumption (`# `) requires root context and specific shell behavior.
- Tight timeout may cause flakes on slow systems/CI.

**Study notes**
- Exit status `2` is semantically significant (files updated with issues found); worth confirming across shadow versions.


### FILE: `sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/grpck.test`

**Purpose**
- Shell harness orchestrating setup, execution, post-check validation, and cleanup for this `grpck` scenario.

**Important symbols/configuration**
- `set -e`: abort on command failure.
- Sources shared libs:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for failure-safe restore
  - `change_config`
  - run `./grpck.exp`
- Post-run file integrity checks via `compare_file.pl`:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `data/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - `/etc/gshadow` vs `data/gshadow`
- On success: log success, restore config, clear trap.

**Dependencies**
- Shared test framework scripts and Perl comparator.
- Fixture directories `config/` and `data/`.
- Permissions to read/modify `/etc/*` test targets (typically isolated test env/container/chroot).

**Integration role**
- Connects fixture mutation + interactive expect script + final state verification, ensuring only intended DB files change.

**Risks**
- Direct `/etc/*` manipulation is hazardous outside isolated environments.
- Relative paths make execution-location assumptions.
- Trap on `0` (EXIT) handles cleanup, but unexpected environment side effects can still leak if shared helpers fail.

**Study notes**
- Compare expected unchanged files (`passwd`, `shadow`) vs changed files (`group`, `gshadow`) to understand `grpck` repair scope in this case.

