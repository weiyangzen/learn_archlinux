# Research: sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/usermod.test

Source group: `group-007410-afc16f7a101e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config.txt)

- **Purpose**: No content is present in the provided file; in this test layout it likely serves as a placeholder marker for the case-specific config directory.
- **Important symbols/configuration**: None visible.
- **Dependencies**: Indirect only (the test harness references `config/etc/*` snapshots, but this specific file contributes no data itself).
- **Integration role**: Minimal/structural; does not affect behavior from the provided content.
- **Risks**: Easy to misread as missing data; if content is expected by convention, silent emptiness can hide setup mistakes.
- **Study notes**: Verify whether this file is intentionally empty in upstream Shadow tests or accidentally truncated in this repo.

### [sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/usermod.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/usermod.test)

- **Purpose**: Regression/behavior test for `usermod -G` when `/etc/shadow` is locked (`/etc/shadow.lock` exists). Confirms command fails safely and leaves account databases unchanged.
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failures.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports harness helpers (`save_config`, `change_config`, `restore_config`, logging).
  - `trap '...; restore_config; rm -f /etc/shadow.lock' 0`: EXIT trap ensures cleanup and restore on failure.
  - `usermod -G bin foo 2>tmp/usermod.err && exit 1 || { status=$?; }`: expects failure; captures non-zero exit status.
  - `test "$status" = "1"`: asserts expected return code is exactly `1`.
  - `diff -au data/usermod.err tmp/usermod.err`: asserts stderr matches expected error text.
  - `../../common/compare_file.pl config/etc/{passwd,group,shadow,gshadow} /etc/...`: validates no file mutations.
- **Dependencies**:
  - System tools: `usermod`, `touch`, `diff`, shell utilities.
  - Test harness files: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Fixture files: `data/usermod.err`, `config/etc/passwd`, `group`, `shadow`, `gshadow`.
  - Environment: writable `/etc`, likely root privileges.
- **Integration role**: Negative-path safety test in Shadow’s usertools suite; guards lock-handling semantics and transactional integrity of account DB updates.
- **Risks**:
  - Touching real `/etc/shadow.lock` is host-invasive if isolation is weak.
  - Exit-code assertion is strict (`1`); upstream behavior changes could break test even if failure semantics remain correct.
  - Exact stderr diff is brittle to wording/localization changes.
- **Study notes**:
  - `trap 0` + explicit `restore_config` at success path is deliberate: cleanup both on failure and successful completion.
  - Test checks both **signal** (exit code/message) and **state invariance** (no passwd/group/shadow/gshadow changes), which is the key correctness pattern here.

