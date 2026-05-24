# Research: sources/base-system/shadow/tests/usertools/usermod/39_usermod-u_copy_lastlog_entry/usermod.test

Source group: `group-008166-91fe7c33dd3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `39_usermod-u_copy_lastlog_entry`
- **Purpose**: Declares initial fixture state: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**: Single precondition line (`user foo exists, UID 1000`).
- **Dependencies**: Consumed by the shadow test harness/config tooling (`save_config`/`change_config` path in shell test implies external fixture loader).
- **Integration role**: Establishes deterministic starting UID so `usermod -u 4242 foo` represents a real UID transition.
- **Risks**: If fixture setup is skipped or user state drifts, test meaning collapses (false failures or silent pass under wrong assumptions).
- **Study notes**: Confirm how `config.txt` is parsed by common test infra; this file itself has no validation logic.

## `login.exp` — `39_usermod-u_copy_lastlog_entry`
- **Purpose**: Generates a real login session as `foo` so a `lastlog` entry exists before UID change.
- **Important symbols/configuration**:
  - `set timeout 2`: aggressive timeout.
  - `expect_after default { ... FAIL ... }`: any unexpected interaction fails test.
  - `spawn /bin/bash` → `login -f foo` → expect `"$ "` prompt.
- **Dependencies**: `expect` runtime, `/bin/bash`, `login` command behavior, prompt conventions (`# ` then `$ `).
- **Integration role**: Seeds `/var/log/lastlog` with user activity; core prerequisite for validating UID-modification behavior against existing lastlog data.
- **Risks**:
  - Prompt matching is brittle across environments/shell configs.
  - `login -f` may vary by PAM/login implementation or policy.
  - Timeout `2s` may be flaky under load/CI.
- **Study notes**: Most environment-sensitive part of this work item; if flaky, inspect prompt expectations first.

## `usermod.test` — `39_usermod-u_copy_lastlog_entry`
- **Purpose**: Regression test for “`usermod -u` must not create/alter `/var/log/lastlog` entries unexpectedly.”
- **Important symbols/configuration**:
  - `set -e` for fail-fast.
  - Common infra: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle: `save_config` + `trap ... restore_config` + `change_config`.
  - Explicitly creates empty `/var/log/lastlog`, logs in as `foo`, snapshots `lastlog`, runs `usermod -u 4242 foo`, then compares `lastlog` output before/after via `diff -au`.
  - Verifies account DB files via `compare_file.pl` against expected `data/passwd` and config snapshots.
- **Dependencies**:
  - System tools: `touch`, `lastlog`, `usermod`, `diff`, shell.
  - Harness scripts/perl comparator.
  - Privileged filesystem/account mutation capability (`/etc/*`, `/var/log/lastlog`, UID change).
- **Integration role**: End-to-end behavioral guard across account DB update path and login metadata path; catches regressions where UID migration incorrectly manipulates `lastlog`.
- **Risks**:
  - Test mutates host-level auth files; unsafe outside isolated test env/container.
  - Comment says `/var/log/lastlog` “will not be restored”; potential residue across runs.
  - `lastlog` textual output can vary by distro/localization, affecting diff stability.
- **Study notes**:
  - The assertion is output-level equivalence of `lastlog`, not raw file-byte comparison.
  - DB file checks ensure UID change updates core identity files while preserving group/shadow consistency.

