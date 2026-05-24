# Research: sources/base-system/shadow/tests/cktools/grpck/18_grpck_duplicate_entry_group_no_changes/grpck.test

Source group: `group-004888-8a92c90c8459`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt`
- **Purpose**: Scenario metadata for this test case: user `foo`, and a malformed/duplicate group condition (“group foo with typo in group”). It documents intent rather than executable logic.
- **Important symbols/config**:  
  - `user foo` indicates the principal account expected in fixture files.
  - “typo in group” hints fixture corruption is in `/etc/group` entries for `foo`.
- **Dependencies**: Indirectly tied to fixture tree under `config/etc/*` consumed by `change_config` in the shell harness.
- **Integration role**: Human-readable descriptor for test case `18_*`; helps map expected `grpck` behavior to fixture state.
- **Risks**: Description is terse/ambiguous; if fixture files drift, this note can become misleading.
- **Study notes**: Verify actual corruption pattern in `config/etc/group` (duplicate `foo` lines with differing members) since this file alone is not authoritative.

---

### `grpck.exp`
- **Purpose**: Expect-driven interaction test for `grpck` when duplicate group entries are found and user declines fixes; validates “no changes” path and exit status.
- **Important symbols/config**:
  - `set timeout 2`: short interaction timeout.
  - `expect_after default {... FAIL ...}`: fail-fast on unexpected output.
  - Prompts matched:
    - `"duplicate group entry"`
    - `"delete line 'foo:x:1000:daemon'? "` then reply `no`
    - `"delete line 'foo:x:1000:bin'? "` then reply `no`
    - `"grpck: no changes"`
  - Exit code check via `echo $?` expecting `2`.
- **Dependencies**:
  - Runtime: `/usr/bin/expect`, `/bin/sh`, `grpck`.
  - Assumes root shell prompt `# ` (script explicitly forces PS1 based on `id -u`).
  - Depends on prepared `/etc/group` + `/etc/gshadow` mismatch and duplicate entries.
- **Integration role**: Core behavioral assertion layer in this test case; executed by `grpck.test` after fixture injection.
- **Risks**:
  - Brittle string matching against exact `grpck` messages (localization/version changes can break test).
  - Prompt handling assumes predictable shell PS1 and root context.
  - Very short timeout can cause flakiness on slow systems.
- **Study notes**: Exit status `2` appears to represent detected inconsistencies with no applied changes; confirm against `grpck` source/docs for status contract.

---

### `grpck.test`
- **Purpose**: End-to-end test harness that sets up fixture system files, runs `grpck.exp`, and asserts no database files were modified.
- **Important symbols/config**:
  - `set -e`: abort on command failure.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config` -> `change_config` -> run test -> `compare_file.pl` checks -> `restore_config`.
  - Trap on exit:
    - failure path: `trap 'log_status ... "FAILURE"; restore_config' 0`
    - success path clears trap with `trap '' 0`.
- **Dependencies**:
  - Common harness functions (`save_config`, `change_config`, `restore_config`, logging).
  - Perl compare utility `../../../common/compare_file.pl`.
  - Requires permission to modify/restore `/etc/{passwd,group,shadow,gshadow}` in test environment.
- **Integration role**: Orchestrator for this case in the broader Shadow cktools suite; enforces non-mutating behavior when operator answers “no” to all repair prompts.
- **Risks**:
  - High-impact test pattern (touching real `/etc/*`) if isolation/chroot/container assumptions fail.
  - Log description string says “can change the system database,” which is misleading for this “no changes” case.
  - `set -e` plus trap is safe, but partial fixture failure could still leave confusing logs if helpers are inconsistent.
- **Study notes**: The four `compare_file.pl` checks are the key postcondition: all account databases remain byte-equivalent to fixtures after `grpck` run.

