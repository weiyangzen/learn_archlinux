# Research: sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/config.txt

Source group: `group-004967-8ac0c0048bfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/config.txt`

- **Purpose**: Scenario descriptor for this test case: user/group `foo`, with an intentional `gshadow` typo condition.
- **Important symbols/config**:
  - `user foo`
  - `group foo with typo in gshadow`
- **Dependencies**: Consumed indirectly by shared test harness helpers (`save_config` / `change_config` / fixture setup in `common` scripts).
- **Integration role**: Defines baseline account/group state that the test mutates and then validates against expected files.
- **Risks**:
  - The phrase “with typo in gshadow” is informal; if parsers expect strict key-value grammar, ambiguity could cause brittle behavior.
- **Study notes**:
  - Check how `common/config.sh` parses this file to confirm accepted syntax and whether comments/typos are intentional test fixtures.

---

### `sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/pwck.exp`

- **Purpose**: Expect-driven interactive test for `pwck` repair flow on local temp files (`tmp/passwd`, `tmp/shadow`) when shadow entry is malformed/missing fields.
- **Important symbols/config**:
  - `set timeout 2` and `expect_after default ... FAIL` enforce fast fail.
  - Executes: `pwck tmp/passwd tmp/shadow`.
  - Expected prompts:
    - `"no matching password file entry in tmp/shadow"`
    - `"add user 'foo' in tmp/shadow? "` -> answers `yes`
    - `"invalid shadow password file entry"`
    - `"delete line 'foo:*:'? "` -> answers `yes`
  - Expects final status text and shell exit code `2`.
- **Dependencies**:
  - `expect`, `/bin/sh`, `pwck` binary behavior/messages.
  - Test fixtures in `tmp/`.
- **Integration role**: Verifies interactive remediation path and expected return code semantics for non-clean-but-fixed conditions.
- **Risks**:
  - Hardcoded English output strings make this locale/version sensitive.
  - Tight timeout (`2s`) can cause flaky failures on slow CI.
  - Prompt text coupling can break if upstream wording changes.
- **Study notes**:
  - Exit code `2` is an important contract here; confirm against `pwck` docs/source for “files updated with errors found”.

---

### `sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/pwck.test`

- **Purpose**: Shell harness orchestrating environment setup, running `pwck.exp`, and validating that only expected files changed.
- **Important symbols/config**:
  - `set -e` for immediate abort on command failure.
  - Sources shared libs:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config` → `change_config`
    - trap on exit: log failure + `restore_config`
    - copy live `/etc/passwd` and `/etc/shadow` into `tmp/`
    - run `./pwck.exp`
    - compare system and temp outputs via `compare_file.pl`
    - cleanup temp files and mark success.
- **Dependencies**:
  - Shared test infrastructure (`common` scripts, `compare_file.pl`).
  - Local fixture dirs (`config/etc/*`, `data/*`, `tmp/`).
  - System files `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`.
- **Integration role**: End-to-end regression test ensuring `pwck` local-file fixes do not unintentionally mutate real system account databases.
- **Risks**:
  - Log message says `"grpck ..."` though test is `pwck` (copy/paste inconsistency can mislead diagnostics).
  - Uses real `/etc/*` as input source; environment assumptions may reduce portability.
  - Cleanup assumes specific backup filenames (`tmp/passwd-`, `tmp/shadow-`).
- **Study notes**:
  - Verify whether this suite is intended to run as root (the expect script requires root prompt `# `).
  - Compare expected `data/passwd` / `data/shadow` fixtures to understand exact corrective transformation.

